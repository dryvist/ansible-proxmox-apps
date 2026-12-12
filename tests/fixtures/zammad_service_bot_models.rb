# In-memory stand-ins for the Zammad models the service-bot fragments touch,
# for tests/test_zammad_service_bots.py. Runs the fragment slices named in
# ARGV[0] (a JSON list) in one shared binding, like the bootstrap entrypoint,
# and writes the resulting users and API token rows to ARGV[1] as JSON.
require 'json'
class Rec
  def initialize(attrs = {}); attrs.each { |k, v| instance_variable_set("@#{k}", v) }; end
end
class Permission < Rec
  attr_reader :name
  ROWS = %w[ticket.agent knowledge_base.editor admin].map { |n| new(name: n) }
  def self.find_by!(name:); ROWS.find { |r| r.name == name } or raise 'no permission'; end
end
class Role < Rec
  attr_accessor :id, :name, :permissions
  ROWS = []
  def self.seed(name, perms); ROWS << new(id: ROWS.size + 1, name: name, permissions: perms.map { |p| Permission.find_by!(name: p) }); end
  def self.find_by!(name:); ROWS.find { |r| r.name == name } or raise 'no role'; end
  def self.find_by(name:); ROWS.find { |r| r.name == name }; end
  def self.where(name:); ROWS.select { |r| Array(name).include?(r.name) }; end
  def save!; self; end
end
Role.seed('Admin', %w[admin]); Role.seed('Agent', %w[ticket.agent admin]); Role.seed('Customer', [])
class Group < Rec
  attr_accessor :id, :name, :active
  ROWS = []
  def self.find_by(name:); ROWS.find { |r| r.name == name }; end
  def self.find_by!(name:); find_by(name: name) or raise 'no group'; end
  def self.create!(name:, active:); r = new(id: ROWS.size + 1, name: name, active: active); ROWS << r; r; end
end
class Organization < Rec
  attr_accessor :id, :name, :shared, :active, :note
  ROWS = []
  def self.find_by(name:); ROWS.find { |r| r.name == name }; end
  def self.create!(**a); r = new(**a.merge(id: ROWS.size + 1)); ROWS << r; r; end
end
class User < Rec
  attr_accessor :id, :login, :firstname, :lastname, :email, :roles, :active, :organization_id, :password
  attr_writer :group_names_access_map
  ROWS = []
  def self.find_by(cond); ROWS.find { |r| cond.all? { |k, v| r.public_send(k) == v } }; end
  def self.create!(**a); r = new(**a.merge(id: ROWS.size + 1)); ROWS << r; r; end
  def role_ids; roles.map(&:id); end
  def group_names_access_map; @group_names_access_map ||= {}; end
  def group_ids_access(access)
    group_names_access_map.select { |_, v| Array(v).include?(access) }.keys.map { |n| Group.find_by(name: n).id }
  end
  def update!(**a); a.each { |k, v| public_send("#{k}=", v) }; self; end
  def save!; self; end
end
module Ticket
  class Priority < Rec
    ROWS = []
    def self.find_by(**c); nil; end
    def self.create!(**a); ROWS << a; end
  end
end
class Token < Rec
  attr_accessor :id, :action, :name, :token, :user_id, :preferences, :persistent
  ROWS = []
  def self.where(cond); ROWS.select { |r| cond.all? { |k, v| r.public_send(k) == v } }; end
  def self.find_by(cond); where(cond).first; end
  def self.find_by!(cond); find_by(cond) or raise 'no token'; end
  def self.create!(**a); r = new(**a.merge(id: ROWS.size + 1, token: "generated-#{ROWS.size + 1}")); ROWS << r; r; end
  def update!(**a); a.each { |k, v| public_send("#{k}=", v) }; self.token = "regenerated-#{id}"; self; end
  def update_column(c, v); public_send("#{c}=", v); end
  def reload; self; end
end
def env!(key)
  v = ENV[key]
  raise "missing required env #{key}" if v.nil? || v.empty?
  v
end
changed = false
groups = JSON.parse(ENV.fetch('FIXTURE_GROUPS'))
admin = User.create!(login: 'admin@example.test', email: 'admin@example.test', roles: Role.where(name: %w[Admin Agent]), active: true)
slices = JSON.parse(File.read(ARGV[0]))
bnd = binding
slices.each { |s| eval(s, bnd) }
state = {
  'users' => User::ROWS.map do |u|
    { 'email' => u.email, 'login' => u.login, 'name' => [u.firstname, u.lastname], 'roles' => u.roles.map(&:name).sort,
      'active' => u.active, 'org' => Organization::ROWS.find { |o| o.id == u.organization_id }&.name,
      'access' => u.group_names_access_map.transform_values { |v| Array(v).sort }.sort.to_h }
  end.sort_by { |u| u['email'] },
  'tokens' => Token::ROWS.map do |t|
    { 'name' => t.name, 'owner' => User::ROWS.find { |u| u.id == t.user_id }.email, 'prefs' => t.preferences,
      'token' => t.token, 'persistent' => t.persistent }
  end.sort_by { |t| t['name'] },
  'agent_role_permissions' => Role.find_by!(name: 'Agent').permissions.map(&:name).sort,
}
File.write(ARGV[1], JSON.generate(state))
