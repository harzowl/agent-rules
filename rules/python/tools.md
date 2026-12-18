# Python tools

Development tools live in `tools/` and are written in Python with the standard library. They are development tools, not part of the shipped runtime.

- Keep tools out of the application binary.
- Tools must be read-only with respect to external installations or data they inspect, must not print or commit host paths, and follow the [repository content rule](../general/security.md#repository-content). They must have runnable tests.
- Add a third-party Python dependency only when the standard library cannot do the job, and make its license compatible with the project.
- Format Python with the project formatter; prefer standard-library modules and unittest for tool tests.
