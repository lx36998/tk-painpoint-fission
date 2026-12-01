#!/usr/bin/env python3
"""
Deterministic validator for tk-painpoint-fission outputs.
Verifies mother pain point lock, boundary line, 5-column table header,
5-dimension coverage, acquisition/trust/conversion funnel counts,
banned medical/absolute words, and near-duplicate hook warnings.
"""

import argparse
import json
import re
import sys
from pathlib import Path

BANNED_WORDS_RE = re.compile(
    r"\b(cure|cures|cured|treat|treats|heal|heals|miracle|best|painfree|pain-free|deforming|deform)\b|100%|#fyp|#viral",
    re.IGNORECASE,
)

REQUIRED_HEADER = (
    "| 编号与维度 | 转化阶段 | 裂变切入角度（中英双语开场钩子） | 对应解决的心理卡点 | 实拍切角与素材提示 |"
)

FIVE_DIMENSIONS = ("人群阶段", "真实场景", "常见误区", "方法策略", "案例复盘")
VALID_STAGES = {"获客", "建信", "转化"}


def normalize_hook(text: str) -> str:
    return re.sub(r"[\W_]+", "", text.lower())


def validate_fission_text(text: str, expect_count: int = 10) -> dict:
    """Validate structured pain-point fission markdown table."""
    errors = []
    warnings = []
    cleaned = (text or "").strip()

    if not cleaned:
        return {
            "ok": False,
            "errors": ["输入内容为空"],
            "warnings": [],
        }

    # 1. Banned compliance terms
    banned_hits = sorted({m.group(0) for m in BANNED_WORDS_RE.finditer(cleaned)})
    if banned_hits:
        errors.append(f"命中跨境违禁/医疗绝对化词: {', '.join(banned_hits)}")

    # 2. Required lock lines
    if "【锁定核心母痛点" not in cleaned:
        errors.append("缺少顶部行：【锁定核心母痛点/核心爆点】...")
    if "【同题边界" not in cleaned:
        errors.append("缺少边界说明行：【同题边界与配比】...")

    # 3. Header check
    if REQUIRED_HEADER not in cleaned:
        errors.append(f"未检测到写死 5 列表头: {REQUIRED_HEADER}")

    # 4. Parse rows after separator
    pipe_lines = [ln.strip() for ln in cleaned.splitlines() if ln.strip().startswith("|")]
    data_rows = [
        ln
        for ln in pipe_lines
        if "编号与维度" not in ln and not re.match(r"^\|\s*-{2,}", ln)
    ]

    if expect_count > 0 and len(data_rows) != expect_count:
        errors.append(f"期望 {expect_count} 条裂变切角行，实际解析到 {len(data_rows)} 条")

    dim_counts = {d: 0 for d in FIVE_DIMENSIONS}
    stage_counts = {s: 0 for s in VALID_STAGES}
    seen_hooks = {}

    for idx, row in enumerate(data_rows, 1):
        cells = [c.strip() for c in row.strip("|").split("|")]
        if len(cells) != 5:
            errors.append(f"第 {idx} 行列数不等于 5（当前为 {len(cells)} 列）")
            continue

        col_dim, col_stage, col_hook, col_friction, col_shoot = cells

        matched_dim = next((d for d in FIVE_DIMENSIONS if d in col_dim), None)
        if not matched_dim:
            errors.append(f"第 {idx} 行第1列 '{col_dim}' 未归入五大标准维度")
        else:
            dim_counts[matched_dim] += 1

        if col_stage not in VALID_STAGES:
            errors.append(f"第 {idx} 行转化阶段 '{col_stage}' 非法，仅允许 获客 / 建信 / 转化")
        else:
            stage_counts[col_stage] += 1

        if not col_hook or not col_friction or not col_shoot:
            errors.append(f"第 {idx} 行存在空白单元格")

        norm = normalize_hook(col_hook)
        if norm and norm in seen_hooks:
            errors.append(f"第 {idx} 行与第 {seen_hooks[norm]} 行切入角度完全重复")
        elif norm:
            seen_hooks[norm] = idx

    missing_dims = [d for d, cnt in dim_counts.items() if cnt == 0]
    if missing_dims:
        errors.append(f"缺少覆盖维度: {', '.join(missing_dims)}")

    if expect_count == 10 and (
        stage_counts["获客"] != 4
        or stage_counts["建信"] != 3
        or stage_counts["转化"] != 3
    ):
        errors.append(
            f"10写法漏斗配比须为 4获客 / 3建信 / 3转化，当前为 "
            f"{stage_counts['获客']}获客 / {stage_counts['建信']}建信 / {stage_counts['转化']}转化"
        )

    # Check if case review rows lacking source material properly mark placeholder
    case_rows = [ln for ln in data_rows if "案例复盘" in ln]
    if case_rows and not any("【待补" in r or "@" in r for r in case_rows):
        warnings.append("案例复盘行既未引用 @真实账号 证据也未标注【待补实拍素材】，请核实零编造红线")

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "row_count": len(data_rows),
            "dimensions": dim_counts,
            "stages": stage_counts,
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate tk-painpoint-fission output.")
    parser.add_argument("--input", "-i", default="-", help="Markdown file path or '-' for stdin")
    parser.add_argument("--expect-count", type=int, default=10, help="Expected number of table rows (0 to skip exact count)")
    args = parser.parse_args()

    if args.input == "-":
        raw = sys.stdin.read()
    else:
        raw = Path(args.input).read_text(encoding="utf-8")

    result = validate_fission_text(raw, expect_count=args.expect_count)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
