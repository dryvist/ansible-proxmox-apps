"""Static contract checks for Donna's Vikunja bridge token living at ai/donna."""

from secrets_collection_support import read_secrets_role, render_secrets_role_template

CANONICAL_DATA_PATH = 'path "{{ openbao_kv_mount }}/data/ai/donna"'
CANONICAL_METADATA_PATH = 'path "{{ openbao_kv_mount }}/metadata/ai/donna"'


def test_ansible_converge_owns_the_exact_donna_publisher_path():
    policy = read_secrets_role("openbao/templates/ansible-converge-policy.hcl.j2")

    data_grant: str = (
        f'{CANONICAL_DATA_PATH} {{\n'
        '  capabilities = ["create", "update", "read"]\n}'
    )
    metadata_grant: str = f'{CANONICAL_METADATA_PATH} {{\n  capabilities = ["read"]\n}}'

    assert data_grant in policy
    assert metadata_grant in policy


def test_ai_donna_reader_policy_cannot_read_ai_hermes():
    # ai-donna is donna's OWN read-only AppRole (secret/ai/donna) — it must
    # never also see the hermes agent's shared credential bundle. The template
    # now includes the shared agent-read-policy partial, so check the RENDERED
    # policy (the secrets repo pins that output with golden fixtures), not the
    # template text. openbao_kv_mount is not a role default; ansible_managed
    # is what a real template task injects at render time.
    policy = render_secrets_role_template(
        "openbao",
        "ai-donna-policy.hcl.j2",
        {"openbao_kv_mount": "secret", "ansible_managed": "Ansible managed"},
    )

    assert 'path "secret/data/ai/donna"' in policy
    assert "ai/hermes" not in policy
    assert "/data/ai/*" not in policy
