#!/usr/bin/env python3
"""경기도교육청 공문서 작성 형식 기반 HWPX 생성기.

「한 곳에 정리한 공문서 작성법」(경기도교육청 공문서작성형식예시_기안문 등)을 기준으로,
학교·교육청 업무 공문에서 자주 쓰는 본문 작성 형식을 자동 생성한다.

핵심 반영 규칙:
    1. 문서는 한글, 가로쓰기, 간결하고 명확한 표현을 기본으로 한다.
    2. 숫자는 특별한 사유가 없으면 아라비아 숫자로 쓴다.
    3. 날짜는 '2026. 7. 10.'처럼 연·월·일 뒤에 온점을 찍고, 월·일 앞의 0은 쓰지 않는다.
    4. 시간은 24시각제 '14:00' 형식으로 쓴다.
    5. 항목기호는 상위 항목부터 다음 순서로 쓴다.
       1. → 가. → 1) → 가) → (1) → (가) → ① → ㉮
    6. 첫째 항목은 왼쪽 기본선에서 시작하고, 둘째 항목부터는 상위 항목보다 2타씩 들여쓴다.
    7. 항목기호와 내용 사이에는 1타를 띄운다.
    8. 관련 문서가 1건이면 '1. 관련: ...' 형식으로 쓴다.
    9. 관련 문서가 2건 이상이면 '1. 관련' 아래에 '가.', '나.'로 나누어 쓴다.
   10. 붙임 뒤에는 쌍점(:)을 쓰지 않는다.
   11. 붙임이 1건이면 번호를 붙이지 않는다.
   12. 붙임이 2건 이상이면 1., 2.로 구분한다.
   13. 첨부물이 있으면 붙임 표시문 끝에서 2타 띄우고 '끝.'을 표시한다.
   14. 첨부물이 없으면 본문 마지막 글자에서 2타 띄우고 '끝.'을 표시한다.
   15. 학교 대상 공문은 필요한 경우 '공문학교실행표시제'를 본문의 '끝.' 다음 줄에 표시한다.
   16. 공문 제목 앞에는 필요한 경우 [제출], [협조], [설문], [출장], [연수], [공모] 등을 붙인다.

예시는 실행 코드가 아니라 주석으로만 정리한다.

    # 관련 1건 예시
    # 1. 관련: ○○과-1234(2026. 7. 1.)

    # 관련 2건 이상 예시
    # 1. 관련
    #   가. 교육부-1234(2026. 7. 1.)
    #   나. 경기도교육청-5678(2026. 7. 3.), 「2026년 ○○ 운영 계획」

    # 본문 항목 예시
    # 2. ○○ 업무 추진을 위하여 아래와 같이 담당자 협의를 안내하오니 협조하여 주시기 바랍니다.
    #   가. 일시: 2026. 7. 10.(금) 14:00∼17:00
    #   나. 장소: 경기도교육청 소회의실
    #   다. 대상: 업무 담당자 20명
    #   라. 내용: ○○ 운영 방향 협의

    # 붙임 1건 예시
    # 붙임  ○○ 계획서 1부.  끝.

    # 붙임 2건 이상 예시
    # 붙임  1. ○○ 계획서 1부.
    #       2. ○○ 명단 1부.  끝.

    # 첨부물이 없는 경우 예시
    # 많은 협조 부탁드립니다.  끝.

    # 날짜 표기 예시
    # 2024.09.06.  ->  2024. 9. 6.
    # 2023.11.21(화)  ->  2023. 11. 21.(화)

    # 시간 표기 예시
    # 오후 3시 20분  ->  15:20
    # 오전 8시 9분   ->  08:09

    # 쌍점 표기 예시
    # 원장 : 김갑동  ->  원장: 김갑동
    # 일시 : 2026. 7. 10.  ->  일시: 2026. 7. 10.

    # 물결표 표기 예시
    # 14:00 ~ 17:00  ->  14:00∼17:00

    # 공문핵심용어표시제 제목 예시
    # [제출] ○○ 교육활동 유공 표창 대상자 추천
    # [설문] ○○ 운영 평가 설문 협조

    # 공문학교실행표시제 예시
    # 본 문서는 각급학교에(까지) 발송합니다.
    # 제출   출장   자료집계   자체계획수립   위원회심의   교육과정반영   자체연수   의견조사
    # ○                          ○

사용법:
    python3 scripts/gyeonggi_gonmun.py --input gonmun.json --output 기안문.hwpx

JSON 스키마:
    {
      "기관명": "경기도교육청",
      "수신": "○○○학교장",
      "경유": "",
      "핵심용어": "제출",
      "제목": "2026년 ○○ 자료 제출 안내",

      "관련": [
        "○○과-1234(2026. 7. 1.)",
        "경기도교육청-5678(2026. 7. 3.), 「2026년 ○○ 운영 계획」"
      ],

      "본문": [
        "○○ 업무 추진을 위하여 아래와 같이 자료 제출을 요청하오니 협조하여 주시기 바랍니다."
      ],

      "항목": [
        {
          "text": "제출 개요",
          "children": [
            {"text": "제출기한: 2026. 7. 10.(금) 18:00"},
            {"text": "제출방법: K-에듀파인 자료집계"}
          ]
        }
      ],

      "body": [
        "1. 관련: ○○과-1234(2026. 7. 1.)",
        "2. ○○ 업무 추진을 위하여 아래와 같이 안내합니다.",
        "  가. 일시: 2026. 7. 10.(금) 14:00∼17:00",
        "  나. 장소: 경기도교육청 소회의실"
      ],

      "붙임": ["○○ 계획서 1부."],
      "끝": true,

      "학교실행표시": {
        "사용": true,
        "발송범위": "각급학교",
        "항목": {
          "제출": true,
          "출장": false,
          "자료집계": true,
          "자체계획수립": false,
          "위원회심의": false,
          "교육과정반영": false,
          "자체연수": false,
          "의견조사": false
        }
      },

      "발신명의": "경기도교육감",
      "기안자": "주무관 홍길동",
      "검토자": "장학사 김영희",
      "결재권자": "과장 이철수",
      "협조자": "",
      "시행": "○○과-1234 (2026. 7. 10.)",
      "접수": "",
      "우편번호": "16508",
      "주소": "경기도 수원시 영통구 도청로 28 경기도교육청",
      "홈페이지": "www.goe.go.kr",
      "전화": "031-000-0000",
      "전송": "031-000-0001",
      "이메일": "sample@goe.go.kr",
      "공개구분": "공개"
    }

주의:
    - body를 직접 넣으면 관련/본문/항목 자동 조립보다 body가 우선된다.
    - 관련/본문/항목을 넣으면 코드가 공문서 항목 형식에 맞춰 body를 자동 생성한다.
    - HWPX 스타일 ID는 templates/gonmun2025/header.xml 또는 templates/gyeonggi_gonmun/header.xml에 맞춰야 한다.
    - 경기도교육청 자료 기준 본문 기본 줄 간격은 123%가 권장되므로 header.xml의 PP_BODY 스타일도 이에 맞추는 것이 좋다.
"""

