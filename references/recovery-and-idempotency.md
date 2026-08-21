# Recovery and idempotency

Use this reference when a run is interrupted, provider polling times out, a local gate fails, or job and manifest state disagree.

## Provider ledger

Keep an append-only event record for every provider-bound job:

- local job ID and workflow version
- approved input hash
- approval reference and timestamp
- asset ID and persisted timestamp
- video ID and persisted timestamp
- provider state observations
- local temporary and final master state
- measured duration and terminal status

Do not store credentials or temporary URLs.

## Recovery decision table

| Observed state | Safe next action |
|---|---|
| No asset ID, paid gate open | Upload once |
| Asset ID exists, no video ID | Reuse the asset; create once if still authorized |
| Video ID exists, non-terminal | Poll the same ID |
| Video ID completed, no local master | Download the same ID |
| Local master exists, decode not proven | Full-decode and land atomically |
| Paid master valid, local finishing failed | Resume local finishing only |
| One local narration segment fails ASR before provider creation | Repair that segment and rerun free gates |
| Manifest duration is zero but final media and job state are valid | Repair metadata from the final snapshot and add a regression test |
| Authentication, balance, or capability unavailable | Stop new paid creation; preserve state |

## Batch invariants

- Use one writer or a run lock for shared state.
- Do not parallelize database writers merely to reduce latency.
- A partial batch keeps its cursors unchanged unless the project explicitly defines independent per-job commits.
- Do not pad silence, bypass ASR, weaken visual gates, or duplicate a provider job to satisfy a daily count.
- Historical jobs retain their workflow version and provider route.

## Reporting a blocked run

State the exact job, last confirmed state, persisted IDs, failed gate, safe recovery action, and whether another paid action would be required. Do not describe a partial run as complete.
