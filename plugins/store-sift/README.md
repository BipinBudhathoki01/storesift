# StoreSift ASO

An independent Claude plugin for reviewing Google Play and Apple App Store listings. It combines local character-budget checks with workflows for reviews, keywords, Android vitals, competitors, policy evidence, experiments, localization, and reports. It does not publish listings or guarantee rankings.

Independent project by Bipin Budhathoki; not affiliated with or endorsed by Anthropic, Google, or Apple.

Skills load in Claude chat, Cowork, and Claude Code. Specialist agents work in Cowork and Claude Code; chat uses sequential checklists. No account or MCP connector is required.

## Try these prompts

- Audit `examples/listing.json` and report listing limits, keyword issues, and evidence gaps.
- Review `examples/reviews.csv`, summarize themes, and draft replies without inventing causes.
- Run a local-only audit of `examples/listing.json`; do not browse or call store APIs.

## Data and network use

The plugin has no telemetry, backend, or background requests. Local Python helpers run only when requested. Optional Apple lookups send the supplied app ID or search terms and storefront to Apple's public iTunes API at `itunes.apple.com`. The directory bundle does not include the separate credentialed Google Play vitals CLI. Claude may process prompts, files, and fetched pages through the model provider configured in the user's Claude account. See [privacy details](PRIVACY.md).

In Claude Code, install from the repository marketplace with `/plugin install store-sift --marketplace BipinBudhathoki01/storesift`. For support, use the [project issue tracker](https://github.com/BipinBudhathoki01/storesift/issues). The repository's [full toolkit guide](https://github.com/BipinBudhathoki01/storesift/blob/main/README.md) covers the separate CLI and Codex pack.