import argparse
import html
import json
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path
from typing import Any


SKILL_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SKILL_DIR / "scripts"))

from hwpx_helpers import NS_DECL, next_id, reset_id, xml_escape  # noqa: E402


# ─────────────────────────────────────────────────────────────
# 템플릿 경로
# ─────────────────────────────────────────────────────────────

GONMUN_TEMPLATE = SKILL_DIR / "templates" / "gonmun" / "section0.xml"

GYEONGGI_HEADER = SKILL_DIR / "templates" / "gyeonggi_gonmun" / "header.xml"
GYEONGGI_SECTION = SKILL_DIR / "templates" / "gyeonggi_gonmun" / "section0.xml"

GONMUN2025_HEADER = SKILL_DIR / "templates" / "gonmun2025" / "header.xml"
GONMUN2025_SECTION = SKILL_DIR / "templates" / "gonmun2025" / "section0.xml"

HEADER_XML = GYEONGGI_HEADER if GYEONGGI_HEADER.exists() else GONMUN2025_HEADER
SECTION_XML = GYEONGGI_SECTION if GYEONGGI_SECTION.exists() else GONMUN2025_SECTION


# ─────────────────────────────────────────────────────────────
# 스타일 ID
# 실제 값은 header.xml의 charPr / paraPr ID와 맞아야 한다.
# ─────────────────────────────────────────────────────────────

