#!/usr/bin/env python3
"""Flatten data/evidence/*.json into CSV tables anyone (or any tool) can read.

    python3 scripts/build_tables.py

Writes data/tables/findings.csv, papers.csv, coded_papers.csv, fulltext_manifest.csv, conflicts.csv.
"""
from __future__ import annotations

import csv
import glob
import json
from collections import defaultdict
from pathlib import Path

DIMS = ["application_domain", "data_and_preprocessing", "input_representation", "architecture",
        "training_procedure", "evaluation_and_baselines", "reproducibility"]
OUT = Path("data/tables")


def flat(v) -> str:
    if v is None:
        return ""
    if isinstance(v, (list, tuple)):
        return "; ".join(flat(x) for x in v)
    if isinstance(v, dict):
        return json.dumps(v, ensure_ascii=False, sort_keys=True)
    return " ".join(str(v).split())


def write(name: str, cols: list[str], rows: list[dict]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / name, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for r in rows:
            w.writerow({c: flat(r.get(c)) for c in cols})
    print(f"{name}: {len(rows)} rows")


def main() -> None:
    findings, coded, conflicts, fulltext = [], [], [], {}
    papers: dict[str, dict] = {}
    clusters = defaultdict(set)
    for f in sorted(glob.glob("data/evidence/cluster_*.json")):
        e = json.load(open(f, encoding="utf-8"))
        cid = e.get("cluster_id") or Path(f).stem
        for i, x in enumerate(e.get("findings", [])):
            doi = (x.get("doi") or "").strip().lower()
            findings.append({**x, "cluster": cid, "finding_index": i, "doi": doi,
                             "cluster_name": e.get("cluster_name")})
            clusters[doi].add(cid)
            p = papers.setdefault(doi, {"doi": doi, "n_findings": 0})
            p["n_findings"] += 1
            for k in ("title", "authors", "year", "venue"):
                p.setdefault(k, x.get(k))
            if x.get("text_access") == "fulltext":
                p["text_access"] = "fulltext"
            p.setdefault("text_access", x.get("text_access"))
            if x.get("fulltext_route") and doi not in fulltext:
                fulltext[doi] = {"doi": doi, **{k: x.get(k) for k in (
                    "fulltext_route", "fulltext_format", "fulltext_bytes", "body_text_chars",
                    "fulltext_retrieved_utc")}}
            if isinstance(x.get("anchor_dimensions"), dict):
                coded.append({"doi": doi, "cluster": cid, "coded_in": "finding",
                              **{d: x["anchor_dimensions"].get(d) for d in DIMS}})
        recs = e.get("paper_records") or {}
        for r in (recs.values() if isinstance(recs, dict) else recs):
            doi = (r.get("doi") or "").strip().lower()
            ad = r.get("anchor_dimensions") or {}
            coded.append({**r, "doi": doi, "cluster": cid, "coded_in": "paper_record",
                          **{d: ad.get(d) for d in DIMS}})
        for i, c in enumerate(e.get("conflicts") or []):
            if isinstance(c, dict):
                conflicts.append({"cluster": cid, "conflict_index": i, "record": c})
    for doi, p in papers.items():
        p["clusters"] = sorted(clusters[doi])
    write("findings.csv", ["cluster", "finding_index", "doi", "year", "venue", "title", "claim",
                           "claim_source_sentence", "effect_size", "effect_size_source_sentence", "n",
                           "study_system", "evidence", "replication_status",
                           "replication_evidence_dois", "text_access"], findings)
    write("papers.csv", ["doi", "year", "venue", "title", "authors", "clusters", "n_findings",
                         "text_access"], sorted(papers.values(), key=lambda p: (str(p.get("year")), p["doi"])))
    write("coded_papers.csv", ["doi", "cluster", "coded_in", "year", "venue", *DIMS, "datasets",
                               "split_protocol", "split_protocol_evidence", "evaluation_protocol",
                               "evaluation_protocol_evidence", "code_public", "weights_public", "licence",
                               "n_subjects", "comparable_to_moabb_or_open_eeg_bench",
                               "non_comparability_reason", "fm_or_pretraining_claim",
                               "fm_scrutiny_checklist", "segment_or_trial_leakage"], coded)
    write("fulltext_manifest.csv", ["doi", "fulltext_route", "fulltext_format", "fulltext_bytes",
                                    "body_text_chars", "fulltext_retrieved_utc"],
          sorted(fulltext.values(), key=lambda r: r["doi"]))
    write("conflicts.csv", ["cluster", "conflict_index", "record"], conflicts)


if __name__ == "__main__":
    main()
