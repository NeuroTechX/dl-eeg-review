# Instructions for AI agents working in this repository

This repository is an evidence table about deep learning for EEG. Humans review everything you
propose. Follow these rules.

## Reading

- Start with `README.md` and `STATUS.md`. The data are the Phase 2 (evidence-gathering) state of a finished review; the published review is the more checked state.
- `data/tables/*.csv` are derived. `data/evidence/cluster_NN.json` is the source of truth.
  Regenerate tables with `python3 scripts/build_tables.py`; never edit them by hand.
- A finding has: `claim`, `claim_source_sentence` (verbatim), `effect_size`,
  `effect_size_source_sentence` (verbatim), `n`, `study_system`, `evidence`,
  `replication_status`, `replication_evidence_dois`, `doi`, `title`, `authors`, `year`,
  `venue`, `text_access` (`fulltext` or `abstract_only`). Other keys vary by cluster.
- Paper-level coding uses seven dimensions from Roy et al. (2019): `application_domain`,
  `data_and_preprocessing`, `input_representation`, `architecture`, `training_procedure`,
  `evaluation_and_baselines`, `reproducibility`; plus `split_protocol`, `evaluation_protocol`,
  `code_public`, `weights_public`, `licence`.

## Proposing changes

- Never write a DOI, title, author, number or quotation from memory. Retrieve it, and record
  where from.
- Every claim needs a verbatim sentence from the source that supports it. If you cannot
  retrieve the text, say so and do not add the finding.
- Do not add abstracts or full texts to the repository.
- Put new or corrected findings in `contributions/` as described in `CONTRIBUTING.md`. Do not
  edit `data/evidence/` directly.
- Record the tool, model and date you ran with. Say what you could not verify.
- For any foundation-model or pretraining claim, record whether the paper reports a
  random-initialisation control, whether subjects are disjoint between train and test, the split
  protocol, and whether code, weights and a licence are released.