CP_BODY = "11"      # 본문
CP_ORG = "12"       # 기관명
CP_SENDER = "13"    # 발신명의
CP_LABEL = "14"     # 수신/제목/붙임 라벨
CP_FOOT = "15"      # 결문

PP_BODY = "23"      # 본문 문단. 경기도교육청 자료 기준 123% 권장
PP_CENTER = "24"    # 가운데 정렬
PP_FOOT = "25"      # 결문 문단

SEP = "─" * 46


FIELDS = [
    "기관명", "수신", "경유", "핵심용어", "제목", "발신명의",
    "기안자", "검토자", "결재권자", "협조자",
    "시행", "접수", "우편번호", "주소", "홈페이지",
    "전화", "전송", "이메일", "공개구분",
]


CORE_KEYWORDS = {"제출", "협조", "설문", "출장", "연수", "공모"}

SCHOOL_ACTION_COLUMNS = [
    "제출",
    "출장",
    "자료집계",
    "자체계획수립",
    "위원회심의",
    "교육과정반영",
    "자체연수",
    "의견조사",
]


# ─────────────────────────────────────────────────────────────
# 공문서 표기 정규화
# ─────────────────────────────────────────────────────────────

def normalize_date_text(text: str) -> str:
    """공문서 날짜 표기 규칙에 맞게 일부 날짜 문자열을 정리한다.

    예시는 주석 처리:
        # 2024.09.06. -> 2024. 9. 6.
        # 2023.11.21(화) -> 2023. 11. 21.(화)
    """
    if not text:
        return text

    def repl_full_date(m: re.Match[str]) -> str:
        year = int(m.group(1))
        month = int(m.group(2))
        day = int(m.group(3))
        suffix = m.group(4) or ""
        return f"{year}. {month}. {day}.{suffix}"

    text = re.sub(
        r"(?<!\d)(\d{4})\.\s*0?(\d{1,2})\.\s*0?(\d{1,2})\.?\s*(\([월화수목금토일]\))?",
        repl_full_date,
        text,
    )

    return text


def normalize_punctuation(text: str) -> str:
    """공문서 문장부호 표기 규칙 일부를 정리한다.

    예시는 주석 처리:
        # 원장 : 김갑동 -> 원장: 김갑동
        # 붙임:  ○○계획서 -> 붙임  ○○계획서
        # 14:00 ~ 17:00 -> 14:00∼17:00
    """
    if not text:
        return text

    # 쌍점 앞은 붙이고 뒤는 1타 띄움.
    # 시간 표기 14:00은 건드리지 않기 위해 앞뒤가 숫자인 경우는 제외한다.
    text = re.sub(r"(?<!\d)\s+:\s*", ": ", text)
    text = re.sub(r"(?<!\d):\s*", ": ", text)

    # 붙임 뒤에는 쌍점을 쓰지 않음.
    text = re.sub(r"^붙임\s*:\s*", "붙임  ", text)

    # 범위 표기는 물결표 대신 '∼' 사용.
    text = re.sub(r"\s*~\s*", "∼", text)

    return text


