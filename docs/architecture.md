# Architecture
The CLI loads JSON fixtures. FAQ generation maps fields to answers with evidence keys. Translation QA compares source facts with candidate text. Search excludes the query and other cities, calculates pair features, then ranks candidates. Evaluation consumes the ranking and separate relevance judgments.

## Decisions
- Generate FAQs from fields that exist. Missing and explicitly false are different.
- Keep selection independent of labels. A candidate filter sets an upper bound on recall.
- Treat the hotel being viewed as a query. This is substitute recommendation, not duplicate detection.
- Use pure Python first so every score can be traced. For scale, benchmark a vector index against exhaustive retrieval before adopting it.

## Debugging
Run each CLI command separately. Inspect raw inputs, candidate IDs, component scores and labels in that order. A missing candidate cannot be fixed by changing ranking weights.
