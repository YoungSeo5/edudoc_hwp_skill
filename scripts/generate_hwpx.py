#!/usr/bin/env python3
"""Document-type auto-routing entry point for HWPX generation via hwp-skill.

edudoc-owned router. It never modifies `skills/hwp-skill/` (protected reference
skill) — it only classifies the requested document type and dispatches to the
matching hwp-skill script as a subprocess, the same pattern already used by
`core/exporters/hwpx_via_hwpskill.py`.

Routed scripts (all under skills/hwp-skill/scripts/):

    gonmun.py            표준 기안문 (행안부 2025 서식)
    gyeonggi_gonmun.py    경기도교육청 공문서작성형식예시 기반 기안문
    bodojaryo.py          정부 표준 보도자료 (레퍼런스 복제)
    gyehoek.py            공공기관 업무계획서 (표지/목차, CLI 플래그 전용)
    md2hwpx.py            임의 Markdown -> HWPX (보고서/회의록/제안서 등)

Classification is based on distinguishing JSON keys (see `classify_doc_type`),
not free-text guessing, so routing stays deterministic and testable.

Usage:
    python3 scripts/generate_hwpx.py --input meta.json --output out.hwpx
    python3 scripts/generate_hwpx.py --input draft.md --output out.hwpx --template report
    python3 scripts/generate_hwpx.py --input meta.json --output out.hwpx --doc-type gyeonggi_gonmun
    python3 scripts/generate_hwpx.py --input meta.json --output out.hwpx --explain   # classify only
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any

SKILL_SCRIPTS_DIR = Path(__file__).resolve().parent

DOC_TYPES = (
    "gonmun",
    "gyeonggi_gonmun",
    "bodojaryo",
    "gyehoek",
    "markdown",
)

# distinguishing JSON keys, most specific first (order matters for classification)
_BODOJARYO_KEYS = {"보도시점", "배포", "부제", "담당"}
_GYEONGGI_KEYS = {"핵심용어", "학교실행표시", "관련", "항목"}
_GONMUN_KEYS = {"수신", "발신명의", "기안자", "경유"}


class RouterError(RuntimeError):
    """Raised when classification or dispatch cannot proceed safely."""


def classify_doc_type(input_path: Path, explicit: str | None = None) -> str:
    """Classify which hwp-skill generator should handle this input.

    Markdown files always route to md2hwpx.py. JSON files are classified by
    distinguishing key presence: bodojaryo > gyeonggi_gonmun > gonmun. gyehoek
    has no natural JSON schema of its own, so it must be requested explicitly.
    """
    if explicit is not None:
        if explicit not in DOC_TYPES:
            raise RouterError(f"unknown --doc-type {explicit!r} (expected one of {DOC_TYPES})")
        return explicit

    if input_path.suffix.lower() in (".md", ".markdown"):
        return "markdown"

    meta = _load_json(input_path)
    keys = set(meta.keys())

    if keys & _BODOJARYO_KEYS:
        return "bodojaryo"
    if keys & _GYEONGGI_KEYS:
        return "gyeonggi_gonmun"
    if keys & _GONMUN_KEYS:
        return "gonmun"

    raise RouterError(
        "could not classify document type from JSON keys "
        f"{sorted(keys)}; pass --doc-type explicitly "
        f"(one of {DOC_TYPES}, e.g. gyehoek which has no JSON schema of its own)"
    )


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _run(cmd: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(
        cmd, capture_output=True, text=True, encoding="utf-8", errors="replace",
    )


def _script(name: str) -> str:
    path = SKILL_SCRIPTS_DIR / name
    if not path.exists():
        raise RouterError(f"hwp-skill script not found: {path} (skills/hwp-skill missing?)")
    return str(path)


def dispatch(doc_type: str, input_path: Path, output_path: Path, *, template: str = "report") -> subprocess.CompletedProcess:
    """Build and run the subprocess command for the classified document type."""
    if doc_type in ("gonmun", "gyeonggi_gonmun", "bodojaryo"):
        script_name = {
            "gonmun": "gonmun.py",
            "gyeonggi_gonmun": "gyeonggi_gonmun.py",
            "bodojaryo": "bodojaryo.py",
        }[doc_type]
        return _run([
            sys.executable, _script(script_name),
            "--input", str(input_path), "--output", str(output_path),
        ])

    if doc_type == "gyehoek":
        meta = _load_json(input_path)
        cmd = [sys.executable, _script("gyehoek.py"), "--output", str(output_path)]
        title = meta.get("제목")
        if title:
            cmd += ["--title", str(title)]
        else:
            cmd += ["--no-title"]
        cmd += ["--toc"] if meta.get("목차") else ["--no-toc"]
        if meta.get("날짜"):
            cmd += ["--date", str(meta["날짜"])]
        return _run(cmd)

    if doc_type == "markdown":
        return _run([
            sys.executable, _script("md2hwpx.py"),
            str(input_path), "--output", str(output_path), "--template", template,
        ])

    raise RouterError(f"unhandled doc_type {doc_type!r}")


def validate(output_path: Path) -> dict:
    """Run hwp-skill's validate.py; rely on VALID/INVALID text, not exit code."""
    validate_script = SKILL_SCRIPTS_DIR / "validate.py"
    if not validate_script.exists() or not output_path.exists():
        return {"passed": None, "summary": "validate.py or output missing; skipped"}
    result = _run([sys.executable, str(validate_script), str(output_path)])
    out = f"{result.stdout or ''}{result.stderr or ''}"
    passed = ("VALID" in out) and ("INVALID" not in out)
    first_line = next((ln for ln in out.splitlines() if ln.strip()), "")
    return {"passed": passed, "summary": first_line.strip()}


def generate(
    input_path: Path,
    output_path: Path,
    *,
    doc_type: str | None = None,
    template: str = "report",
) -> dict:
    """Classify + dispatch + validate. Returns a structured result dict."""
    classified = classify_doc_type(input_path, explicit=doc_type)
    result = dispatch(classified, input_path, output_path, template=template)

    if result.returncode != 0 or not output_path.exists():
        return {
            "ok": False,
            "doc_type": classified,
            "output": str(output_path),
            "error": (result.stderr or result.stdout or "generation failed").strip()[:800],
        }

    return {
        "ok": True,
        "doc_type": classified,
        "output": str(output_path),
        "validation": validate(output_path),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--input", required=True, type=Path, help="JSON meta 또는 Markdown 입력 파일")
    parser.add_argument("--output", type=Path, help="출력 .hwpx 경로 (--explain 시 불필요)")
    parser.add_argument("--doc-type", choices=DOC_TYPES, help="자동판별을 건너뛰고 강제 지정")
    parser.add_argument("--template", default="report", help="markdown 문서유형일 때 md2hwpx --template 값")
    parser.add_argument("--explain", action="store_true", help="분류 결과만 출력하고 생성은 하지 않음")
    args = parser.parse_args(argv)

    try:
        classified = classify_doc_type(args.input, explicit=args.doc_type)
    except RouterError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2

    if args.explain:
        print(f"doc_type: {classified}")
        return 0

    if not args.output:
        parser.error("--output이 필요합니다 (--explain이 아닌 경우)")

    result = generate(args.input, args.output, doc_type=args.doc_type, template=args.template)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