def normalize_spacing(text: str) -> str:
    """공문서에서 자주 보이는 띄어쓰기 오류 일부를 안전한 범위에서 정리한다."""
    if not text:
        return text

    replacements = {
        "그 동안": "그동안",
        "첫 해": "첫해",
        "이 날": "이날",
        "더욱 더": "더욱더",
        "안됩니다": "안 됩니다",
        "변동없음": "변동 없음",
        "사용중인": "사용 중인",
        "향후": "앞으로",
        "금일": "오늘",
    }

    for src, dst in replacements.items():
        text = text.replace(src, dst)

    text = re.sub(r"제\s+(\d+)", r"제\1", text)
    text = re.sub(r"법\s+제\s+(\d+)조", r"법 제\1조", text)
    text = re.sub(r"(\d+)%이상", r"\1% 이상", text)
    text = re.sub(r"(\d+)년이상", r"\1년 이상", text)
    text = re.sub(r"(\d+)일내", r"\1일 내", text)
    text = re.sub(r"각(\d+)부", r"각 \1부", text)

    return text


def normalize_official_text(text: str) -> str:
    """날짜·부호·일부 띄어쓰기를 공문서 작성 형식에 맞게 정리한다."""
    text = normalize_date_text(text)
    text = normalize_punctuation(text)
    text = normalize_spacing(text)
    return text


def clean_related(text: str) -> str:
    """관련 문서 표기에서 불필요한 '호'를 정리한다.

    예시는 주석 처리:
        # ○○과-1234(2026. 7. 1.)호 -> ○○과-1234(2026. 7. 1.)
    """
    text = normalize_official_text(text.strip())
    text = re.sub(r"(\(\d{4}\.\s*\d{1,2}\.\s*\d{1,2}\.\))호\b", r"\1", text)
    return text


# ─────────────────────────────────────────────────────────────
# 항목기호 생성
# ─────────────────────────────────────────────────────────────

HANGUL_SEQ = [
    "가", "나", "다", "라", "마", "바", "사", "아", "자", "차", "카", "타", "파", "하",
    "거", "너", "더", "러", "머", "버", "서", "어", "저", "처", "커", "터", "퍼", "허",
    "고", "노", "도", "로", "모", "보", "소", "오", "조", "초", "코", "토", "포", "호",
    "구", "누", "두", "루", "무", "부", "수", "우", "주", "추", "쿠", "투", "푸", "후",
]

CIRCLED_NUMBERS = [
    "①", "②", "③", "④", "⑤", "⑥", "⑦", "⑧", "⑨", "⑩",
    "⑪", "⑫", "⑬", "⑭", "⑮", "⑯", "⑰", "⑱", "⑲", "⑳",
]

CIRCLED_HANGUL = [
    "㉮", "㉯", "㉰", "㉱", "㉲", "㉳", "㉴", "㉵", "㉶", "㉷", "㉸", "㉹", "㉺", "㉻",
]


def hangul_item(index: int) -> str:
    if index < len(HANGUL_SEQ):
        return HANGUL_SEQ[index]
    return HANGUL_SEQ[index % len(HANGUL_SEQ)]


def item_marker(level: int, index: int) -> str:
    """공문서 항목기호 체계에 따른 항목기호를 반환한다.

    level 0: 1.
    level 1: 가.
    level 2: 1)
    level 3: 가)
    level 4: (1)
    level 5: (가)
    level 6: ①
    level 7: ㉮
    """
    n = index + 1

    if level == 0:
        return f"{n}."
    if level == 1:
        return f"{hangul_item(index)}."
    if level == 2:
        return f"{n})"
    if level == 3:
        return f"{hangul_item(index)})"
    if level == 4:
        return f"({n})"
    if level == 5:
        return f"({hangul_item(index)})"
    if level == 6:
        return CIRCLED_NUMBERS[index] if index < len(CIRCLED_NUMBERS) else f"{n}"
    if level == 7:
        return CIRCLED_HANGUL[index] if index < len(CIRCLED_HANGUL) else hangul_item(index)

    return f"-"


def make_item_line(level: int, index: int, text: str) -> str:
    """항목 들여쓰기와 항목기호를 적용한 한 줄을 만든다.

    둘째 항목부터 상위 항목보다 오른쪽으로 2타씩 이동한다.
    항목기호와 내용 사이에는 1타를 띄운다.
    """
    indent = "  " * level
    marker = item_marker(level, index)
    text = normalize_official_text(text.strip())
    return f"{indent}{marker} {text}"


