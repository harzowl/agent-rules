# Reviewing changes

Review the complete diff and every affected file before calling a change done. Passing checks is necessary but not sufficient.

## Code

Apply the code rules that apply to the repository and check the result as a whole, not only the edited lines.

- Check that every change has a clear place in the existing ownership, modules and APIs. If it makes a function, file or interface messier, simplify or move it instead of adding another layer.
- Remove accidental duplicates, dead or placeholder code, commented-out code, stray debug output, unused items and leftover test scaffolding introduced or exposed by the change.
- Reject redundant wrappers, one-caller abstractions, impossible-state guards and validation already enforced by types or derives.
- Avoid unnecessary allocations, temporary collections, formatting and repeated lookups in hot paths.
- Check that errors are propagated or handled intentionally and that fallbacks are not presented as verified facts.
- Verify APIs, commands, settings, fields and format details against the code and source documentation instead of trusting plausible names.
- Keep tests meaningful: cover the failure case the change claims to handle, avoid tautologies and leave no temporary files behind.
- Remove unrelated edits, drive-by renames, formatting churn and generated changes outside the change's purpose.
- Fix every finding, or state the concrete reason beside the code when a pattern is intentional.

## Documentation

Review under the documentation rules, reading each affected page as a whole as a new user would.

- Make sure the page reads clearly in order and that every heading, paragraph and example earns its place for the end user.
- Check that the change does not add another copy of a rule, list or example; link to its canonical home instead.
- Fit new text into its existing section, replace superseded text and remove contradictions or change narration.
- Verify names, links, examples and claims against the resulting code and checks; do not document enforcement or behaviour that does not exist.
- When a change adds, promotes or amends a rule, apply [rule placement](rule-placement.md#adding-promoting-and-amending-rules) to the complete rule set.

## Agent-authored changes

Every agent must review its complete diff under this page before calling the change done. Passing checks does not excuse leaving invented APIs, plausible fallbacks, duplicated helpers, placeholder or dead code, weak tests or messy documentation in the change.
