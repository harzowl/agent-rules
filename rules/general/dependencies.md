# Dependencies

- Use the latest stable release and the features it provides.
- Before writing plumbing, check whether a maintained library already does it, then scan the workspace for an existing implementation.
- Read the release notes for every version between the locked and target versions, not only the newest one.
- Search the code for custom implementations the new version now provides, and adopt the upstream feature when it does the same job.
- Do not wrap a library in a thin abstraction unless the wrapper buys testability or isolates a boundary that may be replaced.
- Move coupled libraries together.
- Record a hold with the reason and the condition that unblocks it when a dependency cannot move.
- A blind bulk update is not an upgrade.
- Dependencies must be license-compatible with the project. Name a new dependency and its license in the pull request when the repository asks for it.
- A repository's contribution guide may add stricter checks, an allowlist or a pinned tool; follow it.
