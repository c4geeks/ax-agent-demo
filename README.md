# ax-agent-demo

A tiny Python repo with one deliberate bug, used as the workspace for an AX (Agent Executor) task in the
computingforgeeks.com guide [Google AX (Agent Executor) Tutorial](https://computingforgeeks.com/google-ax-agent-executor/).

`slugify()` turns every non-alphanumeric character into its own dash and never trims the edges, so
`python3 -m unittest -v` fails two of four tests. `AGENTS.md` tells the agent how to work in the repo.

The AX manifests from the guide live in `manifests/`.

License: MIT
