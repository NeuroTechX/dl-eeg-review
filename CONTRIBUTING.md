# Contributing

The 2019 project accepted corrections, requests and new paper reviews from anyone. This one does
too, by hand or with an AI tool.

## Ways to help

1. **Check a finding.** Open the paper, find the quoted sentence, and confirm it supports the
   claim. Open an issue with the cluster and `finding_index` if it does not.
2. **Correct an entry.** Open an issue or a pull request that adds a file under
   `contributions/`.
3. **Request a paper.** Open an issue with the DOI (or arXiv id) and one line on why it belongs.
4. **Review a paper.** Add a file under `contributions/` in the format below.
5. **Approve your own paper's summary.** Authors are especially welcome to confirm or fix how
   their work is described.
6. **Run another tool over a sample.** Extract the same papers with a different agent or model
   and send the result; disagreements are what we want to see.

## Format

One JSON file per paper, `contributions/<doi-with-slashes-as-underscores>.json`:

```json
{
  "doi": "10.xxxx/xxxxx",
  "action": "add | correct | dispute",
  "cluster": "cluster_05",
  "finding_index": null,
  "findings": [
    {
      "claim": "One sentence, in your words.",
      "claim_source_sentence": "The exact sentence from the paper.",
      "effect_size": "e.g. +4.2 points balanced accuracy over baseline X",
      "effect_size_source_sentence": "The exact sentence or table row.",
      "n": 109,
      "study_system": "dataset(s), task, model"
    }
  ],
  "paper": {
    "split_protocol": "within-subject | pooled | cross-subject | mixed | unclear",
    "evaluation_protocol": "MOABB | Open EEG Bench | author-defined ...",
    "code_public": true,
    "weights_public": false,
    "licence": "MIT | none stated | ..."
  },
  "provenance": {
    "text_retrieved_from": "URL",
    "retrieved_utc": "2026-12-01T00:00:00Z",
    "tool": "name and version, or 'manual'",
    "model": "model id, or null",
    "checked_by": "GitHub handle of the human who read it"
  }
}
```

## Rules

- DOIs and quotations must be retrieved, not recalled.
- A human name goes in `checked_by`. Unchecked machine output is welcome but will be labelled
  as such.
- No abstracts, full texts or paywalled material.
