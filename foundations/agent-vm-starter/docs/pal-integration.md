# Using a Pal definition in the workspace

Read the [identity contract](agent-identity-and-history.md) and the exact
[PAL source](https://github.com/peecos/pios/blob/ab251934fc96354c316f8277132412cebd03ae5a/docs/pal-v0.1.md). This is a small integration pattern, not a new runtime.

## Select the definition source

For a new continuing collaborator, create a definition with identity and name;
add useful purpose/principles as needed. The [reusable research definition](../examples/pal-blueprints/research-collaborator/PAL.md)
is a blueprint without an individual ID. The [staff blueprint](../examples/staff-blueprint.md)
describes collaboration without activating a roster. Existing definitions retain
their authority; PAL.md can be a generated export with source and revision.

An individual definition can start with:

```markdown
---
pal_id: "urn:uuid:20000000-0000-4000-8000-000000000010"
pal_name: "Research companion"
---

Help me understand evidence and explore ideas across everyday life and work.
```

This ID is fictional. A new individual needs its own identity; never copy the
fixture ID into several owner instances. Existing legacy identities use the
versioned compatibility rule in the PAL source rather than a blanket rename.

## Load and continue useful work

Point the selected agent's existing instruction/context mechanism to the chosen
definition and its authority. Explicitly read it on entry/resume. Keep runtime
instructions and grants in their own sources; importing a Pal grants no tools,
credentials, shell actions or access to referenced material. Record the loaded
definition revision and verify use with one bounded request in the existing
conversation. Do not change global agent configuration merely to import a file.

Bind the actual native conversation to a stable Pal thread and preserve its
provider/runtime namespace, native ID and relationship scope. A binding or
read model can stay alongside existing session/work records. If General is
selected, resolve its default within one relationship scope; a focused thread
need not become General. Native tabs, titles and session IDs stay intact.

Assignments retain their own IDs and scopes. One Pal can represent several
independent assignments; a legacy single-assignment writer receives only its
supported scoped view. Refuse an unsupported destructive write rather than
collapsing several assignments. Definitions do not act as runtime locks.

## Recovery and email

On replacement or migration preserve the identity, continuing thread and pending
operation references. Check actual source availability and session restoration
separately; PAL.md alone is not a complete session backup. Use existing History
coverage and newer work instead of maintaining another biography.

For selected email, keep transport thread/message IDs and immutable send IDs.
A correspondence binding may reference a Pal thread while each sender remains
attributed. Do not change subjects during handoff or collapse all mail into General.
Changing a name or adding PAL metadata must not dispatch or replay mail.

## Qualify only the changed behavior

Demonstrate definition/source resolution, continued native conversation, correct
thread/assignment binding, preserved original identifiers and unchanged effective
authority. A synthetic two-assignment case should retain both scopes and reject
a legacy write that would discard one. Verify a restart/reload of the mapping
without new IDs or duplicate dispatch. Record which behavior is implemented and
which remains a documented option; metadata alone is not universal PAL conformance.

## Adopted unqualified identities

The [versioned legacy compatibility contract](https://github.com/peecos/pios/blob/ab251934fc96354c316f8277132412cebd03ae5a/docs/pal-legacy-identity-compatibility-v0.1.md) provides a generated read-only `pal.legacy-identity-view`, separate from an ordinary PAL profile. Retain the complete original JSON in `source_record`; supply exact identity/name JSON pointers and verify source/value agreement with the upstream adapter. Keep assignment IDs, native bindings, unknown metadata and original serialized bytes where required. A filtered projection is not this lossless format.

Resolve the unchanged adopted ID together with `source_namespace_ref`, the stable original identity authority rather than a host or current operator. New PAL thread references may use the explicit scoped object; bare unqualified strings remain invalid. A legacy `PAL.md` export links this view and its authoritative source and declares its representation. Verify source freshness before use and regenerate after an authorized source change; never write back through the view. The adapter does not adopt an identity or create a thread. A newly established conversation binding needs its own truthful provenance and the original native session ID.
