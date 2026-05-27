# Apple Books Review Intelligence: Executive Summary

## Objective

Analyze public Apple Books App Store reviews and Reddit discussions to identify user pain points, sentiment patterns, and product opportunities.

## Data

- App Store reviews: 500
- Reddit posts: 1,215
- Low-rating App Store review share: 36.0%
- App Store review date range: 2025-11-04 to 2026-05-26
- Reddit post date range: 2012-05-07 to 2026-05-27

## Key Signals

- Library reliability is the strongest product-friction theme: iCloud sync, local-file persistence, EPUB/PDF handling, highlights, bookmarks, and annotation trust.
- Source-balanced RAG retrieval for the sync/file-management question returned 25 records: 10 App Store reviews and 15 Reddit posts.
- Retrieved App Store evidence for the library-reliability theme had a median rating of 2.0.
- The low-rating classifier reached ROC AUC 0.874 and F1 0.755.
- Terms associated with low-rating reviews included `icloud`, `download`, `bookmark`, `highlight`, `tried`, `hard`, and `frustrating`.

## Recommended Action

Prioritize a library reliability workstream around sync status, local-file persistence, PDF/EPUB handling, annotation export/backup, and clearer recovery paths.

## Validation Plan

Validate the public-review hypothesis with internal behavioral data:

- sync failure and retry rates,
- failed or repeated downloads,
- reading-position continuity,
- annotation and highlight persistence,
- PDF/EPUB import and export behavior,
- support contact rate for library, iCloud, and missing-content issues,
- low-rating review share for sync/file-management themes.

## Caveats

- Public reviews are not representative of all users.
- App Store ratings mix app UX, book content, account, region, device, and support issues.
- Reddit posts are discussion data, not structured product reviews.
- Recommendations should be validated with internal behavioral metrics before product launch.
- This project uses public data only and does not include Apple confidential information.