def format_nested_items(items: list[Any], level: int = 0) -> list[str]:
    """중첩 항목 구조를 공문서 항목기호 체계로 변환한다.

    입력 예시는 주석 처리:
        # [
        #   {
        #     "text": "추진 개요",
        #     "children": [
        #       {"text": "일시: 2026. 7. 10.(금) 14:00∼17:00"},
        #       {"text": "장소: 경기도교육청 소회의실"}
        #     ]
        #   }
        # ]
    """
    lines: list[str] = []

    for i, item in enumerate(items):
        if isinstance(item, str):
            lines.append(make_item_line(level, i, item))
            continue

        if isinstance(item, dict):
            text = str(item.get("text", "")).strip()
            if text:
                lines.append(make_item_line(level, i, text))

            children = item.get("children") or []
            if children:
                lines.extend(format_nested_items(children, level + 1))

    return lines


# ─────────────────────────────────────────────────────────────
# 본문 조립
# ─────────────────────────────────────────────────────────────

def ensure_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v) for v in value if str(v).strip()]
    if isinstance(value, str) and value.strip():
        return [value]
    return []


def build_title(meta: dict[str, Any]) -> str:
    title = str(meta.get("제목", "") or "").strip()
    keyword = str(meta.get("핵심용어", "") or "").strip()

    if keyword:
        keyword = keyword.strip("[]")
        if keyword in CORE_KEYWORDS and not title.startswith(f"[{keyword}]"):
            title = f"[{keyword}] {title}"

    return normalize_official_text(title)


def build_body_lines(meta: dict[str, Any]) -> list[str]:
    """JSON 입력을 공문서 본문 줄 목록으로 변환한다.

    우선순위:
        1. body가 있으면 그대로 사용하되 정규화만 적용한다.
        2. body가 없으면 관련 + 본문 + 항목을 조립한다.
    """
    raw_body = ensure_list(meta.get("body"))
    if raw_body:
        return [normalize_official_text(line) for line in raw_body]

    lines: list[str] = []

    related = ensure_list(meta.get("관련"))
    main_paragraphs = ensure_list(meta.get("본문"))
    nested_items = meta.get("항목") or meta.get("items") or []

    next_number = 1

    if related:
        if len(related) == 1:
            lines.append(f"{next_number}. 관련: {clean_related(related[0])}")
        else:
            lines.append(f"{next_number}. 관련")
            for i, rel in enumerate(related):
                lines.append(make_item_line(1, i, clean_related(rel)))
        next_number += 1

    if main_paragraphs:
        if related or len(main_paragraphs) > 1 or nested_items:
            for paragraph in main_paragraphs:
                lines.append(f"{next_number}. {normalize_official_text(paragraph.strip())}")
                next_number += 1
        else:
            # 관련 없이 본문 항목이 하나만 있으면 항목숫자 '1.'을 붙이지 않는다.
            lines.append(normalize_official_text(main_paragraphs[0].strip()))

    if nested_items:
        item_lines = format_nested_items(nested_items, level=1 if lines else 0)
        lines.extend(item_lines)

    return lines


def append_attachments_and_end(
    body_lines: list[str],
    attachments: list[str],
    use_end: bool = True,
) -> list[str]:
    """본문 뒤에 붙임과 끝 표시를 붙인다.

    예시는 주석 처리:
        # 첨부물이 없으면 본문 마지막 글자에서 2타 띄우고 끝.
        # 첨부물이 있으면 붙임 표시문 끝에서 2타 띄우고 끝.
    """
    lines = list(body_lines)

    if not use_end:
        return lines

    clean_attachments = [normalize_official_text(a.strip()) for a in attachments if a.strip()]

    if not clean_attachments:
        if lines:
            if not re.search(r"\s끝\.?$", lines[-1]):
                lines[-1] = lines[-1].rstrip() + "  끝."
        else:
            lines.append("  끝.")
        return lines

    if len(clean_attachments) == 1:
        lines.append(f"붙임  {clean_attachments[0]}  끝.")
        return lines

    for i, attachment in enumerate(clean_attachments):
        tail = "  끝." if i == len(clean_attachments) - 1 else ""

        if i == 0:
            lines.append(f"붙임  {i + 1}. {attachment}{tail}")
        else:
            lines.append(f"      {i + 1}. {attachment}{tail}")

    return lines


