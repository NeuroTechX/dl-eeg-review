# dl-eeg-review

**Deep learning for EEG, 2019–2026: an open, machine-readable evidence base that continues the
Roy et al. (2019) systematic review.**

> **Status.** The review this evidence was gathered for is finished and published at
> https://neurotechx.github.io/ComputationalReviewDLEEG/. This repository holds the
> evidence-gathering stage as reusable tables; it is an earlier and less checked state than the
> published review. Read [STATUS.md](STATUS.md) before you rely on any number.

## What is in this repository

| Path | Contents |
|---|---|
| `data/tables/findings.csv` | 3,434 extracted findings from 2,040 papers. Each has the claim, the verbatim sentence it was taken from, the effect size, the study system and a replication status. |
| `data/tables/papers.csv` | One row per paper (DOI, year, venue, title, authors, which clusters cite it). |
| `data/tables/coded_papers.csv` | 461 papers coded on the seven Roy et al. dimensions, plus split protocol, evaluation protocol, and code / weights / licence release. |
| `data/tables/conflicts.csv` | 252 recorded disagreements between papers. |
| `data/tables/fulltext_manifest.csv` | Where each full text was retrieved from and when. The texts themselves are not redistributed. |
| `data/evidence/cluster_NN.json` | The full records behind the tables, one file per topic cluster (11 clusters). |
| `data/anchor/` | The citation neighbourhood of Roy et al. (2019): all 1,938 citing works in OpenAlex with a screening verdict, and the 256 works it cites. Abstracts removed. |
| `data/search/` | Search state and saturation logs per cluster: what was queried, where, and what came back. |
| `data/roy2019/` | The original 2019 data-items and reported-results tables (MIT, © hubertjb). |
| `provenance/` | The request that started the run, the pipeline version, the validation reports, and the two validation criteria that were amended and why. |
| `scripts/` | The export from a Claude Science store and the script that builds the CSV tables. |

The eleven clusters follow the review's table of contents: landscape since 2018; datasets,
benchmarks and evaluation protocol; input representations; supervised architectures;
self-supervised learning and foundation models; clinical applications; brain-computer
interfaces; cognitive and affective monitoring; transfer and generalisation; interpretability;
reproducibility and reporting.

## History

### The 2019 review

