# Terminal Mode

Terminal mode is the state in which the documented mainline has reached its accepted terminal gate.

## Required behavior
When terminal mode is active:
- stop by default,
- do not propose a new gate,
- do not generate a new algorithm-development step,
- write/update a terminal summary report,
- allow only bounded terminal revalidation.

## Not allowed in terminal mode
- opening a new gate under the same scope,
- widening into default-off branches,
- using revalidation as a disguised new development branch.

## Leaving terminal mode
Terminal mode should only be left when a new scope is explicitly opened by updating the authoritative docs.
