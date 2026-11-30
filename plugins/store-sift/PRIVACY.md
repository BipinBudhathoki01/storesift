# Privacy

Last updated: 2026-11-30

StoreSift ASO is an open-source, instruction-only Claude plugin. It contains human-readable Markdown guidance, reference data, and images; it has no executable scripts, telemetry, hosted backend, connectors, or automatic background requests. It does not publish store listings, post review replies, or change app-store accounts.

Claude may process prompts and files supplied by users, including review exports that could contain personal information, through the model provider configured in the user's Claude account. The plugin does not control that provider's retention. The plugin does not keep a separate database, log, or generated file.

The plugin itself makes no requests to Apple, Google, or other external services. Separate StoreSift command-line tools in the full repository can perform optional Apple public lookups or authenticated Google Play vitals requests; those tools are not included in this directory bundle and have separate setup and data-handling behavior.

This instruction-only plugin cannot browse or verify live store guidance. Use the bundled dated references or provide current source material for review. User-selected files remain under the user's storage and retention settings.

Applicable third-party policies: [Anthropic Privacy Policy](https://www.anthropic.com/legal/privacy) and [Apple Customer Privacy Policy](https://www.apple.com/legal/privacy/).

This developer productivity toolkit is not designed for people under 18. Report privacy questions through the [project issue tracker](https://github.com/BipinBudhathoki01/storesift/issues).
