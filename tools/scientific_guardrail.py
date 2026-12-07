#!/usr/bin/env python3
"""
Scientific Integrity Guardrail for LaTeX Manuscripts (DarkMatterK3@Home).

Complements scripts/check_tier_language.py (which audits Markdown docs) by
auditing standalone LaTeX (.tex) manuscripts to prevent premature cosmological
discovery claims based on mock or simulated datasets.

Usage:
    python3 tools/scientific_guardrail.py
    python3 tools/scientific_guardrail.py --selftest
    python3 tools/scientific_guardrail.py --strict-real-data
"""

import argparse
import json
import os
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
VERIFIED_MANIFEST = REPO_ROOT / "data" / "verified_observational_manifest.json"

# Phrases indicating the manuscript's primary experiment uses mock/simulated data
# (avoids false positives on "zero synthetic" or "LambdaCDM simulations").
MOCK_EXPERIMENT_PHRASES = [
    "mock catalog",
    "catalogue mock",
    "mock galaxies",
    "galaxies simulées",
    "données simulées",
    "simulated white-noise",
    "bruit blanc",
    "synthetic mock catalog",
    "simulated schematic illustration",
    "plot\\_k3\\_discovery.py",
    "plot_k3_discovery.py",
]

POC_FRAMING_MARKERS = [
    "proof of concept",
    "preuve de concept",
    "software benchmark",
    "banc d'essai",
]

PREMATURE_DISCOVERY_CLAIMS = [
    "first observation of a k3",
    "empirical proof of topological symmetry breaking",
    "une découverte fondamentale",
    "a fundamental discovery",
    "first empirical software observation",
    "first software-driven empirical proof",
    "première observation d'un nœud k3",
]


def has_verified_real_data_manifest() -> bool:
    """Return True only if an audited SDSS DR17 / Euclid observational manifest exists."""
    if not VERIFIED_MANIFEST.exists():
        return False
    try:
        data = json.loads(VERIFIED_MANIFEST.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    sources = {str(s).upper() for s in data.get("catalogs", [])}
    return bool(data.get("verified") is True and ({"SDSS_DR17", "EUCLID"} & sources))


def find_standalone_tex_files(root: Path) -> list[Path]:
    """Return standalone LaTeX manuscripts containing \\begin{document}."""
    tex_files: list[Path] = []
    for path in root.rglob("*.tex"):
        parts = set(path.relative_to(root).parts)
        if ".git" in parts or "vendor" in parts:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        if "\\begin{document}" in text:
            tex_files.append(path)
    return sorted(tex_files)


def audit_tex_content(label: str, content: str, real_data_verified: bool) -> list[str]:
    """Audit a single LaTeX document string and return a list of violations."""
    errors: list[str] = []
    lowered = content.lower()

    uses_mock_experiment = any(phrase in lowered for phrase in MOCK_EXPERIMENT_PHRASES)
    has_poc_framing = any(marker in lowered for marker in POC_FRAMING_MARKERS)

    if uses_mock_experiment and not has_poc_framing:
        errors.append(
            f"{label}: primary experiment uses mock/simulated data without explicit 'Proof of Concept' / 'Preuve de Concept' framing."
        )

    if not real_data_verified:
        for claim in PREMATURE_DISCOVERY_CLAIMS:
            if claim in lowered:
                errors.append(
                    f"{label}: contains premature discovery claim ('{claim}') without a verified observational manifest ({VERIFIED_MANIFEST.relative_to(REPO_ROOT)})."
                )

    return errors


def check_scientific_integrity(strict_real_data: bool = False) -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Block builds/releases when USE_MOCK_DATA=true
    if os.getenv("USE_MOCK_DATA", "false").strip().lower() == "true":
        errors.append(
            "USE_MOCK_DATA=true is active. Disable mock mode before building scientific releases."
        )

    real_data_verified = has_verified_real_data_manifest()

    # 2. Audit all standalone LaTeX manuscripts in the repository
    tex_files = find_standalone_tex_files(REPO_ROOT)
    for tex_path in tex_files:
        rel = str(tex_path.relative_to(REPO_ROOT))
        content = tex_path.read_text(encoding="utf-8", errors="replace")
        errors.extend(audit_tex_content(rel, content, real_data_verified))

    # 3. Audit core worker for randomized tensor stubs
    worker_path = REPO_ROOT / "core" / "t4_worker.py"
    if worker_path.exists():
        worker_src = worker_path.read_text(encoding="utf-8", errors="replace")
        if "torch.rand" in worker_src:
            msg = (
                "core/t4_worker.py still contains 'torch.rand' mock tensor logic. "
                "Real SDSS DR17 / Euclid catalog ingestion is required before scientific publication."
            )
            if strict_real_data:
                errors.append(msg)
            else:
                warnings.append(msg)

    if strict_real_data and not real_data_verified:
        errors.append(
            f"--strict-real-data enabled, but verified observational manifest is missing: {VERIFIED_MANIFEST.relative_to(REPO_ROOT)}"
        )

    for warning in warnings:
        print(f"[WARNING] {warning}")

    if errors:
        print("\n[BLOCKED] Scientific Integrity Guardrail Triggered:")
        for err in errors:
            print(f"  - {err}")
        print(
            "\nAction Required: Frame simulation manuscripts explicitly as Software Proofs of Concept "
            "and complete audited SDSS DR17 / Euclid experiments before claiming physical discoveries."
        )
        return 1

    print(
        f"[OK] Scientific integrity guardrail passed ({len(tex_files)} standalone LaTeX file(s) audited; "
        f"real_data_verified={real_data_verified})."
    )
    return 0


def run_selftest() -> int:
    """Verify positive and negative guardrail control cases."""
    cases = [
        (
            "valid_poc_simulation",
            "\\begin{document} Software Proof of Concept using a mock catalog. \\end{document}",
            False,
            0,
        ),
        (
            "unframed_mock_experiment",
            "\\begin{document} Results from our mock catalog show strong asymmetry. \\end{document}",
            False,
            1,
        ),
        (
            "premature_discovery_claim",
            "\\begin{document} \\section{Conclusion: A Fundamental Discovery} \\end{document}",
            False,
            1,
        ),
        (
            "real_data_mentioning_lcdm_simulations",
            "\\begin{document} Real Euclid Q1 data with zero synthetic fallback, compared with LambdaCDM simulations. \\end{document}",
            False,
            0,
        ),
    ]

    passed = 0
    for name, text, verified, expected_min_errors in cases:
        errs = audit_tex_content(name, text, verified)
        ok = (len(errs) == 0) if expected_min_errors == 0 else (len(errs) >= expected_min_errors)
        if not ok:
            print(f"scientific_guardrail.py self-test: FAIL ({name}): got {errs}")
            return 1
        passed += 1

    print(f"scientific_guardrail.py self-test: PASS ({passed}/{len(cases)} control cases)")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Enforce scientific integrity guardrails for LaTeX manuscripts."
    )
    parser.add_argument(
        "--selftest",
        action="store_true",
        help="Run built-in unit tests on positive and negative control cases.",
    )
    parser.add_argument(
        "--strict-real-data",
        action="store_true",
        help="Fail unless real observational data ingestion is verified and mock worker stubs are removed.",
    )
    args = parser.parse_args()
    if args.selftest:
        sys.exit(run_selftest())
    sys.exit(check_scientific_integrity(strict_real_data=args.strict_real_data))


if __name__ == "__main__":
    main()
