#!/usr/bin/env python3
"""
Strict Lean 4 Zero-Sorry & Axiom Audit Gate for Sun Language (gunes-dili)
=========================================================================
Compiles the `proofs/` Lake project, extracts every `theorem` / `lemma`
across `proofs/SunLanguage/*.lean`, runs `#print axioms` on EVERY single one
via `lake env lean`, and verifies:
  1. Zero `sorry` / `sorryAx` anywhere in source or kernel output.
  2. Zero custom / unverified axioms (only standard Lean 4 core axioms:
     `propext`, `Quot.sound`, `Classical.choice`, `Lean.ofReduceBool`, `Lean.trustCompiler`).
  3. Zero trivial `True := by trivial` placeholder theorems.
"""

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROOFS_DIR = ROOT / "proofs"
SUN_DIR = PROOFS_DIR / "SunLanguage"

ALLOWED_AXIOMS = {
    "propext",
    "Quot.sound",
    "Classical.choice",
    "Lean.ofReduceBool",
    "Lean.trustCompiler",
}


def find_theorems():
    found = []
    for lf in sorted(SUN_DIR.glob("*.lean")):
        mod = f"SunLanguage.{lf.stem}"
        text = lf.read_text(encoding="utf-8")
        # Scan for real sorry tokens outside comments
        stripped = re.sub(r"/-.*?-/", "", text, flags=re.S)
        stripped = re.sub(r"--.*", "", stripped)
        if re.search(r"\bsorry\b", stripped):
            print(f"[FAIL] Real `sorry` found in {lf.relative_to(ROOT)}")
            sys.exit(1)
        if re.search(r":\s*True\s*:=\s*by\s+trivial", stripped):
            print(f"[FAIL] Trivial placeholder `True := by trivial` found in {lf.relative_to(ROOT)}")
            sys.exit(1)

        ns = mod
        for m in re.finditer(r"^\s*(?:theorem|lemma)\s+([A-Za-z0-9_'.]+)", stripped, flags=re.M):
            found.append((mod, f"{ns}.{m.group(1)}"))
    return found


def main() -> int:
    print("[audit_lean_axioms] Running `lake build` in proofs/ ...")
    res = subprocess.run(["lake", "build"], cwd=str(PROOFS_DIR), capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stdout)
        print(res.stderr)
        print("[FAIL] `lake build` failed.")
        return 1

    theorems = find_theorems()
    if not theorems:
        print("[FAIL] No theorems found in proofs/SunLanguage/*.lean")
        return 1

    lines = ["import SunLanguage"]
    for _mod, fqname in theorems:
        lines.append(f"#print axioms {fqname}")

    with tempfile.NamedTemporaryFile("w", suffix=".lean", dir=str(PROOFS_DIR), delete=False, encoding="utf-8") as tf:
        tf.write("\n".join(lines) + "\n")
        tmp_path = Path(tf.name)

    try:
        ax_res = subprocess.run(
            ["lake", "env", "lean", str(tmp_path)],
            cwd=str(PROOFS_DIR),
            capture_output=True,
            text=True,
        )
        if ax_res.returncode != 0:
            print(ax_res.stdout)
            print(ax_res.stderr)
            print("[FAIL] `#print axioms` check failed.")
            return 1

        output = ax_res.stdout
        bad = []
        used_axioms = set()
        for line in output.splitlines():
            line = line.strip()
            if "depends on axioms:" in line:
                m = re.search(r"depends on axioms:\s*\[([^\]]*)\]", line)
                if m:
                    for ax in [a.strip() for a in m.group(1).split(",") if a.strip()]:
                        used_axioms.add(ax)
                        if ax not in ALLOWED_AXIOMS:
                            bad.append((line, ax))
            elif "sorryAx" in line:
                bad.append((line, "sorryAx"))

        if bad:
            for ln, ax in bad:
                print(f"[FAIL] Disallowed axiom `{ax}`: {ln}")
            return 1

        by_mod = {}
        for mod, _fq in theorems:
            by_mod[mod] = by_mod.get(mod, 0) + 1
        print(f"[PASS] Audited {len(theorems)} machine-checked theorems across {len(by_mod)} modules (0 sorry, 0 custom axioms).")
        for mod, cnt in sorted(by_mod.items()):
            print(f"   - {mod}: {cnt} theorems")
        print(f"   - Axioms observed: {sorted(used_axioms) if used_axioms else ['none (pure constructive)']}")
        return 0
    finally:
        if tmp_path.exists():
            tmp_path.unlink()


if __name__ == "__main__":
    sys.exit(main())
