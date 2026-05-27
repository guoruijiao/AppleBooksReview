# Project Scope

## Positioning

This is a data science portfolio project about product review intelligence for Apple Books using public review data.

The project should communicate:

- Product sense: ability to turn ambiguous review text into product questions.
- Analytics: segmentation, metric design, trend analysis, and prioritization.
- NLP: text cleaning, sentiment, topics, clustering, and model interpretation.
- Business communication: clear recommendations tied to evidence.

## Primary Audiences

- Data science hiring managers.
- Product analytics teams.
- Consumer product and marketplace teams.
- Recommender systems or content discovery teams.

## Core Questions

1. What themes dominate positive and negative Apple Books reviews?
2. Which themes are most associated with low ratings?
3. Are pain points concentrated in certain genres, time periods, or review segments?
4. Can review text predict rating risk?
5. What product or content-discovery actions would likely improve user experience?

## Suggested Metrics

- Review volume by period.
- Average rating and rating distribution.
- Negative review share.
- Topic prevalence.
- Topic sentiment gap.
- Low-rating lift by topic.
- Review length and specificity.
- Predicted low-rating probability.

## Recommended Modeling Path

Start simple, then add sophistication only when it improves the case study.

1. Baseline: TF-IDF + logistic regression for low-rating prediction.
2. Interpretability: top positive and negative terms, SHAP or coefficient review.
3. Topics: BERTopic, NMF, or clustering over embeddings.
4. Summarization: compact summaries for top product pain points.

## Caveats To State Clearly

- Public reviews are not representative of all users.
- Ratings reflect both book content and platform experience.
- Scraped data may have collection bias.
- Text models can overfit repeated phrases or author/title-specific language.
- Any recommendation should be validated with internal behavioral data before launch.

