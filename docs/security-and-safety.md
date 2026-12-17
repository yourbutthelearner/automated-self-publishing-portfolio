# Security and Safety

## Tool and dependency policy

- **Default deny.** No MCP server, skill file, plugin, package, extension, script, container, or dependency is trusted because it is popular or useful.
- **Narrow allowlist of high-trust vendors**, with provenance verified rather than assumed from a name.
- **Mandatory review for everything else**: provenance, hostile-instruction scan of any instruction file, malware indicators, dependency/network/filesystem review, sandbox-first testing, version pinning, and no blind install-script execution.
- **Explicit outcomes**: every reviewed tool ends in PASS / HOLD / REJECT.
- **Terms of service are a separate question.** A technical security pass does not settle legal or business questions about a third-party service, and a user's instruction to use a tool is never recorded as a legal acceptance.

## Browser research controls

- Least privilege: scoped to an explicit set of allowed origins
- Isolated, headless sessions with no persistent profile
- Transparent automation: **no CAPTCHA bypass and no anti-detection behavior**
- Human authorization is required before any change to this scope

## Secrets and separation

- Credentials, tokens, session data, and local runtime configuration are kept out of version control, including private repositories.
- Public/private separation is structural: this portfolio is a clean-room derivative with its own history, not a filtered copy of the private repository.

Operational configuration is intentionally not published.
