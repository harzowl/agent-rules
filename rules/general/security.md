# Security and public records

Issues, pull requests, docs, logs and traces are public unless the repository states otherwise.

- Never include local paths, temporary directories, local configuration files, machine-specific values, hostnames, usernames, credentials or personal environment details.
- Do not paste local test commands, shell transcripts or private logs. Describe reproduction and verification in project terms.
- A documented project command is allowed only when it is not tied to a local file or directory.
- Never attach private data or files that are not licensed for publication.
- A log or trace intended for sharing contains no local path, user name or private contents.
- Crash reports and minidumps stay local. There is no telemetry.
- Do not echo secrets in tool output or failure reports. Name the file, line and class only.

A repository's hygiene scan rejects local paths, credential shapes, machine-local names and repository-specific facts from shared content.
