# cloudflared

Runs the Cloudflare Tunnel connector on the Traefik hosts for public ingress.

The tunnel, its hostnames, DNS records and Cloudflare Access policies are
managed in tofu-proxmox (`modules/cloudflare-public`), from the same ingress
table Traefik routes. That plan writes the connector token to OpenBao, and this
role reads it as `bao_cloudflared_secrets.TUNNEL_TOKEN`. The connector sends
every request to Traefik's loopback `tunnel` entryPoint, where each published
row has a `<name>-tunnel` router.

The role does nothing until `tofu_data.public_ingress` is set and the token
exists, and it stops and disables the connector when either goes away.
