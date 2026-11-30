# Supplied evidence formats

StoreSift reviews information that you provide in the conversation or select for the task. The examples in `examples/` are fictional and are included to show the supported fields.

## Listing information

Listing examples use JSON objects. Supported fields include Google Play title, short description, full description, and release notes, plus Apple name, subtitle, keywords, promotional text, description, and release notes. Use `data/store-limits.json` for the bundled character limits. Missing fields or metrics are unknown; do not treat them as passing checks.

Character counts in proposed listing copy should use the platform's limit and be shown as `count / maximum`. The store console remains the final validator, and current requirements may differ from the bundled reference.

## Review evidence

The bundled review example is a Markdown table with `rating` and `body`; optional context includes app version and store. Review text is treated as user-provided material, and a supplied sample may not represent all users. Keep the original context when sharing review excerpts or exports for analysis.

## Performance evidence

Use the performance example to see sample date, visitor, conversion-rate, package, and country fields. Preserve the source, date range, locale, and any audience dimensions when discussing results. Do not treat provider-reported or supplied search positions as independently verified organic rankings.

This plugin provides guidance for reviewing supplied evidence. It does not run a local validator, connect to a store account, look up live app metadata, or save generated reports.
