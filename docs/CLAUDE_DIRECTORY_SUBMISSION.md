# StoreSift plugin directory submission notes

The plugin folder is `plugins/store-sift`, which contains `.claude-plugin/plugin.json`. It packages Claude skills, specialist agent checklists, reference data, examples, and images as a text-first instruction bundle. It contains no executable scripts or direct network connections. The separate command-line tools remain outside the directory bundle. The developer portal must run its own validation and security scan before submission and publication.

## Submit through the developer portal

1. Push the reviewed StoreSift commit to `BipinBudhathoki01/storesift`. The default branch is recommended; if you use a different branch, push it first and enter its exact name in the portal. The repository may stay private for validation and review, but must be public before publication.
2. From the repository root, run `python scripts/package_claude_plugin.py`, then `claude plugin validate ./plugins/store-sift`. Fix local errors before continuing.
3. Sign in to [claude.ai/directory/manage](https://claude.ai/directory/manage) with the Claude organization and GitHub account that can push to the repository. Select **Submit new** and choose **Plugin bundle**.
4. On **Source**, enter `BipinBudhathoki01/storesift`, set **Plugin path** to `plugins/store-sift`, and specify the pushed branch if it is not the repository's default branch.
5. Select **Validate**. Fix every finding marked **Blocks**, push fixes to the tracked branch, and validate again. The portal checks more than the local CLI, and each result applies only to the commit it scanned.
6. Review the listing details populated from `plugin.json` and this README. Confirm the product name `StoreSift ASO` and permanent plugin ID `store-sift`; the directory checks for name conflicts, but only its portal can confirm availability.
7. Answer the portal's four data-handling questions from the actual release behavior described below. Verify the contact email and personally select every required compliance acknowledgement.
8. Review the submission, choose **GitHub push webhook** or **Scheduled check only** for updates, then select **Submit for review**. The portal runs its post-submission security scan. A passing version still needs to be published from the portal; it is not live when merely submitted.

This plugin has no user account, hosted backend, or remote connector, so there is no test account to issue. Anthropic can use the fictional files in `plugins/store-sift/examples/` to try the core workflows. The plugin README includes three prompt examples.

The plugin's square PNG icon is already declared in `plugin.json`. For the GitHub repository preview, upload `assets/social-preview.png` in the repository's **Settings → General → Social preview** section.

## Data-handling answers to review

Use the portal's current wording and answer for the actual release:

- **Personal data:** The plugin has no user database, but users can provide review exports or other files containing personal information. Disclose that the configured Claude provider may process those inputs. The plugin itself does not retain them.
- **Other services:** The directory bundle has no connector and makes no direct requests to external services. Claude processes prompts and supplied files through the model provider configured in the user's Claude account. Separate command-line tools in the full repository have different, documented network behavior and are not part of this submission.
- **Retention:** The plugin does not retain inputs, credentials, or API results. Local outputs are created only where the user directs. Third-party retention is governed by those services' policies and the user's Claude plan or organization settings.
- **Under 18:** This is a developer productivity tool and is not designed for people under 18.

The submission contact must verify these answers and complete the directory's terms, policy, and compliance acknowledgements. The terms include legal promises about software rights, compliance, privacy disclosures, and indemnity. If the submitter is under 18, have a parent/guardian and the repository owner or authorized adult review and handle those commitments. Do not imply that local preparation is an Anthropic approval or a completed submission.

Before submitting, review the current [plugin submission guide](https://claude.com/docs/plugins/submit), [pre-submission checklist](https://claude.com/docs/plugins/pre-submission-checklist), [Software Directory Policy](https://support.claude.com/en/articles/13145358-anthropic-software-directory-policy), and [Software Directory Terms](https://support.claude.com/en/articles/13145338-anthropic-software-directory-terms). The account submitting must have authority to agree to these terms. Local preparation is not approval or a completed submission.
