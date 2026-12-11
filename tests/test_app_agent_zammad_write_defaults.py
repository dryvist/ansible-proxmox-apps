"""Zammad service-bot defaults contract, moved out of the boundaries test."""

from app_agent_helpers import ROOT, _yaml, defaults_of


def test_zammad_agent_write_defaults_and_exact_access_are_single_sourced():
    defaults = defaults_of("zammad")
    assert defaults["zammad_agent_write_groups"] == ["{{ zammad_groups[0] }}"]
    override = defaults["zammad_service_bot_overrides"]["write"]
    assert override["groups"] == "{{ zammad_agent_write_groups }}"
    assert override["publish_enabled"] == "{{ zammad_agent_token_publish_openbao }}"
    bootstrap = (ROOT / "roles/zammad/files/zammad_bootstrap/20-groups-and-tokens.rb")
    bootstrap = bootstrap.read_text()
    assert "scoped_bots = service_bots.select { |bot| bot['access'] }" in bootstrap
    assert "reject { |u| scoped_user_ids.include?(u.id) }" in bootstrap
    assert "user.group_names_access_map = access" in bootstrap
    verification = _yaml("roles/zammad/tasks/verify_agent_write_rights.yml")
    assert all(task.get("no_log") is True for task in verification)
    assert any(task.get("ansible.builtin.assert") for task in verification)
