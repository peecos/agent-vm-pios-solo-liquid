# Optional shared agent email

One shared inbox may serve an owner's agent environment across machines. Use
separate inboxes for separate owners or confidentiality boundaries. Subjects
identify a speaking position and a stable conversation reference; names, provider
thread IDs, work IDs, stable position IDs and runtime/session IDs stay distinct.
New topics start new conversations; replies retain the subject/reference chain.
On handoff, preserve the conversation and identify the current speaker in the
signature. Reuse existing History/context and preserve uncertain operations.

The workspace transport is independently useful. Native PIOS has no implicit
mailbox or direct credential access; native intake/processing requires its own
governed integration. A mail connector is transport, not an embedded agent
framework. Claude Code CLI and Codex CLI remain the recommended actual agents;
command tests do not prove a model session has used them.

## Interface and selected first profile

The [shared inbox skill](../skills/shared-agentmail/SKILL.md) documents
`pios-mail status`, paginated `list`, `read`, `draft`, `show`, `operations`,
`send` and `reconcile`. A local Unix socket authenticates OS callers. The
credential is held by a dedicated nonlogin service through systemd credentials.
Workspace agents share the workspace OS principal and therefore mailbox access;
agent labels are attribution, not access-control boundaries.

There is no model invocation, timer, automatic reply, public webhook, attachment
execution or direct Core access. The service starts on socket demand and remains
idle without requests. Plain text, escaped HTML and quoted reply history are
supported; attachment transfer is not in this first profile. Owner-selected
recipients are enforced by the connector. Each send requires an exact reviewed
draft hash and reference to the particular owner request. This reference is an
attribution/audit field, not cryptographic proof of a human decision. Caller
instructions and existing owner-session authority remain controlling.

Send operations have durable UUIDs, immutable payloads and explicit draft,
attempting, uncertain and sent states. Recording provider acceptance precedes
readback. An uncertain send is never automatically resent, including after the
provider's idempotency window expires. Reconciliation is read-only and bounded;
if incomplete or unmatched, retain the operation for operator investigation.
A provider receipt is not recipient delivery, owner acknowledgement or a decision.

The intended subject is `[Agents · Builder · CONVERSATION] Topic`. For existing
incoming threads, keep the sender's subject. AgentMail thread IDs are distinct
from Gmail thread IDs. Real Gmail grouping/header behavior remain acceptance
observations, not guarantees supplied by subject formatting.

## Installation and custody

`deploy/agentmail/install_mailbridge.py` is a one-time optional addon for the
existing qualified Ubuntu reference while its setup phase is quiescent. It
receives an already verified inbox-scoped key only on stdin, installs protected
configuration, a dedicated service, local CLI/skill, private operation state,
and a receipt. Do not rerun combined bootstrap or replay a partial installation.
Verify exact source bytes, phase and handoff first.

Select an inbox-scoped key with explicit inbox_read, message_read and message_send
permissions only. Bearer-key replies use message_send; recipient/action restrictions
are enforced locally. Keep provisioning keys in their declared recovery custody.
Provider key values must not enter argv, logs, chat, Git, History or shared folders.
Account/billing policy still governs paid use; a supplied key is not evidence of
its billing plan. The installer sends no email. Instance addresses, key metadata,
correspondents, live checks and recovery references belong in private records.

## Qualification, rollback and transfer

Synthetic tests cover distinct topics, exact-draft checks, recipient/caller
refusals, duplicate/concurrent sends, uncertain-send restoration, readback failure,
quoted replies, HTML handling and pagination. One independent agent reviews the
full boundary before activation. Actual checks cover installed ownership, secret
isolation, native denial, provider read connectivity, service restart and preserved
phase/handoff. Gmail/send tests require specifically requested messages.

Disable both `pios-agentmail.socket` and `pios-agentmail.service` to stop access;
retain credentials and `/srv/agent/mailbridge/state` for recovery. Revoke only the
connector-specific key when selected. Restore original operation/conversation
IDs and reconcile attempted sends before further sends.

Images include neutral tooling/skill only, excluding mailbox/recipient binding,
credentials, operations, prior sessions and mail history. New-owner transfer
deliberately changes custody/correspondents, removes setup grants, and preserves
only selected recipient-owned correspondence. The installer has no poller or
standing communications role after handoff. Automatic replies or broader sending
and ingestion require separate selection, measured limits and recovery evidence.

## Drafts after restart or restoration

A service generation is intentionally kept only in memory. Drafts retained from
a previous generation cannot send automatically, including drafts from a backup
that predates an already completed send. `show` includes the immutable reply
message/thread/subject and whether restoration review is required. `reconcile`
searches for the original operation and never resends it.

If reconciliation finds a sent message, the original operation becomes sent.
No match is not proof that no send occurred. Only the host owner/operator, after
separately establishing that the exact original draft was not sent, may use
`pios-mail reauthorize-restored-draft --operation-id ID --payload-sha256 HASH
--owner-request-ref REF --delivery-outcome-ref EVIDENCE --confirmed-unsent`.
This root-only command requires completed reconciliation and retains the original
operation and payload. Never use it to clear an unresolved attempted/uncertain
send, invent outcome evidence or substitute a new operation. Ordinary workspace
agents cannot release this recovery hold. This conservative rule also applies
after ordinary service restarts; it trades automatic old-draft dispatch for
explicit reconciliation, without affecting read access or fresh drafts.
