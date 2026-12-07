# Status of this snapshot

Snapshot refreshed 2026-12-06 from a Claude Science run that started 2026-11-27 UTC and finished
2026-12-06 (pipeline version 30). The run is complete: all 21 phases ran.

## Where the finished review is

The review itself — text, 38 figures, the curated per-section evidence and the full pipeline
record — is published separately:

- Site: https://neurotechx.github.io/ComputationalReviewDLEEG/
- Repository: https://github.com/NeuroTechX/ComputationalReviewDLEEG

## What this repository holds

This repository holds the **evidence-gathering stage (Phase 2)** of that run, as flat tables and
per-cluster JSON, so that it can be reused without the review pipeline.

- 3,434 findings from 2,040 unique DOIs, in 11 clusters. 2,455 findings were extracted from full
  text and 979 from an abstract only.
- Phase 2 closed on the operator's recorded sign-off after four validation rounds, not on a clean
  validator pass.
- The numbers here differ from the published review, which went on to curate the evidence per
  section (3,296 findings), verify 4,555 citation triples and cite 1,785 works. Where the two
  disagree, the published review is the later and more checked state.
- `provenance/phase_ledger.json` is the run's final ledger, with every phase and its gate.
- The run was interrupted by host restarts and by usage limits, and resumed from saved state each
  time.

## Conditions of the run (from the run's own manifest)

- DBLP served a bot challenge on every request and was not searched. Its venues were covered
  through OpenAlex and Semantic Scholar venue filters.
- Semantic Scholar keyword search was mostly rate-limited; per-paper endpoints were used.
- No Elsevier or Springer API keys, so paywalled full text was not retrieved.
- The OpenAlex daily budget ran out during the last cluster's final rounds.
- The saturation rule ("under 2% new papers in the last 100") fired only for cluster 10. The
  other clusters stopped on the pipeline's round cap, so their searches are not shown to be
  complete.
- The anchor's forward citations were paged through in full (1,938 of 1,938). Second-round
  snowballing was capped at the 100 most-cited citers per seed in at least cluster 11.
- Cluster 03's early rounds used an over-inclusive "erp" pattern; its candidate counts are
  upper bounds.
- Two validation criteria were amended with the operator's approval, because the originals
  failed every arXiv / conference DOI and every PDF. See
  `provenance/gate_criterion_amendments.json`.

## Known open issues

These were recorded at Phase 2 and have not been re-checked against this refresh, except where
noted. Later phases of the run dealt with some of them in the review text.

- EEGDINO and EEGPT are absent: no retrievable text. Both are required coverage.
- Cluster 01: paper coding now covers all 312 reviewed papers (it covered 206 in the first
  snapshot); whether each has all seven data-item dimensions was not re-checked.
- Cluster 06, finding 97 states "12 of 14 seizures", a figure found in no retrieved text.
- Cluster 05, conflict 25 quotes a sentence that is not specific to the disputed claim.
- Cluster 02: the braindecode record lacks its code / weights fields.
- Replication status uses two vocabularies across clusters (`replication_unknown` /
  `single-study`, `replicated` / `independently_replicated`, `contested` / `disputed`).
  Harmonise before counting.
- Four papers carry an impossible publication year (2027 or 2030) from upstream metadata.
- Paper-level coding (`coded_papers.csv`) exists for clusters 05 and 08 only.

## What was removed for publication

- Retrieved full texts (about 1.2 GB of PDF, HTML, XML and extracted text).
- Abstracts, from both the evidence files and the OpenAlex citation corpora.
- E-mail addresses that appeared inside quoted sentences.