Yannick Roy, Hubert Banville, Isabela Albuquerque, Alexandre Gramfort, Tiago H. Falk and Jocelyn
Faubert published *Deep learning-based electroencephalography analysis: a systematic review* in
the Journal of Neural Engineering in 2019 (16(5):051001,
[doi:10.1088/1741-2552/ab260c](https://doi.org/10.1088/1741-2552/ab260c);
[arXiv:1901.05498](https://arxiv.org/abs/1901.05498)). It covered papers applying deep learning
to scalp EEG published between January 2010 and July 2018: 154 in the journal version, 156 in
the arXiv preprint.

For every paper the authors extracted the same set of *data items*: the data, the preprocessing,
the deep-learning design choices, the results, and the reproducibility of the experiments. Two
of its conclusions set the agenda this repository inherits. The median reported gain of deep
learning over traditional baselines was 5.4%, and most studies would be hard or impossible to
reproduce because data and code were unavailable. The paper closed with reporting
recommendations and a [checklist](https://github.com/hubertjb/dl-eeg-review).

### The community table and the DL-EEG portal

The review was built to be extended. The authors released the data-items table as a shared
spreadsheet and as CSV in [hubertjb/dl-eeg-review](https://github.com/hubertjb/dl-eeg-review),
and invited the community to keep it current. Readers could correct an existing entry, ask for a
paper to be added, or review a new paper themselves by filling in a template and sending it by
pull request, issue or e-mail. Authors were asked to approve the summary of their own paper. The
spreadsheet kept a "to be reviewed" list for volunteers to pick from.

The project's web address was `dl-eeg.com`. In 2019 it pointed to the GitHub repository, and
from at least 2021 to 2024 it served a web application titled "DL-EEG Portal"
([archived copy](https://web.archive.org/web/20210512051853/https://dl-eeg.com/)). **The domain
no longer belongs to the project** and now serves unrelated content, so do not follow old links
to it. The GitHub repository was last updated in February 2020.

> *Maintainers' note:* the portal's features are described here only from the repository and
> archived pages. The original authors should correct this section.

### Why it stopped, and why now

Manual crowdsourcing could not keep pace. OpenAlex lists 1,938 works citing the 2019 review, and
the field has since moved from task-specific CNNs to self-supervised EEG foundation models whose
claims are harder to check than the ones the 2019 checklist was written for. Reading and coding
that literature by hand, to a common schema, is no longer feasible for volunteers.

What has changed is that AI research agents can now do the retrieval and first-pass coding,
with humans reviewing the result. This repository is the attempt to restart the DL-EEG table on
that basis.

## How this version is produced

Three layers, each replaceable:

1. **The agent runtime.** The evidence here was gathered with
   Claude Science (Anthropic), which runs long multi-agent research
   sessions with sandboxed code and approval steps.
2. **The review pipeline.** Jerome Lecoq's
   [ComputationalReviewTemplate](https://github.com/AllenNeuralDynamics/ComputationalReviewTemplate)
   (Allen Institute for Neural Dynamics), version 30: 21 phases with separate writer, critic and
   validator agents. Its rules are what make the output checkable. DOIs may come only from
   database search, never from model memory. Every claim carries the verbatim sentence it was
   taken from. A separate validator re-fetches the source and checks that the sentence is there.
   Our configured copy is
   [NeuroTechX/ComputationalReviewDLEEG](https://github.com/NeuroTechX/ComputationalReviewDLEEG),
   where the written review will be published.
3. **The DL-EEG frame.** The request ([provenance/review_request.txt](provenance/review_request.txt))
   anchors the search on Roy et al. (2019), keeps its data-item dimensions as the comparison
   frame, and adds checks the 2019 checklist did not need. For each foundation-model claim: was a
   random-initialisation control reported, can subject identity explain the gain, does the split
   protocol match the numbers it is compared with, and are code, weights and a licence released?

The review is framed around open community infrastructure:
[MOABB](https://github.com/NeuroTechX/moabb),
[braindecode](https://github.com/braindecode/braindecode),
[Open EEG Bench](https://github.com/braindecode/OpenEEGBench), and the
[EEG/EMG Foundation Challenge 2026](https://github.com/neural-interfaces26/2026-competition).

## Using it with other tools

The data layer is plain CSV and JSON so that it does not depend on the tool that produced it.
The aim is for the same table to be extended and cross-checked with whichever research agents
people have access to, from Anthropic, OpenAI, Google (Gemini) and others, and by hand.

- **To read it:** open the CSV files, or point any assistant at this repository.
  [AGENTS.md](AGENTS.md) describes the schema and the rules in a form coding agents read
  automatically; `CLAUDE.md` and `GEMINI.md` point to it.
- **To check it:** pick findings, fetch the paper, and confirm that the quoted sentence exists
  and supports the claim. A second model disagreeing with the first is useful signal; report it.
- **To extend it:** see [CONTRIBUTING.md](CONTRIBUTING.md). A contribution is accepted on the
  same terms whatever produced it: a resolvable DOI, a verbatim source sentence, and a note of
  which tool and model were used and which human checked it.

So far only the Claude Science run exists. No OpenAI or Gemini run has been done; comparing
their output against this one on a shared sample of papers is the obvious next experiment.

## Limits you should know about

- Evidence gathering was still in validation (phase 2 of 21) when this snapshot was taken.
- 979 of the 3,434 findings rest on an abstract only.
- Only two clusters carry full paper-level coding so far; the schema differs between clusters.
- DBLP could not be searched, and Semantic Scholar keyword search was mostly rate-limited.
- Full texts behind Elsevier and Springer paywalls were not retrieved.
- Extraction was done by a language model. Treat every row as a lead to verify, not as a fact.

## Licence

Data and text: [CC BY 4.0](LICENSE). Scripts: [MIT](LICENSE-CODE).
`data/roy2019/` is MIT, © 2018 hubertjb. Citation metadata in `data/anchor/` comes from OpenAlex
(CC0). Source sentences are short quotations from the cited papers and remain their authors'.

## Citing

Cite the original review, and this repository by URL and commit until it has a DOI.

```
Roy Y, Banville H, Albuquerque I, Gramfort A, Falk TH, Faubert J. Deep learning-based
electroencephalography analysis: a systematic review. J Neural Eng. 2019;16(5):051001.
```
