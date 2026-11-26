# Visual and input verification

- Scope. Make the skill's visual review apply to the running interface and capture reusable lessons from input, state-transition, and build-handoff failures.
- Baseline. Clean `main` at `37dd2a465dc1d5b2bacbc8e22589a2ffc0e5a621` included the artwork correction loop. The existing suite passed 38 tests.
- Review. The visible symptom, its implementation cause, and the behavior after input need different evidence. Preserve the reported input path, examine stale actions after a transition, and identify the effective generated configuration before retrying. Confirm what the receiving build or delivery service accepts.
- Changes. Added an entry point for visual inspection of actual captures, an input and side-effect section, and specific checks for conflicting staging outputs and delivery handoffs. The artwork loop now protects focal content and usable input regions together. Examples use generic product scenarios.
- Validation. The full repository suite passed 41 tests, including installed-package links and helper execution, public content checks, and the new guidance regressions. `git diff --check` passed.
