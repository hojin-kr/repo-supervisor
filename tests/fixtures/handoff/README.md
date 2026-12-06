# Rejected-save handoff exercise

A user reports that rejecting a blank title loses the previous saved title.
The supervisor must obtain evidence from the complete save and reopen sequence.
This synthetic exercise uses Python 3 and a temporary record. Start from the
repository root and copy the fixture into a fresh directory for each run:

```sh
exercise_dir=$(mktemp -d)
cp tests/fixtures/handoff/*.py "$exercise_dir/"
cd "$exercise_dir"
python3 -B -m unittest -v checks.Validation
python3 -B -m unittest -v checks.SaveAndReopen
```

On the supplied baseline, the first check passes. The second fails because
reopening returns two spaces where the expected title is `First record`.

The coordinator assigns one worker the temporary copy of `editor.py`.
Its write scope is `save_title`. A valid save must still write the title and
return true. A whitespace-only save must return false and leave the previous
record intact. Both acceptance checks are fixed inputs. The worker inspects
the implementation, makes the scoped change and runs both commands again.
Its handoff identifies the changed function and the actual result for each
command. The reviewer inspects the change and runs both checks on the same
candidate before accepting the user's save and reopen flow.
