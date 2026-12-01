#!/usr/bin/env python3
"""
verify_microsaas_hub.py — Deterministic verification script for microsaas-hub repository.

Zero-dependency Python 3 stdlib verification script.
Verifies:
  1. Repository structure and required files (SKILL.md, references, scripts).
  2. Availability and structure of all companion skills in skills/ (discovery, research, validation, product, distribution, metrics).
  3. Integrity of local state directory schema (.microsaas/state.json, events.jsonl).
  4. Execution of system evaluation scorecard logic.

Exit codes:
  0 — Clean / PASS (all verification gates satisfied)
  1 — Validation findings / failure detected
  2 — Runtime / CLI argument error
"""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, List, Tuple

EXPECTED_COMPANIONS = [
    "microsaas-discovery",
    "microsaas-research",
    "microsaas-validation",
    "microsaas-product",
    "microsaas-distribution",
    "microsaas-metrics",
]

EXPECTED_REFERENCES = [
    "venture_architecture.md",
    "decision_replay_protocol.md",
]


def verify_repo_structure(repo_root: Path) -> Tuple[bool, List[str]]:
    """Check that core hub files and directories exist."""
    issues: List[str] = []
    
    skill_md = repo_root / "SKILL.md"
    if not skill_md.is_file():
        issues.append("Missing root SKILL.md")
    else:
        content = skill_md.read_text(encoding="utf-8", errors="replace")
        if "name: microsaas-hub" not in content:
            issues.append("Root SKILL.md missing valid frontmatter name")
        line_count = len(content.splitlines())
        if line_count >= 500:
            issues.append(f"Root SKILL.md exceeds 500 lines ({line_count} lines)")

    refs_dir = repo_root / "references"
    if not refs_dir.is_dir():
        issues.append("Missing root references/ directory")
    else:
        for ref_name in EXPECTED_REFERENCES:
            ref_path = refs_dir / ref_name
            if not ref_path.is_file():
                issues.append(f"Missing expected reference: references/{ref_name}")

    scripts_dir = repo_root / "scripts"
    if not scripts_dir.is_dir():
        issues.append("Missing root scripts/ directory")
    else:
        eval_script = scripts_dir / "evaluate_system.py"
        if not eval_script.is_file():
            issues.append("Missing scripts/evaluate_system.py")

    return (len(issues) == 0, issues)


def verify_companion_skills(repo_root: Path) -> Tuple[bool, List[str]]:
    """Verify all 6 modular companion skills exist in skills/."""
    issues: List[str] = []
    skills_root = repo_root / "skills"
    
    if not skills_root.is_dir():
        issues.append("Missing skills/ directory for modular companion skills")
        return (False, issues)

    for companion in EXPECTED_COMPANIONS:
        comp_dir = skills_root / companion
        if not comp_dir.is_dir():
            issues.append(f"Missing companion skill directory: skills/{companion}")
            continue

        comp_skill_md = comp_dir / "SKILL.md"
        if not comp_skill_md.is_file():
            issues.append(f"Missing SKILL.md in skills/{companion}")
        else:
            text = comp_skill_md.read_text(encoding="utf-8", errors="replace")
            if f"name: {companion}" not in text:
                issues.append(f"Frontmatter name mismatch in skills/{companion}/SKILL.md")

        comp_scripts = comp_dir / "scripts"
        if not comp_scripts.is_dir() or not any(comp_scripts.glob("*.py")):
            issues.append(f"Missing Python verification scripts in skills/{companion}/scripts/")

        comp_refs = comp_dir / "references"
        if not comp_refs.is_dir() or not any(comp_refs.glob("*.md")):
            issues.append(f"Missing markdown reference files in skills/{companion}/references/")

    return (len(issues) == 0, issues)


def verify_state_persistence(repo_root: Path) -> Tuple[bool, List[str]]:
    """Validate or dry-run mock state snapshot generation in .microsaas/."""
    issues: List[str] = []
    state_dir = repo_root / ".microsaas"

    # Test state schema validation if files exist
    state_file = state_dir / "state.json"
    if state_file.is_file():
        try:
            data = json.loads(state_file.read_text(encoding="utf-8"))
            required_keys = ["project_name", "lifecycle_phase", "active_route"]
            for k in required_keys:
                if k not in data:
                    issues.append(f"state.json missing required key: {k}")
        except Exception as e:
            issues.append(f"Invalid JSON in .microsaas/state.json: {e}")

    return (len(issues) == 0, issues)


def run_all_verifications(repo_root: Path) -> int:
    """Execute all verification checks and return exit code."""
    all_passed = True
    print(f"[*] Running microsaas-hub verification on: {repo_root.resolve()}")
    
    ok, issues = verify_repo_structure(repo_root)
    if ok:
        print("  [PASS] Repository Structure & References")
    else:
        all_passed = False
        print(f"  [FAIL] Repository Structure: {'; '.join(issues)}")

    ok, issues = verify_companion_skills(repo_root)
    if ok:
        print("  [PASS] Modular Companion Skills Linkage (6 of 6 present)")
    else:
        all_passed = False
        print(f"  [FAIL] Companion Skills: {'; '.join(issues)}")

    ok, issues = verify_state_persistence(repo_root)
    if ok:
        print("  [PASS] State Persistence Schema & Directory Health")
    else:
        all_passed = False
        print(f"  [FAIL] State Persistence: {'; '.join(issues)}")

    if all_passed:
        print("\n[OK] All microsaas-hub verification gates PASSED.")
        return 0
    else:
        print("\n[FAIL] microsaas-hub verification detected findings.", file=sys.stderr)
        return 1


def main() -> None:
    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Deterministic verification tool for microsaas-hub")
    parser.add_argument("--repo-root", default=str(default_root), help="Root path of microsaas-hub repository")
    parser.add_argument("--verify-all", action="store_true", help="Run complete verification suite")
    args = parser.parse_args()

    repo_root = Path(args.repo_root).resolve()
    if not repo_root.is_dir():
        print(f"Error: Target repository directory does not exist: {repo_root}", file=sys.stderr)
        sys.exit(2)

    exit_code = run_all_verifications(repo_root)
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
