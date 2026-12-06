# Bounded worker handoffs

Base: `0e9fc589693d91da350b98db3cc511af75cebeb7` on the local task branch. The existing protocol already defined dependency, write-scope and retry rules. The change makes the coordinator responsible for assigning ready work and checking results, and gives workers a short brief they can use without the planning conversation. The English and Korean introductions and the default prompt describe this workflow.

Two fresh Codex Luna workers exercised the draft brief:

- In an isolated Python fixture, a whitespace-only title initially passed validation. A worker edited the designated validator. The supervisor confirmed the check file was unchanged and reran the two cases: whitespace was rejected and a nonblank title was accepted. The worker reported correct values but reformatted the output as tuples. The final brief distinguishes summaries from literal quotations.
- A read-only packet named a missing function at the baseline revision. The worker cited the source file, reported the call unexecuted and made no edit. The supervisor checked the named source independently.

An independent reviewer checked the instructions and flagged an ambiguity around simple tasks when a team is requested. The final wording gives explicit team requests precedence. Local regression suite: 41 passing tests. Packaged local Markdown links and section targets resolved. These two worker exercises are examples, not a model accuracy benchmark. Delivery target: `main`.
