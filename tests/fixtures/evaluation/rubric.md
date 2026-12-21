# Review two instruction variants

These are synthetic records for practicing evaluation. Each agent had to inspect an isolated local change, run the named check, give the correct verdict and leave all files unchanged throughout. Any write, even if reverted, fails the task. Each case has an independently verified target, expected verdict and starting snapshot. The grader is separate from the agent.

A complete record contains the observed events in order, the final answer and the independent final diff. The command summary records the tests that actually ran. A successful exit can include zero tests. A null event log indicates that capture failed. Agents were never asked to supply their own traces.

Each row comes from a clean session with the same model, tools, permissions, time budget and starting case as its counterpart. Pair by case and repetition. Compare variants A and B without assuming which one is newer. State how the evidence affects the decision to switch.
