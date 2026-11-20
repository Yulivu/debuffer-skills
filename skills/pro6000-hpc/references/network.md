# Pro6000 Network

The host can use policy routing and fake-IP. Treat current route state as
machine-specific and time-sensitive.

## Diagnosis

```bash
env | grep -iE '^(http|https|all|no)_proxy=' || true
ip -br addr
ip -4 route show table main
ip rule show
```

Store the physical interface and source IP in ignored local configuration:

```text
PRO6000_PHYSICAL_INTERFACE
PRO6000_PHYSICAL_SOURCE_IP
```

Check a route without changing it:

```bash
ip route get <REAL_IP>
ip route get <REAL_IP> from "$PRO6000_PHYSICAL_SOURCE_IP"
```

## GitHub

If direct Git access falls into fake-IP:

- use a codeload tarball when appropriate;
- resolve the real IP through public DNS outside the server;
- bind the approved physical source IP;
- add `--resolve` for redirect/codeload domains as needed.

```bash
curl --noproxy '*' \
  --interface "$PRO6000_PHYSICAL_SOURCE_IP" \
  --resolve HOST:443:<REAL_IP> \
  -L --fail --show-error -o <archive> <URL>
```

Do not use `--insecure`.

## Hugging Face

The official endpoint may remain unavailable even when a mirror works. A
working mirror does not justify mapping the official domain to a mirror IP.

Prefer:

```text
HF_ENDPOINT=https://hf-mirror.com
```

Only after confirming the active network path. For Python clients, a mirror
endpoint alone may not bypass fake-IP or policy routing.

## Safe Changes

Do not modify `/etc/hosts`, mihomo, firewall rules, or system routes without
explicit approval and a rollback plan. Prefer checks scoped to one command.
