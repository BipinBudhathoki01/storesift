# Privacy

Last updated: 2026-11-30

StoreSift ASO is an open-source Claude plugin. It has no telemetry, hosted backend, account system, or automatic background requests. It does not publish store listings, post review replies, or change app-store accounts.

Claude may process prompts and files supplied by users, including review exports that could contain personal information, through the model provider configured in the user's Claude account. The plugin does not control that provider's retention. Local validation, reports, review summaries, and CSV analysis run on the user's machine. Local outputs are created only when requested; the plugin has no separate database or log.

When a user requests a live Apple lookup or competitor search, the helper sends the supplied app ID or search term and storefront to Apple's public iTunes Search/Lookup API at `itunes.apple.com`. It returns public listing metadata to the local process. The directory bundle does not include the separate authenticated Google Play vitals CLI.

When a user-directed workflow checks current store guidance, Claude may use the web tools available in that runtime. Requests and fetched content are handled by the configured host service. The plugin does not retain inputs or outputs after a local helper exits.

Applicable third-party policies: [Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy) and [Apple Customer Privacy Policy](https://www.apple.com/legal/privacy/).

This developer productivity toolkit is not designed for people under 18. Report privacy questions through the [project issue tracker](https://github.com/BipinBudhathoki01/storesift/issues).
