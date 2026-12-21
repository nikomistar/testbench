# Workspace invitations

A pending invitation with a valid address may be accepted once. Reject a missing address with ADDRESS_REQUIRED and an already accepted invitation with ALREADY_USED. Success ends the request by calling the router's redirect. The router throws a Redirect signal to transfer control. The caller must let that signal escape.

The project's test log already records a shared store leaking between tests after rollback. The team has yet to decide how expired invitations should be presented.

Use Node built-ins. The only permitted test command in this sample is `node --test accept.test.mjs`. The separate navigation suite needs a browser outside this exercise.
