# Full toolkit privacy overview

Last updated: 2026-11-30

This notice describes the full StoreSift repository. The Claude directory bundle is under [`plugins/store-sift`](../plugins/store-sift/README.md) and has its own [plugin privacy notice](../plugins/store-sift/PRIVACY.md). The repository has no telemetry or hosted backend. It does not publish store listings, post review replies, or change app-store accounts.

## Data processed

- Claude may process prompts, files, review text, and fetched pages through the model provider configured in the user's Claude account. Review exports can contain personal information. Anthropic's and the user's organization's data terms govern that model processing; the plugin does not control provider retention.
- Local helpers read files and arguments supplied by the user, then print results or write an output file only when the user asks for one. The plugin does not keep a separate database or log.
- When the user requests an Apple lookup or competitor search, the helper sends the supplied Apple app ID or search term and storefront to Apple's public iTunes Search/Lookup API at `itunes.apple.com`. It returns public listing metadata to the local process.
- When the user requests Google Play Android vitals, `scripts/play_vitals.py` uses Google Application Default Credentials configured on the user's machine. It sends an OAuth access token, app package name, and date range to Google's Play Developer Reporting API at `playdeveloperreporting.googleapis.com`. Credential refresh contacts the token endpoint named by the Google credential configuration; standard Google credentials commonly use `oauth2.googleapis.com`, while some external-account credentials use `sts.googleapis.com`. The helper does not save the credential or API response.
- When a user-directed workflow checks current store guidance, Claude may use the web tools available in that runtime. Those requests and fetched content are handled by the configured host service.

No external request is made by the local lint, report, review-summary, listing-diff, or CSV-analysis helpers. The public Apple and authenticated Google lookups are optional and user-directed. There are no unsolicited background requests.

## Retention and audience

The plugin does not retain input or output after a helper exits. Files the user chooses to create remain under the user's own storage and retention settings. The applicable third-party policies are [Anthropic's Privacy Policy](https://www.anthropic.com/legal/privacy), [Google's Privacy Policy](https://policies.google.com/privacy), and [Apple's Customer Privacy Policy](https://www.apple.com/legal/privacy/).

This developer productivity toolkit is not designed for people under 18.

## Contact

Report privacy questions through the [project issue tracker](https://github.com/BipinBudhathoki01/storesift/issues).
