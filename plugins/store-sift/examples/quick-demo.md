# Fictional listing review example

All names and listing text in this example are fictional. The over-limit example is intentionally incorrect; it demonstrates the kind of issue a reviewer should flag, not a claim about a real app.

## Example prompt

“Review `listing-before.json` against the bundled platform limits. Identify any over-limit field and repeated Apple keywords. Show the exact count and maximum for each affected field. Do not invent rankings or traffic.”

## Expected observations

- The sample Play title is 49 / 30 characters, so it exceeds the supplied title limit.
- The sample Apple keywords repeat `focus`, and repeat words already present in the app name or subtitle.
- These are metadata observations only; they do not measure ranking, traffic, store approval, or conversion.

## Follow-up prompt

“Compare `listing.json` with `listing-before.json`. Explain which metadata issues the supplied corrected example addresses, and list any evidence still needed before publishing.”

The marketplace bundle gives instruction-based reviews. For deterministic local linting and generated reports, use the separate StoreSift command-line tools in the repository; this plugin does not execute them.
