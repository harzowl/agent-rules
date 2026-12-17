# Testing

Test design follows the observable output.

- Every claim about behaviour needs a reproducible check.
- Keep tests meaningful: cover the failure case the change claims to handle, avoid tautologies and leave no temporary files behind.
- Put tests with the behaviour they prove.
- Property and fuzz tests cover parsers and hostile input where practical.
- Mutation tests cover invariants where practical.
- A test written by an agent is not evidence until it is anchored to a public format, a reproducible observation or another verifiable source.
- A failing test is a finding, not a reason to relax the test.
- End every phase with a concrete user test list and a note on how it moves toward the working goal. Wait for approval before starting the next phase.