def build_school_action_lines(meta: dict[str, Any]) -> list[str]:
    """공문학교실행표시제 문구를 만든다.

    학교로 발송하는 공문만 대상으로 하며, 공문의 '끝.' 다음 줄에 표시한다.
    """
    config = meta.get("학교실행표시") or {}

    if not isinstance(config, dict):
        return []

    enabled = bool(config.get("사용") or config.get("항목"))
    if not enabled:
        return []

    scope = str(config.get("발송범위", "각급학교") or "각급학교").strip()
    action_map = config.get("항목") or {}

    if isinstance(action_map, list):
        action_map = {name: True for name in action_map}

    if not isinstance(action_map, dict):
        action_map = {}

    header = "   ".join(SCHOOL_ACTION_COLUMNS)
    marks = "   ".join("○" if action_map.get(col) else " " for col in SCHOOL_ACTION_COLUMNS)

    return [
        "",
        f"본 문서는 {scope}에(까지) 발송합니다.",
        header,
        marks,
    ]


# ─────────────────────────────────────────────────────────────
# HWPX XML 생성
# ─────────────────────────────────────────────────────────────

def _extract_secpr_colpr() -> tuple[str, str]:
    """기존 템플릿에서 secPr와 colPr를 가져오고 표준 여백을 적용한다."""
    template = GONMUN_TEMPLATE if GONMUN_TEMPLATE.exists() else SECTION_XML

    if not template.exists():
        raise FileNotFoundError(f"section0.xml 템플릿을 찾을 수 없습니다: {template}")

    x = template.read_text(encoding="utf-8")

    secpr_match = re.search(r"<hp:secPr.*?</hp:secPr>", x, re.DOTALL)
    if not secpr_match:
        raise ValueError(f"템플릿에서 hp:secPr를 찾을 수 없습니다: {template}")

    secpr = secpr_match.group(0)

    # A4 기본 여백 예시:
    # 좌우 20mm(5669), 위 20mm(5668), 아래 15mm(4252)
    secpr = re.sub(
        r'(<hp:margin header="\d+" footer="\d+" gutter="\d+" )left="\d+" right="\d+"',
        r'\g<1>left="5669" right="5669"',
        secpr,
    )
    secpr = re.sub(
        r'(<hp:margin .*?)top="\d+" bottom="\d+"',
        r'\g<1>top="5668" bottom="4252"',
        secpr,
    )

    ctrl_match = re.search(r"<hp:ctrl>.*?</hp:ctrl>", x, re.DOTALL)
    colpr = ctrl_match.group(0) if ctrl_match else ""

    return secpr, colpr


def _p(parapr: str, runs: list[tuple[str, str]]) -> str:
    """HWPX 문단을 생성한다."""
    pid = next_id()
    body = ""

    for cp, text in runs:
        if text == "":
            body += f'<hp:run charPrIDRef="{cp}"><hp:t/></hp:run>'
        else:
            body += f'<hp:run charPrIDRef="{cp}"><hp:t>{xml_escape(text)}</hp:t></hp:run>'

    return (
        f'<hp:p id="{pid}" paraPrIDRef="{parapr}" styleIDRef="0" '
        f'pageBreak="0" columnBreak="0" merged="0">{body}</hp:p>'
    )


def _empty() -> str:
    return _p(PP_BODY, [(CP_BODY, "")])


def _first_para(secpr: str, colpr: str) -> str:
    pid = next_id()

    return (
        f'<hp:p id="{pid}" paraPrIDRef="{PP_BODY}" styleIDRef="0" '
        f'pageBreak="0" columnBreak="0" merged="0">'
        f'<hp:run charPrIDRef="{CP_BODY}">{secpr}{colpr}</hp:run>'
        f"</hp:p>"
    )


