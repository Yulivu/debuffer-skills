# Authentication Change Safety

This procedure applies to `authorized_keys`, `sshd_config`, SSH key material,
and authentication entries in `known_hosts`. It is a separate high-risk task,
never a substep of asset migration, download, synchronization, or connection
repair.

## Hard Stop

Stop before the first write when any condition is true:

- the task is primarily an asset migration;
- the host has only one shared login credential set;
- no independently verified fallback channel exists;
- the current SSH session is the only fallback;
- the exact authorization file, owner, mode, backup, and rollback method are
  not known;
- the operator cannot retain a live recovery session until verification ends.

Do not weaken SSH authentication to make a transfer work. Split the work into
an asset task and a separately approved access-control task.

## Required Fallback Channel

The operator must prove at least one channel that is independent of the
credential being changed:

- another valid public key controlled by a different identity;
- password login already verified for the account;
- BMC, IPMI, or cloud console access;
- a physical terminal available to an administrator;
- an existing SSH session that the operation will not close.

A key, password, session, or console merely planned for later does not count.
Record only its type, verification method, verifier, and UTC verification time;
do not record secrets.

Before the first write, every mutation script must reject missing or unverified
fallback evidence. The script must stop; it must not prompt for a weaker
override inside an inline shell.

## Temporary Key State Machine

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

1. Validate fallback-channel evidence.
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
- fallback evidence is still available.

If verification fails, stop. Keep the original session and backup; do not run
cleanup.

### 4. Transfer

Run only the approved transfer. Do not combine transfer and authorization
cleanup in one shell expression. Record the transfer outcome and retain the
backup.

### 5. Remove The Temporary Key

Before writing:

1. Require the marker to be nonempty and present exactly once.
2. Require `authorized_keys` to be nonempty.
3. Require the known original public-key fields to remain present.
4. Require the current file hash and line count to match the post-append
   manifest.

Remove only the exact temporary key line and exact marker. Write the proposed
result to a temporary file in the same directory. Require:

- the proposed file is nonempty;
- the original key count and fields are unchanged;
- the temporary marker count is zero;
- owner and mode are preserved.

Then atomically replace `authorized_keys`.

### 6. Verify The Primary Key

Open another new, non-multiplexed SSH session using the original primary key.
The already-open recovery session is not sufficient proof.

Retain the backup until this session succeeds and the owner accepts the result.
Only then may an exact, reviewed cleanup remove the backup.

## Mandatory Abort Conditions

Enter `SSH_LOCKOUT` and stop immediately when:

- the marker is empty, ambiguous, duplicated, or missing;
- the authorization file is empty or would become empty;
- the known original key is absent or cannot be verified;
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
rm -f ...
```

Do not nest a remote shell variable and `$()` inside PowerShell double quotes.
Do not construct a removal regex from an environment variable. Do not use a
broad pattern such as a key comment, email address, or partial key blob.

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
3. Verify the backup hash, line count, owner, and mode.
4. Restore the exact backup with a reviewed atomic script.
5. Verify a new login before closing any recovery session.
6. Preserve evidence of the failed change for review.

Rebooting closes the live sessions that may be the only recovery path. Never
reboot as an automatic lockout response.

## `sshd_config` And `known_hosts`

The same two-task and fallback-channel rules apply to `sshd_config` and
authentication-related `known_hosts` changes.

- Validate a candidate `sshd_config` with `sshd -t -f <candidate>` before
  activation.
- Keep an exact backup and use an atomic replace.
- Do not reload or restart SSH until a fallback channel is proven.
- Do not disable host-key verification or erase a host-key mismatch merely to
  make a transfer proceed.
- Treat a `known_hosts` change as authentication configuration, not cleanup.
