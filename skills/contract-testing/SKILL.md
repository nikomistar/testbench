---
name: contract-testing
description: Check compatibility across a consumer and provider boundary such as an HTTP API, webhook, event, RPC or shared package. Use to design or verify request, response and message contracts, version changes, provider checks and consumer expectations. Internal logic and full end-to-end journeys need different tests.
---

# Contract testing

Establish which interactions each side promises and test those promises independently. Keep checks local by default.

## Identify the agreement

Read project instructions, the requested change and the actual consumer and provider entry points. Name their versions, deployment order, transport and provider state. Find the applicable schema, approved examples, consumer expectations or published compatibility policy. Prefer the project's existing contract runner and artifacts.

Separate normative requirements from current implementation details. If an approved schema and a deployed consumer disagree, report the conflict and its impact. Avoid regenerating the expected contract from the implementation being checked. Generated types and a mock shared by both sides can hide the same mistake.

Choose a high-impact interaction. Record the input, observable success, a relevant failure and the client's required handling. For an event, include its envelope, version and delivery guarantees when specified. For a package, identify the exported call, supported inputs, returned values and promised errors.

## Exercise the boundary

1. **Consumer.** Run the real client or parser against a controlled local transport. Capture what it sends and compare method, path, headers and serialized body where applicable. Return independent success and error examples. Assert parsed values, mapped failures and required effects. In Vitest, replace the network boundary while keeping the actual serializer and response decoder.
2. **Provider.** Arrange a known local state and submit a contract example to the real handler, publisher or package export. Check the actual serialized output against the agreed constraints. For events, capture what the publisher emits and separately exercise the subscriber. A mock provider passing its own example leaves the real provider unverified.
3. **Compatibility.** Distinguish absent, explicit null, zero and empty values. Test required fields, types, units, enum changes and error shapes where relevant. Permit extra fields when the contract allows them. Assert exact ordering, dynamic values or full snapshots only when promised. For example, an optional field may be absent while a present null still violates its string type.
4. **Rollout.** Compare an old consumer with a new provider when the provider deploys first. Check the reverse pairing when clients can update first. A new required request field can break older callers. A new response enum value can break an exhaustive reader. Test actual supported pairs when available and label predicted risks separately.

Use synthetic fixtures and local dependencies. Avoid live credentials, shared environments, publishing contracts or accepting new baselines without an explicit request. Preserve existing changes. For review-only work, leave files unchanged. When asked to add tests, keep changes in the relevant test suites and fixtures unless an interface change is also requested.

## Report compatibility by interaction

Verify the selected tests ran. For each interaction report the contract source and version, consumer and provider versions, which sides actually ran, expected and observed values, commands, test locations and changes. Show the smallest redacted failing payload and the consequence for the other side. Separate a proven incompatibility from an unavailable side, missing specification or setup failure. A successful schema check alone covers only the checked shape.

If a break is confirmed, suggest a compatible change or migration order and name the check that should protect it. Do not silently rewrite the contract to make a failing test pass.
