# Authentication Change Safety

This procedure applies to `authorized_keys`, `sshd_config`, SSH key material,
and authentication entries in `known_hosts`. It is a separate high-risk task,
never a substep of asset migration, download, synchronization, or connection
repair. These objects and their permissions are production configuration.
Asset migration must treat them as immutable.

## Hard Stop

Stop before the first write when any condition is true:

- the task is primarily an asset migration;
- migration would run `chmod`, `chown`, `rm`, or `mv` on an authentication
  object;
- the SSH permission assertions fail;
- the host has only one shared login credential set;
- the current primary SSH session is missing or unsafe to retain;
- no second independent SSH session, admin console, or physical terminal
  exists;
- the exact authorization file, owner, mode, backup, and rollback method are
  not known;
- the operator cannot retain a live recovery session until verification ends.

Do not weaken SSH authentication to make a transfer work. Split the work into
an asset task and a separately approved access-control task.

## Permission Assertions Only

Run the read-only checker before migration and before any separately approved
authentication task:

```bash
python scripts/check_ssh_permissions.py --home "$HOME"
```

It asserts:

- `/home/<user>` is owned by the account and is not world-writable; OpenSSH
  `StrictModes` may also reject group-writable homes;
- `/home/<user>/.ssh` is exactly `700` and owned by the account;
- `/home/<user>/.ssh/authorized_keys` is exactly `600`, owned by the account,
  regular, nonsymlinked, and nonempty.

The checker records and reports actual modes and owners. It performs no write.

If any assertion fails:

1. stop;
2. report the path, observed mode, observed owner, and expected state;
3. preserve the current session;
4. use a separate approved authentication-recovery task.

Never run `chmod`, `chown`, or a restore command automatically to make
`StrictModes` accept a key. Permission repair is an authentication change, not
migration cleanup, and requires a rollback plan.

## Two Independent Channels

Before any authentication change, require both:

1. the current primary SSH session; and
2. a second independent channel, such as:
   - another non-multiplexed SSH session;
   - an administrator console;
   - BMC, IPMI, or cloud console;
   - a physical terminal available to an administrator.

A key, password, session, or console merely planned for later does not count.
The current session and the second channel must not depend on the same socket,
script, or in-memory connection. Record only the channel type, verification
method, verifier, and UTC verification time; do not record secrets.

Before the first write, every mutation script must reject missing fallback
evidence. Keep the current session open until a new independent login succeeds.
Do not let one script modify the configuration and then perform its own
verification; verification must be a separate connection and observation.

## Temporary Key State Machine

The append phase may use a reviewed script after all checks pass. Temporary-key
removal must never be automatic. It is a separate, rollback-capable task.

Use one fixed marker in the temporary key comment:

```text
ssh-ed25519 <public-key-data> # PRO6000-EPHEMERAL:<validated-unique-token>
```

The marker token must be nonempty, unique, and match a strict allowlist such as
`[A-Za-z0-9._:-]+`. Match the complete public-key fields and the exact marker.
Never remove lines using a regex built from an unchecked variable.

### 1. Backup

Create a read-only backup beside `authorized_keys`, under the same owner. Set
the backup to mode `0400`. Record:

- absolute file identity without printing key contents;
- line count;
- SHA-256;
- owner and mode;
- backup path;
- UTC timestamp and operator.

The backup must exist and its SHA-256 must match the source before continuing.
Do not store the backup in Git or a shared project directory.

### 2. Append

1. Validate both the current session and second-channel evidence.
2. Require a nonempty validated marker and a parseable public key.
3. Confirm the marker and public-key blob are absent from the current file.
4. Read the original bytes.
5. Write the original content plus exactly one complete key line to a temporary
   file in the same directory.
6. Preserve owner and mode, flush the file, and atomically replace
   `authorized_keys`.
7. Re-read the file and verify exactly one marker, the expected key count, and
   a nonempty result.

`os.replace` in a reviewed Python script is preferred. A shell append is not an
acceptable substitute.

### 3. Verify A New Session

Open a new, non-multiplexed SSH session using the temporary key. The original
session does not prove that new authentication works.

Require all of the following before transfer:

- the new session authenticates as the expected account and host;
- the session does not reuse the original connection;
- a harmless read-only command succeeds;
- the second independent channel is still available.

If verification fails, stop. Keep the original session and backup; do not run
cleanup.

### 4. Transfer

Run only the approved transfer. Do not combine transfer and authorization
cleanup in one shell expression. Record the transfer outcome and retain the
backup.

