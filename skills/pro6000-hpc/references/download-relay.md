# Authorized Download Relay

Use only when the Pro6000 host or local network cannot directly obtain an
allowed research resource.

## Topology

```text
local machine
  -> temporary authorized relay
  -> Pro6000
```

The relay may be direct or connected through an SSH tunnel/SOCKS proxy. Bind
proxy services to loopback and do not expose them publicly.

## Temporary Key Lifecycle

- Generate a temporary key on the relay.
- Install only the public key on the target when required.
- Keep the private key on the relay, outside Git and shared project folders.
- Remove the public key and temporary private key after transfer.
- Record whether the relay instance was destroyed or retained.

## Download Verification

For every large artifact:

1. Record the authoritative URL and expected byte size.
2. Record the upstream MD5/SHA-256 when available.
3. Download to staging, not directly into canonical raw data.
4. Verify size before checksum.
5. Verify checksum before publishing into `/data/yuli/raw_data`.
6. Reject HTML permission/error pages and unexpectedly small files.

For parallel chunks:

- give every chunk fixed absolute byte ranges;
- verify each chunk length;
- concatenate in order;
- verify total size and upstream checksum.

Do not combine fixed `--range` with unbounded `--continue-at`.

## Transfer

Use `rsync` with a private known-hosts file and explicit completion markers.
Record logs and verify target file count/size/checksum manifest.

## Cleanup

- remove temporary public keys;
- remove relay private key and known-hosts files;
- remove temporary subscription, cookie, and token files;
- clear shell history containing secrets;
- stop temporary proxy ports;
- ask the owner whether to destroy or retain the relay instance.
