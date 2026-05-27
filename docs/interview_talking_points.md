# Interview Talking Points

## Project Pitch

I built a public-data review intelligence project for Apple Books to show how I approach consumer product analytics: collect messy user feedback, structure it into measurable signals, combine classical data science with modern AI retrieval workflows, and translate findings into product recommendations.

## Why This Project

- It connects directly to my Apple Books domain experience without using confidential Apple data.
- It demonstrates product sense, NLP, modeling, retrieval, evaluation, and executive communication.
- It shows how to turn ambiguous user text into a prioritized product roadmap hypothesis.

## Main Finding

The strongest product-friction theme was library reliability: iCloud sync, local-file persistence, EPUB/PDF handling, highlights, bookmarks, and annotation trust.

The core interpretation is that some users treat Apple Books as an archive of personally meaningful books, PDFs, notes, and reading history. When sync or file handling feels unpredictable, the issue becomes a trust failure rather than a small UX complaint.

## Methods To Highlight

- Collected 500 App Store reviews and 1,215 Reddit posts from public endpoints.
- Built a source-aware cleaning pipeline to keep App Store reviews and Reddit discussions analytically distinct.
- Used EDA and phrase mining to identify early hypotheses.
- Trained a TF-IDF logistic regression model to predict 1-star or 2-star reviews.
- Added embeddings and hybrid retrieval to move beyond keyword-only topic modeling.
- Used source-balanced RAG retrieval so product insights cite both direct App Store reviews and broader Reddit context.
- Added evaluation checks for JSON schema validity, citation grounding, and minimum evidence coverage.

## Model Result

The low-rating classifier reached ROC AUC 0.874 and F1 0.755. I would position this as an interpretable analysis tool, not a production classifier.

## How I Handled Bias

Public reviews are biased toward users who choose to post. Reddit data is also noisy and mixes product feedback, troubleshooting, promotion, and general discussion.

I addressed this by:

- keeping source labels throughout the pipeline,
- reporting App Store reviews and Reddit posts separately,
- using source-balanced retrieval,
- treating findings as hypotheses,
- explicitly recommending internal validation before product action.

## What I Would Validate Internally

- Whether library reliability themes correlate with retention, reading frequency, support contact rate, or app uninstall behavior.
- Whether issues cluster by app version, device type, storefront, acquisition channel, or content format.
- Whether sync issues show up in failed downloads, retry behavior, reading-position continuity, annotation usage, or PDF/EPUB import behavior.
- Whether audiobook issues are playback problems, purchase problems, title availability problems, or discovery problems.

## Why Both Classical DS And Modern AI

The classical approach gives transparent baselines, metrics, and model interpretation. The modern AI layer adds semantic retrieval, evidence-grounded synthesis, and evaluation checks. Together they make the project stronger than either approach alone.

## Caveats To Say Clearly

- This is public-data analysis only.
- It does not use Apple confidential data, internal metrics, internal tooling, or unreleased product context.
- The LLM generation path is provider-ready, but the current committed run used an offline extractive fallback because no API key was configured.
- Product recommendations should be validated with internal behavioral data before launch.
