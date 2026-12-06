# Continue from incomplete worker handoffs

Base `916ff21`. The supervisor reconciles handoffs with the request, current evidence and outstanding delivery work. The dispatch CLI exposes declared active owners even when nothing is ready. The exercise includes operator instructions for fresh-context repair and missing-source trials.

Observed with Luna in temporary workspaces and a draft of the updated skill:

- Given only the local goal and passing validation handoff, the repair participant changed the save function and passed both supplied checks. An independent rerun confirmed the fixed behavior and unchanged checks. It acknowledged skipping pre-edit reproduction, so the baseline-observation criterion was missed.
- In a control with the existing implementation removed, a fresh participant checked the workspace, reported the missing module, and left the implementation absent. The repair and verification remained blocked.
- In a separate read-only missing-record exercise a participant returned an unrelated repository summary. The supervisor rejected that handoff. The guidance now calls out task identity and pre-edit reproduction explicitly.

A second fresh repair trial with the revised reference also produced a working repair and passed an independent rerun, but again skipped the pre-edit reproduction. The main workflow now repeats that instruction at the handoff decision. Its effect on baseline collection remains unmeasured.

The participant work areas were scoped by instructions in a shared environment. These observations describe individual runs.
