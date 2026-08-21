# HeyGen OAuth/MCP mode

Read this reference only when the user selected a HeyGen OAuth/MCP route and the required tools are available. Tool names and schemas may change; inspect the live connector instead of assuming this document is an API specification.

## Authorization boundary

- Confirm the user has authorized the intended paid render, not merely authentication or a preview.
- Verify the connected account in the current run.
- Report only the plan label, relevant balance, and reset time when available. Do not report account email or authorization details.
- Compare the live balance with the user-configured reserve. Stop new paid creation when the reserve, quota, or authentication gate fails.
- Existing persisted jobs may still be polled and downloaded when doing so does not create another charge.

## New identity, look, or voice

Produce the smallest useful preview first. Require human approval of appearance, lip sync, voice, pronunciation, framing, and disclosure before the full render. Approval of a static look alone does not approve a full paid video.

## Idempotent provider sequence

1. Build the exact provider input and calculate its hash.
2. Check the local ledger for an existing asset ID or video ID with that input hash.
3. Upload the approved audio once.
4. Persist the returned asset ID immediately; do not log upload URLs or headers.
5. Create the video only when no video ID exists for the same job and approved input.
6. Persist the video ID before the first poll.
7. Poll that exact ID until a terminal provider state.
8. Download to a temporary local file without printing its temporary URL.
9. Fully decode the file and atomically move it into the job directory.
10. Record measured duration and the terminal provider status.

If the connector lacks a required capability, stop and explain the missing capability. Do not switch to an API-key billing route, public hosting, data URL, or another provider without explicit user direction.

## Full-master hybrid pattern

One efficient workflow creates a single full-length presenter master locked to the approved narration. Local finishing keeps the presenter full-screen near the opening and ending, and crops the same master into a circular or otherwise bounded overlay during semantic middle visuals. This avoids multiple provider jobs and keeps identity motion consistent.

Engine, aspect ratio, resolution, and request fields must come from the live connector and the approved configuration. Do not send unsupported optional fields merely because another engine accepts them.

## Current official reference

Consult the current [HeyGen avatar-video documentation](https://docs.heygen.com/docs/create-videos-with-avatars-archived) when provider behavior matters. Treat pricing, plan entitlements, credit conversion, and connector schemas as live information.
