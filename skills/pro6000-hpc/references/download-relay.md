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

## Temporary Key Authentication Is Separate

Asset transfer must default authentication and authentication-file permissions
to read-only. Do not create or install a temporary login key, and do not run
`chmod`, `chown`, `rm`, or `mv` on authentication objects, as an incidental part
of a download.

If access genuinely requires a temporary key:

1. stop the asset-transfer task;
2. start a separately approved authentication-change task;
3. keep the current primary session and prove a second independent login or
   recovery channel;
4. follow `auth-change-safety.md` without shortcuts;
5. return to transfer only after an independent SSH session succeeds.

Keep the temporary private key on the relay, outside Git and shared project
folders. A missing second independent channel is a hard stop, not an invitation
to use the current shared key more aggressively.

## Download Verification

For every large artifact:

1. Record the authoritative URL and expected byte size.
2. Record the upstream MD5/SHA-256 when available.
3. Download to staging, not directly into canonical raw data.
4. Verify size before checksum.
5. Verify checksum before publishing into
   `/data/yuli/datasets/<dataset-id>/<revision>` or
   `/data/yuli/models/<model-id>/<revision>`.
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

Do not publish new artifacts into the legacy `/data/yuli/raw_data` or
`/data/yuli/weights` compatibility paths.

## Cleanup

- remove temporary public keys only through the documented atomic state
  machine;
- do not automatically remove a temporary migration key; use a separate,
  rollback-capable task after the original key count and fingerprints are
  verified and the primary key has logged in from a new session;
- remove exact temporary files through a reviewed script, never with
  interpolated `grep -v` or `rm -f`;
- remove temporary subscription, cookie, and token files;
- clear shell history containing secrets;
- stop temporary proxy ports;
- ask the owner whether to destroy or retain the relay instance.

Retain the authorization backup until the primary key has been verified from a
new session and the owner accepts the result. If verification fails, enter
`SSH_LOCKOUT` and do not reboot.
