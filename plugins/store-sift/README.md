# StoreSift ASO

An independent, instruction-only Claude plugin for reviewing supplied Google Play and Apple App Store listing evidence. It guides metadata, reviews, keywords, Android vitals, competitors, policy, experiments, localization, and reporting workflows. It does not publish listings or guarantee rankings.

Independent project by Bipin Budhathoki; not affiliated with or endorsed by Anthropic, Google, or Apple.

Skills load in Claude chat, Cowork, and Claude Code. Specialist agents provide focused Markdown checklists. The bundle contains no executable scripts, account connection, MCP connector, or direct network calls.

## Try these prompts

- Audit `examples/listing.json` and report listing limits, keyword issues, and evidence gaps.
- Review `examples/reviews.csv`, summarize themes, and draft replies without inventing causes.
- Run a local-only audit of `examples/listing.json`; do not browse or call store APIs.

## Data and network use

The plugin has no telemetry, backend, executable helper, or background request. It reviews only material the user supplies and bundled reference files. It cannot fetch Apple metadata, call Google APIs, or access store accounts. Claude may process prompts and supplied files through the model provider configured in the user's Claude account. For deterministic local linting or live metadata lookups, use the separate command-line tools documented in the [full StoreSift repository](https://github.com/BipinBudhathoki01/storesift); those tools are outside this plugin. See [privacy details](PRIVACY.md).

In Claude Code, install from the repository marketplace with `/plugin install store-sift --marketplace BipinBudhathoki01/storesift`. For support, use the [project issue tracker](https://github.com/BipinBudhathoki01/storesift/issues). The repository's [full toolkit guide](https://github.com/BipinBudhathoki01/storesift/blob/main/README.md) covers the separate CLI and Codex pack.
