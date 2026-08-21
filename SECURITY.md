# Security and privacy

## Never commit

- API keys, OAuth tokens, cookies, authorization headers, or account emails
- Presigned upload URLs or temporary provider download URLs
- Voice, avatar, asset, or video IDs from a private account
- Provider ledgers, run databases, manifests containing private IDs, or account balances
- Private voices, face images, source recordings, generated masters, or customer material
- Absolute home-directory paths or local keychain details

Use environment variables, an OS credential store, or an OAuth-capable connector. Keep example configuration values synthetic.

## Before publishing a change

Run the Skill validator, unit tests, and a repository-wide secret scan. Inspect every staged path explicitly. Do not use broad staging commands that can pull in media or run state from a parent workspace.

## Reporting a vulnerability

Open a private GitHub security advisory after publication. Do not include working credentials, private media, or temporary URLs in a public issue.
