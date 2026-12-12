# Change record

## 12 December 2026 — Payfast purchase invitation

**Change scope:** Author-profile purchase wording. Publication and automated link-check evidence belong in the associated maintenance pull request.

**Reason and change:** Make the existing reader invitation clearer: opening samples are free; complete PDF ebooks, audiobooks and matching bundles are available to buy through the official bookshop with payment through Payfast. Clarify that Amazon handles purchases and delivery of its linked editions separately.

**Evidence and checks:** The live English homepage was checked on 12 December 2026 for the Payfast route and the separate Amazon purchase and delivery wording. Local comparison confirms every README URL is unchanged, including the ten approved author-shop URLs. The AI narration disclosure and earlier-edition note are preserved. The existing public-reader-link guard, manifest and workflow are unchanged; their next run must be checked separately.

**Consequences:** Documentation only. No prices, security guarantees, checkout changes or site deployment are introduced. Live-shop source and successful paid-delivery checks remain separate; issue #2 stays open.

## 12 December 2026 — public reader link check (verified)

**Status: VERIFIED IN GITHUB ACTIONS.** The first live [run 48959690300](https://github.com/A185228/alec-daschner-work-profile/actions/runs/48959690300) passed on 12 December 2026 at reviewed PR head 64409581f4730403d43de66fc03b087bf7486973.

**Confirmed gap:** This documentation repository had no automated check of its official current reader links.

**Change:** Add a fixed manifest of ten existing README URLs: two language homepages, four current product pages and four matching free PDF samples. Add a small local guard and a pinned Lychee workflow for manual runs, relevant pull requests/main pushes and Monday 07:17 SAST checks. README and its public author copy are unchanged.

**Checks:** Local YAML, exact URL count/allowlist, URL components, README agreement, pinned actions, fixed HEAD-only arguments, read-only permissions and public-repository condition passed. Independent review found no must-fix issue; remote content matched the reviewed five-file candidate and README stayed unchanged. The first real run reported 10 total / 10 successful, with zero timeouts, redirects, exclusions, unknown results or errors. All job steps passed.

**Consequences:** Results will appear in the job summary. There is no site build or deployment, remote document crawl, paid-file check, account action, issue/comment creation, cache or artifact upload. Issue #2 remains open. The complete live-shop source and successful paid delivery remain outside this workflow.

**Dependency limit:** The pinned action downloads CLI v0.24.2 without digest verification. Public-only execution, read-only permissions, empty Lychee token and no secrets limit exposure; they are not a security guarantee. Maintenance details are in PORTFOLIO-GUIDE.md.

## 12 December 2026 — About description correction (completed)

**Status: COMPLETED.** The reviewed About description was saved through GitHub's repository metadata UI and independently verified against the public repository metadata on 12 December 2026.

**Confirmed defect:** The previous About description presented complete books as free:

> Alec P. Daschner — author records and maintenance. Official books available for free personal reading in English and Afrikaans.

**Applied description (159 characters):**

> Alec Petrus Daschner — South African memoir author. Read free English and Afrikaans samples; buy complete PDF ebooks and audiobooks from the official bookshop.

**Homepage:** https://alec-p-daschner.pages.dev — unchanged.

**Checks:** Read back the public repository description and confirmed it exactly matches the reviewed wording; verified the homepage and README are unchanged. Compared the wording with the README's author identity, English and Afrikaans samples, and complete PDF ebook and audiobook offerings. Reviewed all 14 current Markdown paths; no active claim that complete books are free remained in reader-facing copy. Followed PORTFOLIO-GUIDE.md and preserved the existing change record.

**Consequences:** The public About description now distinguishes free samples from complete editions available to buy and directs readers to the official bookshop. This change updates repository metadata and its maintenance record; README, the homepage and existing English/Afrikaans links remain unchanged.

## 11 October 2026 — author-only consolidation candidate

Owner instruction: author only.

Replaced service offers, prices, availability promises, portfolio claims and expansion plans with author information or retirement notices. Kept all 14 existing Markdown paths. Point readers to the official English and Afrikaans author website; credit Jeanette Basson's separate authorship.

Original baseline: 1c6d553aadca2ac8f3797f0e104702f56038379b. Original content remains in Git history and a local recovery bundle.

Previous professional-service plans are retired. Original change records remain in Git history.

This documentation-only repository has no application build or configured CI workflow. Validation evidence belongs in the pull request. Publication, indexing, legal compliance and accessibility conformance require separate evidence.
