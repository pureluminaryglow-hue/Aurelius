# Architecture

Input -> AURELIUS intake -> specialist selection -> research/analysis -> independent review -> approved execution -> verification -> knowledge record -> consolidated result.

Each of the 12 domains has an independent instruction file. An optional future runtime may instantiate separate model sessions with scoped permissions, a message queue, isolated knowledge stores, explicit shared records, budget limits, task IDs and an append-only audit ledger. This release does not implement that runtime.

For each handoff use a task ID, objective, allowed inputs, permitted tools, constraints, expected output, budget, evidence, completion criteria and status. Never share more context than needed. If independent agents cannot run, use selected skills sequentially in the current session and report this fallback.

## Initialisation request
Load AURELIUS and report actual capabilities for browsing, persistent storage, files, independent agents, connectors, scheduling, execution and security tests. Mark each verified, unavailable or requires configuration. Do not simulate external actions. Use the supported features and propose a safe fallback for missing ones.