### 5. Verify The Original Primary Key Before Cleanup

Before writing:

1. Require the marker to be nonempty and present exactly once.
2. Require `authorized_keys` to be nonempty.
3. Require the original key count and fingerprints to match the backup.
4. Require the current file hash and line count to match the post-append
   manifest.
5. Open a new, non-multiplexed SSH session that offers only the original
   primary key and confirm it logs in while the temporary key is still present.

If key counts, fingerprints, or primary-key login verification fail, stop and
keep all recovery channels open. Do not remove the temporary key.

### 6. Separate Temporary-Key Removal

Start this as a separate rollback-capable step after Step 5. Do not combine it
with transfer, connection setup, or verification.

Remove only the exact temporary key line and exact marker. Write the proposed
result to a temporary file in the same directory. Require:

- the proposed file is nonempty;
- the original key count and fields are unchanged;
- the temporary marker count is zero;
- owner and mode are preserved.

Then atomically replace `authorized_keys`.

### 7. Verify The Primary Key After Removal

Open another new, non-multiplexed SSH session using the original primary key.
The already-open recovery session is not sufficient proof.

Retain the backup until this session succeeds and the owner accepts the result.
Only then may an exact, reviewed cleanup remove the backup.

## Mandatory Abort Conditions

Enter `SSH_LOCKOUT` and stop immediately when:

- the marker is empty, ambiguous, duplicated, or missing;
- the authorization file is empty or would become empty;
- the SSH permission assertions fail;
- the current session is unavailable or only one login channel exists;
- the known original key is absent or cannot be verified;
- original key count or fingerprints changed before cleanup;
- primary-key login fails before temporary-key removal;
- a proposed output changes unexpected key lines or file ownership;
- an independent session fails to authenticate;
- primary-key verification fails after temporary-key removal;
- a backup is missing, mutable, or no longer matches its recorded hash;
- the only recovery channel is the session currently being used for mutation.

Do not continue cleanup merely because the current session remains open.

## Forbidden Cleanup Patterns

Do not use:

```text
grep -v "$EMPTY_VARIABLE"
grep -v "$marker"
rm -f ...
```

Do not nest a remote shell variable and `$()` inside PowerShell double quotes.
Do not construct a removal regex from an environment variable. Do not use a
broad pattern such as a key comment, email address, or partial key blob.
Do not hide either a change or its verification inside a single inline script.
Do not use `chmod` or `chown` as automatic permission repair.

Use instead:

- an uploaded and reviewed Python or shell script;
- a fixed, validated marker;
- a nonempty marker assertion;
- exact complete public-key field matching;
- a same-directory temporary file;
- expected line-count and key-count checks;
- `os.replace` or a checked same-filesystem `mv`;
- a preserved read-only backup;
- independent post-change SSH verification.

## SSH_LOCKOUT Recovery

`authorized_keys` is the account-level login allowlist. It is not the server
host key and does not contain research data or private keys. Removing or
breaking it does not erase data, but it rejects every user whose key no longer
matches that account.

An SSH session established before the file change is not immediately
terminated. It may remain usable while new logins fail. Recovery therefore
depends on one of:

- the still-live recovery session;
- an administrator console;
- BMC, IPMI, or cloud console;
- a physical terminal.

During `SSH_LOCKOUT`:

1. Keep every live session open.
2. Do not close the session, restart `sshd`, reload the host, or reboot.
3. Run the permission checker and report failures without changing modes or
   owners.
4. Verify the backup hash, line count, owner, and mode.
5. Restore the exact backup only through a reviewed atomic authentication task.
6. Verify a new login before closing any recovery session.
7. Preserve evidence of the failed change for review.

Rebooting closes the live sessions that may be the only recovery path. Never
reboot as an automatic lockout response.

If OpenSSH `StrictModes` rejects an otherwise valid key because a migration
changed home or `.ssh` permissions, do not "fix" it with an agent-run `chmod`.
Report the mismatch and have an authorized operator perform a separately
approved permission repair using the second recovery channel.

## `sshd_config` And `known_hosts`

The same two-task and two-channel rules apply to `sshd_config` and
authentication-related `known_hosts` changes.

- Validate a candidate `sshd_config` with `sshd -t -f <candidate>` before
  activation.
- Keep an exact backup and use an atomic replace.
- Do not reload or restart SSH until a second independent channel is proven.
- Do not disable host-key verification or erase a host-key mismatch merely to
  make a transfer proceed.
- Treat a `known_hosts` change as authentication configuration, not cleanup.