def _get(meta: dict[str, Any], key: str) -> str:
    return normalize_official_text(str(meta.get(key, "") or ""))


def build_section(meta: dict[str, Any]) -> str:
    """meta(dict)를 경기도교육청 공문서 작성 형식 section0.xml 문자열로 변환한다."""
    secpr, colpr = _extract_secpr_colpr()
    reset_id(1000000000)

    title = build_title(meta)
    body_lines = build_body_lines(meta)
    attachments = ensure_list(meta.get("붙임"))
    use_end = bool(meta.get("끝", True))

    body_lines = append_attachments_and_end(body_lines, attachments, use_end=use_end)
    body_lines.extend(build_school_action_lines(meta))

    P: list[str] = [
        '<?xml version="1.0" encoding="UTF-8" standalone="yes" ?>',
        f"<hs:sec {NS_DECL}>",
        _first_para(secpr, colpr),
    ]

    # ── 두문 ──
    if _get(meta, "기관명"):
        P.append(_p(PP_CENTER, [(CP_ORG, _get(meta, "기관명"))]))
        P.append(_empty())

    P.append(_p(PP_BODY, [(CP_LABEL, "수신  "), (CP_BODY, _get(meta, "수신"))]))

    via = _get(meta, "경유")
    P.append(_p(PP_BODY, [(CP_BODY, f"(경유)  {via}" if via else "(경유)")]))
    P.append(_p(PP_BODY, [(CP_LABEL, "제목  "), (CP_BODY, title)]))
    P.append(_empty())

    # ── 본문 ──
    for line in body_lines:
        if line == "":
            P.append(_empty())
        else:
            P.append(_p(PP_BODY, [(CP_BODY, line)]))

    # ── 결문 ──
    sender = _get(meta, "발신명의")
    if sender:
        P.append(_empty())
        P.append(_p(PP_CENTER, [(CP_SENDER, sender)]))

    has_footer = any(_get(meta, k) for k in [
        "기안자", "검토자", "결재권자", "협조자",
        "시행", "접수", "우편번호", "주소", "홈페이지",
        "전화", "전송", "이메일", "공개구분",
    ])

    if has_footer:
        P.append(_empty())
        P.append(_p(PP_FOOT, [(CP_FOOT, SEP)]))

        sign = (
            f"기안자 {_get(meta, '기안자')}      "
            f"검토자 {_get(meta, '검토자')}      "
            f"결재권자 {_get(meta, '결재권자')}"
        )
        P.append(_p(PP_FOOT, [(CP_FOOT, sign)]))

        if _get(meta, "협조자"):
            P.append(_p(PP_FOOT, [(CP_FOOT, f"협조자 {_get(meta, '협조자')}")]))

        def _foot_line(cells: list[tuple[str, str]], sep: str) -> str:
            """값이 있는 칸만 '라벨 값' 형태로 이어 붙인다. 빈 칸은 생략한다."""
            parts = [
                (f"{label} {value}" if label else value)
                for label, value in cells
                if value
            ]
            return sep.join(parts)

        시행접수 = _foot_line(
            [("시행", _get(meta, "시행")), ("접수", _get(meta, "접수"))],
            "        ",
        )
        if 시행접수:
            P.append(_p(PP_FOOT, [(CP_FOOT, 시행접수)]))

        주소줄 = _foot_line(
            [("우", _get(meta, "우편번호")), ("", _get(meta, "주소")), ("", _get(meta, "홈페이지"))],
            "      /  ",
        )
        if 주소줄:
            P.append(_p(PP_FOOT, [(CP_FOOT, 주소줄)]))

        연락줄 = _foot_line(
            [
                ("전화", _get(meta, "전화")),
                ("전송", _get(meta, "전송")),
                ("", _get(meta, "이메일")),
                ("", _get(meta, "공개구분")),
            ],
            "      /  ",
        )
        if 연락줄:
            P.append(_p(PP_FOOT, [(CP_FOOT, 연락줄)]))

    P.append("</hs:sec>")
    return "\n".join(P)


# ─────────────────────────────────────────────────────────────
# HWPX 패키징
# ─────────────────────────────────────────────────────────────

