# --- Admin user (create-or-find; ensure Admin+Agent + active) ----------------
admin = User.find_by(email: admin_email.downcase)
roles = Role.where(name: %w[Admin Agent]).to_a
if admin.nil?
  admin = User.create!(
    login: admin_email.downcase, firstname: ENV['ZAMMAD_ADMIN_FIRSTNAME'] || 'Zammad',
    lastname: ENV['ZAMMAD_ADMIN_LASTNAME'] || 'Admin', email: admin_email.downcase,
    password: admin_pass, roles: roles, active: true
  )
  changed = true
else
  missing = roles - admin.roles.to_a
  unless missing.empty?
    admin.roles = (admin.roles.to_a + missing).uniq
    admin.save!
    changed = true
  end
end

# --- Human SSO account (Authelia forwardAuth identity) -----------------------
# Zammad looks the user up by LOGIN (User.lookup(login: login&.downcase)), so
# the login MUST equal the Authelia username verbatim — the email is metadata,
# not the lookup key. No password is set: this account authenticates only by the
# SSO header, and admin@ stays the break-glass password login for when Authelia
# itself is down.
sso_roles = Role.where(name: %w[Admin Agent]).to_a
sso_user = User.find_by(login: sso_login.downcase)
if sso_user.nil?
  sso_user = User.create!(
    login: sso_login.downcase, firstname: sso_first, lastname: sso_last,
    email: sso_email.downcase, roles: sso_roles, active: true
  )
  changed = true
else
  missing_sso = sso_roles - sso_user.roles.to_a
  if !missing_sso.empty? || !sso_user.active
    sso_user.roles = (sso_user.roles.to_a + missing_sso).uniq
    sso_user.active = true
    sso_user.save!
    changed = true
  end
end

# --- Dedicated AI service accounts (per-actor audit trail) -------------------
# Every machine actor gets its OWN Agent-role user so the activity stream and
# ticket history attribute writes to the real actor — the admin account stays
# human-only. No password is set: these accounts are API-token-only and cannot
# log in via the web UI.
# The built-in Agent role is shared by the service accounts. Pin its complete
# permission set so an upstream/default or manual grant cannot widen them.
agent_role_permission_names = %w[ticket.agent knowledge_base.editor]
agent_role_record = Role.find_by!(name: 'Agent')
agent_role_permissions = agent_role_permission_names.map do |name|
  Permission.find_by!(name: name)
end
unless agent_role_record.permissions.map(&:name).sort == agent_role_permission_names.sort
  agent_role_record.permissions = agent_role_permissions
  agent_role_record.save!
  changed = true
end
agent_role = [agent_role_record]
# A row with customer true also carries Customer: hermes, svc-splunk, svc-ntfy
# and svc-cribl file tickets without a customer field, so Zammad makes the
# token's user the ticket customer. That keeps each one's tickets attributable
# to it (Hermes' also land in the dedicated Hermes org, for blast-radius
# isolation of a 24/7 autonomous filer) with no customer to invent.
customer_roles = [agent_role_record, Role.find_by!(name: 'Customer')]
# Each bot's user, by its row name; later fragments look users up here.
bot_users = service_bots.to_h do |bot|
  email = bot['email'].downcase
  desired_roles = bot['customer'] ? customer_roles : agent_role
  u = User.find_by(email: email)
  if u.nil?
    u = User.create!(login: email, firstname: bot['firstname'], lastname: bot['lastname'],
                     email: email, roles: desired_roles, active: true)
    changed = true
  elsif u.role_ids.sort != desired_roles.map(&:id).sort || !u.active
    # Reconcile drift: service accounts carry exactly their desired roles and
    # stay active — strip any elevated role that snuck on outside this
    # bootstrap.
    u.update!(roles: desired_roles, active: true)
    changed = true
  end
  [bot['name'], u]
end

# --- Organizations ------------------------------------------------------------
