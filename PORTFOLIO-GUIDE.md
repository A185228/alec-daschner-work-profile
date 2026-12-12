# Repository guide

This existing repository is consolidated around Alec P. Daschner's author identity.

- README.md: author identity and official reading links.
- CONTACT.md: author correspondence.
- CHANGELOG.md: dated maintenance decisions.
- Other retained Markdown paths: retirement notices for previous work-profile material.

## Maintenance rules

Use one focused branch and reviewed pull request per maintenance change. Record the confirmed defect, correction, checks and consequences. Keep originals recoverable in Git history.

Preserve separate English and Afrikaans author URLs. Do not add public sites, promotional pages, invented testimonials, unverified prices or tracking.

This repository has not been established as source for either live app. Do not upload the shared local workspace, manuscripts, private records, database exports or credentials. Do not add automatic deployment here.

Live apps retain their existing release gates. Jeanette Basson's authorship remains separate from Alec's technical preservation work.

## Public reader link maintenance

The public-reader-links workflow checks the two language homepages, four current product pages and four matching free PDF samples. Its only link-check input is .github/public-reader-links.txt. It makes HTTPS HEAD requests, accepts only 200, does not follow redirects, and uses one request at a time with a one-second host interval. It does not crawl remote documents or check checkout, order, API, complete-book or audio-asset routes.

The local Python guard runs before the Lychee action. It requires exactly ten unique approved URLs, with no query, user information or fragment, and checks the README's complete set of author-shop URLs against that allowlist. Adding an author-shop URL to README requires a focused human review of the guard and manifest; it does not silently expand network targets. The separate Jeanette Basson link in README is preserved and is outside this check.

Runs can be started manually. Pull requests and pushes to main trigger a run when README or one of the checker, guard or manifest paths changes. The weekly schedule is Monday at 05:17 UTC (07:17 SAST); GitHub may delay scheduled runs. The job runs only for a public repository on ubuntu-24.04 and has a five-minute limit.

GitHub can disable scheduled workflows in public repositories after 60 days without repository activity. During the weekly review, check the latest run and re-enable the workflow through GitHub's normal UI if needed; do not add automatic keepalive commits. See [GitHub's workflow enable/disable guidance](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/disable-and-enable-workflows).

The workflow grants only contents: read, disables persisted checkout credentials and supplies an empty token to Lychee. It uses no cache, artifact upload, issue/comment creation or deployment step. Results appear in the job summary, with the temporary Markdown report written under runner.temp. A failed link needs review; this check is not evidence of paid delivery, book contents, sales, availability over time or successful publication.

**First real workflow run: PASSED on 12 December 2026.** [Run 48959690300](https://github.com/A185228/alec-daschner-work-profile/actions/runs/48959690300), on reviewed PR head 64409581f4730403d43de66fc03b087bf7486973, reported 10 total / 10 successful, with zero timeouts, redirects, exclusions, unknown results or errors. Its guard and all job steps passed. This is point-in-time public link reachability; review the newest run for current status. This workflow does not resolve issue #2 or recover the live shop's source.

Actions are pinned to reviewed commits: checkout v6 (d23441a48e516b6c34aea4fa41551a30e30af803) and lychee-action v2.9.0 (e7477775783ea5526144ba13e8db5eec57747ce8), with CLI version v0.24.2. The pinned Lychee action downloads that version's CLI binary without digest verification. Version and action pins are not verification of the downloaded binary's bytes. The public-repository restriction, read-only permissions, empty Lychee token and absent secrets reduce exposure but do not eliminate dependency risk. See the [pinned action implementation](https://github.com/lycheeverse/lychee-action/blob/e7477775783ea5526144ba13e8db5eec57747ce8/action.yml).

Review changes to the approved URLs, guard, workflow or pins together. Keep this as documentation maintenance; existing live-site release gates remain separate.
