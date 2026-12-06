# Top-level org holds the humans + the interactive-AI account; hermes gets its
# OWN non-shared org so its 24/7 auto-filed tickets live in a separate
# container (filter, bulk-manage, or purge them without touching the rest).
hermes_user = bot_users.fetch('hermes')
ai_user = bot_users.fetch('ai')
org_name = ENV['ZAMMAD_ORGANIZATION']
if org_name && !org_name.empty?
  org = Organization.find_by(name: org_name)
  if org.nil?
    org = Organization.create!(name: org_name, shared: true, active: true)
    changed = true
  end
  [admin, ai_user].each do |u|
    next if u.organization_id == org.id
    u.update!(organization_id: org.id)
    changed = true
  end
end

hermes_org_name = ENV['ZAMMAD_HERMES_ORGANIZATION']
if hermes_org_name && !hermes_org_name.empty?
  hermes_org = Organization.find_by(name: hermes_org_name)
  if hermes_org.nil?
    hermes_org = Organization.create!(name: hermes_org_name, shared: false, active: true,
                                      note: 'Container for tickets auto-filed by the Hermes agent')
    changed = true
  end
  unless hermes_user.organization_id == hermes_org.id
    hermes_user.update!(organization_id: hermes_org.id)
    changed = true
  end
end

# --- Incident groups (create-or-find; admin + service users get full access) -
# Deliberately broad, including for svc-splunk: do NOT narrow this to the one
# group Splunk alerts default to. `action.zammad.param.group` is a per-search
# override, so a narrow grant 403s the first time a detector points elsewhere,
# and that failure surfaces as an incident that was never opened -- silent alert
# loss, discovered during the outage it should have reported. Least privilege is
# enforced on the token's scopes instead (see the rows' permissions).
# A row with `access` gets exactly those rights below and never the broad grant;
# users are matched by row name, so list order cannot widen a grant.
scoped_bots = service_bots.select { |bot| bot['access'] }
scoped_user_ids = scoped_bots.map { |bot| bot_users.fetch(bot['name']).id }
groups.each do |gname|
  group = Group.find_by(name: gname)
  if group.nil?
    group = Group.create!(name: gname, active: true)
    changed = true
  end
  ([admin] + bot_users.values).reject { |u| scoped_user_ids.include?(u.id) }.each do |u|
    next if u.group_ids_access('full').include?(group.id)
    u.group_names_access_map = u.group_names_access_map.merge(group.name => ['full'])
    u.save!
    changed = true
  end
end

# Each scoped bot holds exactly its declared groups and rights: svc-agent-write
# and zammad-clerk write only their groups, zammad-triage reads every group and
# writes none, and each registry caller writes every group.
scoped_bots.each do |bot|
  user = bot_users.fetch(bot['name'])
  access = bot['access']['groups'].to_h do |group_name|
    [Group.find_by!(name: group_name).name, bot['access']['rights']]
  end
  current = user.group_names_access_map.transform_values { |values| Array(values).sort }
  next if current == access.transform_values(&:sort)

  user.group_names_access_map = access
  user.save!
  changed = true
end

# --- Severity: keep built-in 1 low / 2 normal / 3 high, add 4 critical -------
if Ticket::Priority.find_by(id: 4).nil? && Ticket::Priority.find_by(name: '4 critical').nil?
  Ticket::Priority.create!(id: 4, name: '4 critical', active: true)
  changed = true
end

# --- API tokens (persistent, seeded with supplied values; reconciled on
# rotation in OpenBao/Doppler). Each token belongs to ITS OWN service user —
# never the admin — and carries only Agent-level scopes.
# Two hard-won constraints (first live bring-up, 2026-07-16):
#   1. Token.create!/update! REGENERATE the token value via callbacks —
#      update_column is the only way the supplied secret actually persists,
#      so the value is re-asserted LAST, after any update!.
#   2. An api token with empty preferences has NO permission scopes and every
#      HTTP request is rejected "Authentication required".
#   3. Scopes ride the TOKEN's preferences, not the user's roles -- which is the
#      real mechanism behind "this credential 401s on create". A token whose
#      preferences omit a scope is rejected however privileged its user is, so
#      least privilege is set on each row's permissions rather than by
#      trimming roles.
service_tokens = service_bots.map do |bot|
  [bot['name'], bot_users.fetch(bot['name']), bot['token'], { 'permission' => bot['permissions'] }]
end
# The token column is unique, so a declared value can only be set while no
# other api row holds it. Give any such holder row a random token and keep the
# row; a declared holder gets its own value back in the loop below. The line
# names the two rows, never a value.
require 'securerandom'
service_tokens.each do |name, _user, value, _token_prefs|
  owner_id = Token.find_by(action: 'api', name: name)&.id
  Token.where(action: 'api', token: value).each do |holder|
    next if holder.id == owner_id

    holder.update_column(:token, SecureRandom.hex(32))
    holder_name = holder.name.to_s.gsub(/[^A-Za-z0-9_.:@-]/, '_')[0, 64]
    puts "ZAMMAD_BOOTSTRAP_RELEASED name=#{name} holder=#{holder_name}"
    changed = true
  end
end
service_tokens.each do |name, user, value, token_prefs|
  t = Token.find_by(action: 'api', name: name)
  if t.nil?
    t = Token.create!(action: 'api', name: name, persistent: true,
                      user_id: user.id, preferences: token_prefs)
    changed = true
  elsif t.user_id != user.id || t.preferences != token_prefs || !t.persistent
    t.update!(user_id: user.id, preferences: token_prefs, persistent: true)
    changed = true
  end
  if t.token != value
    t.update_column(:token, value)
    changed = true
  end
end

# Read back the persisted token row without exposing the token value. The
# converge verifies this marker against the agent-write row's permissions.
agent_write_token = Token.find_by!(action: 'api', name: 'agent-write').reload
puts "ZAMMAD_AGENT_WRITE_TOKEN_PERMISSIONS=#{Array(agent_write_token.preferences['permission']).sort.to_json}"
