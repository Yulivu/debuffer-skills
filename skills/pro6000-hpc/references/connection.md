# Pro6000 Connection

Connection values are local configuration, never skill content.

Required environment variables:

```text
PRO6000_HOST
PRO6000_PORT
PRO6000_USER
PRO6000_IDENTITY_FILE
```

Optional logical SSH alias:

```text
Host pro6000
    HostName ${PRO6000_HOST}
    User ${PRO6000_USER}
    Port ${PRO6000_PORT}
    IdentityFile ${PRO6000_IDENTITY_FILE}
    IdentitiesOnly yes
    ServerAliveInterval 30
    ServerAliveCountMax 3
```

SSH config expansion support differs by client. Generate the real local config
outside the repository if the client does not expand these variables.

## Key Handling

- Keep the identity file outside the repository.
- On macOS/Linux: directory mode `700`, key mode `600`.
- On Windows: restrict inherited key permissions to the current user.
- Verify the host-key fingerprint through an independent trusted channel.
- Never paste a private key into chat.
- Never put a private key, password, token, or fingerprint in Git.

## Authentication Read-Only Boundary

Normal connection setup is read-only with respect to account authorization.
Do not edit `authorized_keys`, `sshd_config`, SSH key material, or authentication
entries in `known_hosts` to repair a transfer or connection.

- `authorized_keys` controls which keys may log in as the account.
- `known_hosts` records which host keys the client trusts.
- Editing either file uses a different failure domain and requires a separate,
  explicitly authorized authentication-change task.
- If only one shared login credential set exists, stop instead of changing it.

Read `auth-change-safety.md` before any approved authentication change.

Run `python scripts/check_pro6000_config.py` before the first connection.
