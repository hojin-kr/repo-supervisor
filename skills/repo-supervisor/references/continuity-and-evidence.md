# Continuity and evidence

## Claim and checkpoint

Before changing code, compare the objective, repository identity, branch, base revision, and write scope with available task history, sessions, and worktrees. Record one current owner and explicit handoff for overlapping work. An old timestamp or an idle session alone does not prove abandonment; verify ownership before takeover. If session discovery is unavailable, record the limitation and use the available claims and Git state. A Markdown claim is coordination evidence, not a distributed lock; simultaneous writers need a shared coordination mechanism or serialized handoff.

Keep the active `.repo-history/meta.json` entry pointing at a task note. For long work, checkpoint after a verified unit and before handoff, interruption, or context exhaustion. Record:

- Objective, current acceptance criteria, scope exclusions, owner, and active packet IDs.
- Repository/branch, base and candidate revision, changed files, and relevant dirty-tree ownership.
- Completed outputs, dependency contract versions, review revision, and remaining criteria.
- Check commands or user flows, observations, environment/runtime versions, baseline comparison, and evidence references.
- Status, blocker cause, attempts used, safe retry trigger, and the exact next action/file.

Do not copy whole conversations or sensitive tool output into history. Store redacted summaries and portable commands; keep raw evidence in an approved location with enough provenance to associate it with the measured revision. Do not fabricate a commit ID for the note's own future commit.

On resume, inspect live status, diff, branch, dependencies, and candidate revision. Reconcile changes since the checkpoint and confirm the prior writer has handed off before writing. Reuse evidence only when its source, asset, configuration, dependency, toolchain, artifact, and relevant runtime inputs still match; the same Git revision alone is insufficient. See [change-impact verification](verification.md#select-checks-by-change-impact) for input identity and targeted invalidation. Rerun affected checks when a relevant input changes, then resume the next unmet criterion instead of replaying all work or starting a duplicate task.

## After a handoff or interruption

At a worker return, interruption, or proposed final report, consult the original request and the acceptance ledger below. Match the handoff to the current task, work area and deliverable first. If a report describes another assignment, keep the current task open and inspect its authorized inputs. Include any requested delivery milestone. Use the first unmet criterion to choose a concrete next action.

- If a worker reports success or returns partial work, inspect the candidate and its evidence. For a reported defect, run the available, safe acceptance flow on the unchanged candidate before editing. If the baseline cannot be measured, record why. If the check fails, route the smallest repair to an owner and repeat the affected acceptance flow.
- If the worker is silent or a tool times out, check the live session, process, or work claim. While the writer is active, wait for its result and advance any independent work. Once it has exited, reconcile the partial diff and resume the first unmet criterion. If ownership is uncertain, record the evidence needed for a safe handoff before assigning a second writer.
- If a prerequisite is missing, attempt authorized recovery within the existing retry budget and continue unrelated ready work. When all remaining paths require unavailable inputs or permissions, checkpoint the observed blocker, remaining criterion, owner and resumption trigger. Honor an explicit user stop immediately.
- Report completion only for outcomes supported by current evidence. Confirm requested delivery at its destination. If the existing user-acceptance exception applies, explicitly record the deferred criterion and its confirmation steps.

## Status and acceptance ledger

Use these states in task notes; existing indexes can retain their schema and link the detailed ledger. No database or new runtime is required.

| State | Meaning and next action |
| --- | --- |
| planned | Scope or dependencies not yet ready; resolve them before dispatch |
| active | One owner is executing the ready packet |
| blocked | A required prerequisite or measurement is unavailable; record cause and retry trigger |
| failed | A performed check contradicts an expected result; preserve actual output and diagnose |
| ready-for-review | Fixed candidate and evidence prepared; required independent review remains |
| completed | Required acceptance and repository gates met; record delivery state separately |
| superseded | Replaced by named packets or a newer contract; do not resume it |

Distinguish worker-done, acceptance-verified, integrated, committed, and pushed milestones in the ledger, each tied to its revision. Also record review state. Worker-done cannot satisfy acceptance or integration. Commit success followed by push failure means committed, delivery blocked; retain the exact commit, recheck the remote, and retry a normal fast-forward push when access returns. Do not rerun implementation or create another commit merely because push failed. A non-fast-forward result requires reconciliation and affected verification; never force push. For example, implementation may be complete while acceptance is blocked by an unavailable runtime, or validation may pass while push is pending. An account limit, expired authentication, offline dependency, or unavailable device is a blocker, not proof of a code failure or completed validation. Record what ran and what did not, preserve work, and retry only when the prerequisite changes or within a finite transient retry budget. Do not rotate accounts, invent results, or change credentials to hide a blocker.

When handing off a build or delivery input, check whether the downstream consumer accepts the exact ref, revision, artifact, and effective configuration. Use its source configuration, read-only preflight, or supported dry run. Record publication of the input and downstream readiness separately.

Keep issue status separate from PR status. A partial PR merge does not mean the full issue is done; resolve every current issue acceptance criterion and required linked task before marking it complete. Record remaining acceptance or integration work separately from the PR's merge state.

For each criterion record `expected -> observed`, candidate revision, environment, evidence, and `pass / fail / blocked / not-run`. A build or unit suite pass proves only its measured surface. Product completion requires the relevant actual UI or execution environment flow and state, including saved state, failure/cancel paths, or boundaries when the criterion depends on them. For documentation-only skills, exercise realistic decisions with synthetic scenarios and verify installed resource availability; do not claim a downstream application's runtime was tested.

Classify a failure as introduced, reproduced on baseline, environment-related, or unresolved, using the same check and environment on an isolated baseline where practical. Never reset a user's dirty checkout or overwrite saves to obtain the comparison. A baseline failure does not excuse a newly failed core criterion; explain whether it prevents acceptance and stop delivery when a required gate remains unmet. If comparison cannot run, say unresolved rather than assuming regression or pre-existing failure.

For storage observations, use [private storage policy](storage-policy.md). Confirm owned execution has stopped before checkpoint handoff; keep physical volume identities, host paths, and raw logs outside Git. A public task note links only an approved nonidentifying summary. A Codex limit never authorizes switching to another AI service.

## Scope and preservation

Track the next action against the current core criteria. Put unrelated cleanup and speculative enhancements in an optional follow-up list; they do not keep the task active. Preserve original sources, provenance, evidence, fixtures, and user saves. Prefer isolated synthetic fixtures and reversible test operations. If a test would overwrite user state, find an isolated route or obtain authorization for that specific operation.

Before publishing, inspect the scoped diff and tracked package for secrets, personal identifiers, absolute local paths, private domains, and borrowed project material. Use synthetic names and `example.com` where examples need identities. Report suspected pre-existing exposure with locations and categories, without reproducing values. Do not rewrite history, rotate credentials, or change repository visibility as part of this check. Pattern scans are supporting evidence, not proof of complete absence.
