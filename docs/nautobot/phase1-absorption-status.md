# Nautobot inventory source

This repository retains [`inventory/nautobot.yml`](../../inventory/nautobot.yml)
as an opt-in GraphQL inventory source for object-store repair runs. The file
uses the `networktocode.nautobot.gql_inventory` plugin, which remains enabled
in `ansible.cfg` and is supplied by `networktocode.nautobot` in
`requirements.yml`.

Normal playbooks use `inventory/load_tofu.yml`. The object-storage repair
invocation and its `object_storage_group` limit are documented in
[`playbooks/site/01-baseline-infra.yml`](../../playbooks/site/01-baseline-infra.yml).
