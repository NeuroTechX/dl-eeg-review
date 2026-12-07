#!/usr/bin/env python3
"""Export the review's Phase 2 evidence from a local Claude Science store into this repository.

    python3 scripts/export_from_claude_science.py [--root-frame 85d4d0db-...] [--out .]

Reads the store read-only. Copies structured evidence and search provenance; never copies
retrieved full texts (PDF/HTML/XML/TXT), and strips abstracts from the citation corpora.
"""
from __future__ import annotations

import argparse
import glob
import json
import re
import shutil
import sqlite3
from pathlib import Path

ROOT_FRAME = "85d4d0db-e3f6-45bc-8da3-01c2d2037adb"
DROP_KEYS = {"abstract", "abstract_text", "abstract_inverted_index"}
EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")


def strip(obj):
    """Remove abstracts (publisher text) and e-mail addresses recursively."""
    if isinstance(obj, dict):
        return {k: strip(v) for k, v in obj.items() if k not in DROP_KEYS}
    if isinstance(obj, list):
        return [strip(v) for v in obj]
    if isinstance(obj, str):
        return EMAIL.sub("[email removed]", obj)
    return obj


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--store", default=str(Path.home() / ".claude-science"))
    ap.add_argument("--root-frame", default=ROOT_FRAME)
    ap.add_argument("--out", default=".")
    a = ap.parse_args()

    org = Path(glob.glob(f"{a.store}/orgs/*/operon-cli.db")[0]).parent
    art = org / "artifacts"
    ws = org / "workspaces" / a.root_frame
    out = Path(a.out)
    db = sqlite3.connect(f"file:{org / 'operon-cli.db'}?mode=ro", uri=True)

    def by_version(vid: str) -> Path:
        row = db.execute("select storage_path from artifact_versions where id=?", (vid,)).fetchone()
        return art / row[0]

    def latest(filename: str) -> Path | None:
        row = db.execute(
            "select v.storage_path from artifacts a join artifact_versions v on v.id=a.latest_version_id "
            "where a.root_frame_id=? and a.filename=? order by v.created_at desc limit 1",
            (a.root_frame, filename)).fetchone()
        return art / row[0] if row else None

    def dump(obj, dest: Path) -> None:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(obj, indent=1, ensure_ascii=False, sort_keys=True) + "\n", encoding="utf-8")

    manifest = json.loads((ws / "phase2_evidence_manifest.json").read_text())

    # 1. Roy et al. 2019 tables (MIT, github.com/hubertjb/dl-eeg-review), as retrieved by the run
    sub = manifest["shared_substrate"]
    (out / "data/roy2019").mkdir(parents=True, exist_ok=True)
    shutil.copyfile(by_version(sub["dleeg_data_items"]), out / "data/roy2019/data_items.csv")
    shutil.copyfile(by_version(sub["dleeg_reporting_results"]), out / "data/roy2019/reporting_results.csv")

    # 2. citation neighbourhood of the anchor paper, abstracts removed
    for key in ("anchor_record", "anchor_forward_corpus", "anchor_backward_corpus",
                "anchor_bibliometrics", "anchor_retrieval_log"):
        dump(strip(json.loads(by_version(sub[key]).read_text())), out / f"data/anchor/{key}.json")

    # 3. per-cluster evidence (current version per the manifest) and search provenance
    for cid, cl in sorted(manifest["clusters"].items()):
        dump(strip(json.loads(by_version(cl["evidence_artifact_version_id"]).read_text())),
             out / f"data/evidence/{cid}.json")
        dump(strip(json.loads(by_version(cl["search_state_artifact_version_id"]).read_text())),
             out / f"data/search/{cid}_search_state.json")
        sat = latest(f"{cid}_saturation_log.json")
        if sat:
            dump(strip(json.loads(sat.read_text())), out / f"data/search/{cid}_saturation_log.json")

    # 4. run provenance
    prov = out / "provenance"
    prov.mkdir(exist_ok=True)
    # The run's workspace is cleaned up as phases close, so a file may be gone by the time
    # this is re-run; an earlier export's copy is then kept. Emails are redacted on the way.
    def copy_text(src, dst):
        if not src.exists():
            print("kept earlier copy (no longer in the workspace):", dst.name)
            return
        dst.write_text(EMAIL.sub("[email removed]", src.read_text(encoding="utf-8")), encoding="utf-8")

    for name in ("phase2_evidence_manifest.json", "gate_criterion_amendments.json", "phase_ledger.json"):
        copy_text(ws / name, prov / name)
    for name in ("review_request.txt", "pipeline_version.json"):
        copy_text(ws / "repo/provenance" / name, prov / name)
    for f in sorted(ws.glob("phase2V*_results.json")):
        copy_text(f, prov / f.name)
    print("exported to", out.resolve())


if __name__ == "__main__":
    main()
