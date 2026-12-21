---
name: stateful-testing
description: Model, generate, minimize and replay sequences of actions when a failure depends on earlier state. Use for interruptions, retries, reloads, undo, synchronization and multi-step browser journeys. For independent inputs use a single-call property check.
---

# Stateful testing

Find a short legal history that breaks a documented promise. Show the first observable divergence and a nearby sequence that still works.

## Model the promise

Read the request, project rules and the requirement. Separate the state the user sees from the durable record and external effects. State the starting state, legal actions, preconditions and what each action guarantees. Identify when a guarantee becomes due. An offline draft can be visible locally while a server copy is due only after successful synchronization.

Build a small independent model. Track stable identities, order, counts or balances at the level the rule specifies. Derive expectations from the contract and previous actions. Avoid calling the implementation to predict itself. Distinguish a repeated request from a new operation with the same content. Flag undefined transitions and disputed product rules separately.

## Generate and observe

For planning or inspection, give proposed traces and expected outcomes only. For authorized runs, use a resettable local fixture, synthetic accounts, controlled clocks and observable completion signals. Isolate the real command, storage and services under test. Stay within the requested budget and avoid real purchases, messages, shared state and destructive actions.

1. Start from a known snapshot for each trace. Apply identical actions to the system and the model. Compare the promised effects after each step, including effects that must be absent. Save the first divergence, action arguments, actual state and expected state.
2. Use the project's state machine runner or enumerate a small, bounded set of legal traces. Vary where an interruption, retry or second operation occurs. Include an uninterrupted control. Report the depth, actions, constraints and seeds or traversal order. Preserve histories with different hidden side effects even if their screens look identical.
3. For a browser journey, plan from the user's goal and inspect the actual controls. Drive the real UI in a fresh session. Preserve that session across steps intended to share state. Wait for a specific signal, then verify the correct record through an independent view when available. Separate simulated outages from real network events and model-only results from browser evidence.
4. Stop and classify setup errors, unstable timing and missing observations. Serial action sequences cannot establish concurrent safety. Only claim a race when the interleaving was controlled or observed.

## Reduce and replay

Remove actions or simplify data while preserving preconditions, identities and the same failure. Reset and replay each candidate. A shorter sequence that fails for another reason is a different finding. Replay the reduced trace from clean state alongside the control. State the search bounds before calling it shortest.

Report the initial state, exact steps, first divergence, expected and actual effects, control, reproducibility and remaining gaps. When tests are requested, preserve the reduced trace as a deterministic regression and keep broader generation where useful. Keep product code unchanged unless a fix was requested.