def set_prvtext(path: Path) -> None:
    """Preview/PrvText.txt를 실제 본문 텍스트로 채운다."""
    with zipfile.ZipFile(path) as z:
        sec = z.read("Contents/section0.xml").decode("utf-8")

    texts = re.findall(r"<hp:t>(.*?)</hp:t>", sec, re.DOTALL)
    body = "\n".join(html.unescape(t) for t in texts if t.strip())

    tmp = str(path) + ".prv"

    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        wrote = False

        for item in zin.infolist():
            data = zin.read(item.filename)

            if item.filename == "Preview/PrvText.txt":
                data = body.encode("utf-8")
                wrote = True

            if item.filename == "mimetype":
                zout.writestr(item, data, compress_type=zipfile.ZIP_STORED)
            else:
                zout.writestr(item, data)

        if not wrote:
            zout.writestr("Preview/PrvText.txt", body.encode("utf-8"))

    os.replace(tmp, str(path))


def generate(meta: dict[str, Any], output: str | Path) -> Path:
    """경기도교육청 공문서 작성 형식 HWPX 파일을 생성한다."""
    output = Path(output)
    section_xml = build_section(meta)

    tmp_sec = output.with_suffix(".section.tmp.xml")
    tmp_sec.write_text(section_xml, encoding="utf-8")

    subprocess.run(
        [
            sys.executable,
            str(SKILL_DIR / "scripts/build_hwpx.py"),
            "--header",
            str(HEADER_XML),
            "--section",
            str(tmp_sec),
            "--title",
            build_title(meta) or "기안문",
            "--output",
            str(output),
        ],
        check=True,
    )

    subprocess.run(
        [
            sys.executable,
            str(SKILL_DIR / "scripts/fix_namespaces.py"),
            str(output),
        ],
        check=True,
    )

    set_prvtext(output)
    tmp_sec.unlink(missing_ok=True)

    return output


def emit_template() -> None:
    """플레이스홀더 템플릿 section0.xml을 생성한다."""
    placeholder = {field: "{{%s}}" % field for field in FIELDS}

    placeholder.update({
        "관련": ["{{관련문서}}"],
        "본문": ["{{본문}}"],
        "항목": [
            {
                "text": "{{항목1}}",
                "children": [
                    {"text": "{{항목1-1}}"},
                    {"text": "{{항목1-2}}"},
                ],
            }
        ],
        "붙임": ["{{붙임파일}} 1부."],
        "끝": True,
        "학교실행표시": {
            "사용": True,
            "발송범위": "{{발송범위}}",
            "항목": {
                "제출": True,
                "출장": False,
                "자료집계": False,
                "자체계획수립": False,
                "위원회심의": False,
                "교육과정반영": False,
                "자체연수": False,
                "의견조사": False,
            },
        },
    })

    SECTION_XML.parent.mkdir(parents=True, exist_ok=True)
    SECTION_XML.write_text(build_section(placeholder), encoding="utf-8")
    print("WROTE", SECTION_XML)


# ─────────────────────────────────────────────────────────────
# CLI
# ─────────────────────────────────────────────────────────────

def main() -> None:
    parser = argparse.ArgumentParser(
        description="경기도교육청 공문서 작성 형식 기반 HWPX 생성기"
    )

    parser.add_argument(
        "--input",
        help="공문서 JSON 입력 파일",
    )

    parser.add_argument(
        "--output",
        default="기안문.hwpx",
        help="출력 .hwpx 경로",
    )

    parser.add_argument(
        "--emit-template",
        action="store_true",
        help="플레이스홀더 템플릿 section0.xml 생성",
    )

    args = parser.parse_args()

    if args.emit_template:
        emit_template()
        return

    if not args.input:
        parser.error("--input이 필요합니다. 예: --input gonmun.json --output 기안문.hwpx")

    meta = json.loads(Path(args.input).read_text(encoding="utf-8"))
    out = generate(meta, args.output)

    print("WROTE", out)


if __name__ == "__main__":
    main()