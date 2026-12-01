#!/usr/bin/env python3
"""
Deterministic validator for tk-painpoint-fission outputs.
Supports evidence-tiered dynamic counts (8-35+), enforces stop-on-exhaustion
discipline, verifies 6 explicit shooting perspectives in Column 5,
5-dimension coverage, elastic acquisition/trust/conversion funnel balance,
zero-fabrication markers, and near-duplicate hook detection.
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
SIX_PERSPECTIVES = (
    "不露脸POV",
    "真人口播反转",
    "双物对比实测",
    "评论翻牌答疑",
    "场景沉浸跟拍",
    "微距拆解实测",
)

TIER_RANGES = {
    "small": (8, 10),
    "medium": (12, 15),
    "rich": (15, 20),
    "product-bank": (25, 35),
    "auto": (8, 60),
}


def normalize_hook(text: str) -> str:
    return re.sub(r"[\W_]+", "", text.lower())


def validate_fission_text(
    text: str,
    tier: str = "auto",
    expect_count: int = 0,
    require_perspectives: bool = True,
) -> dict:
    """Validate structured pain-point fission markdown table."""
    errors = []
    warnings = []
    cleaned = (text or "").strip()

    if not cleaned:
        return {
            "ok": False,
            "tier": tier,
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

    row_count = len(data_rows)
    if expect_count > 0:
        if row_count != expect_count:
            errors.append(f"期望 {expect_count} 条裂变切角行，实际解析到 {row_count} 条")
    elif tier in TIER_RANGES:
        lo, hi = TIER_RANGES[tier]
        if not (lo <= row_count <= hi):
            errors.append(
                f"档位 '{tier}' 建议产出 {lo}–{hi} 条真实切角（含停机线），实际为 {row_count} 条"
            )

    dim_counts = {d: 0 for d in FIVE_DIMENSIONS}
    stage_counts = {s: 0 for s in VALID_STAGES}
    perspective_counts = {p: 0 for p in SIX_PERSPECTIVES}
    missing_perspective_rows = []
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

        # Check explicit shooting perspective tag in column 5
        matched_persp = next(
            (p for p in SIX_PERSPECTIVES if f"【拍摄视角：{p}】" in col_shoot or f"【拍摄视角:{p}】" in col_shoot),
            None,
        )
        if matched_persp:
            perspective_counts[matched_persp] += 1
        else:
            missing_perspective_rows.append(idx)

        norm = normalize_hook(col_hook)
        if norm and norm in seen_hooks:
            errors.append(f"第 {idx} 行与第 {seen_hooks[norm]} 行切入角度完全重复")
        elif norm:
            seen_hooks[norm] = idx

    missing_dims = [d for d, cnt in dim_counts.items() if cnt == 0]
    if missing_dims:
        errors.append(f"缺少覆盖维度: {', '.join(missing_dims)}")

    if require_perspectives and missing_perspective_rows:
        errors.append(
            f"第 {', '.join(map(str, missing_perspective_rows))} 行第5列缺少标准视角前缀 `【拍摄视角：<6大视角之一>】`"
        )
    used_perspectives = [p for p, c in perspective_counts.items() if c > 0]
    if require_perspectives and row_count >= 8 and len(used_perspectives) < 3:
        warnings.append(
            f"当前仅覆盖 {len(used_perspectives)} 种拍摄视角（{', '.join(used_perspectives)}），建议至少混搭 3 种以上避免成片单调"
        )

    # Funnel balance check
    if row_count == 10 and expect_count in (0, 10):
        if (
            stage_counts["获客"] != 4
            or stage_counts["建信"] != 3
            or stage_counts["转化"] != 3
        ):
            errors.append(
                f"10写法基准漏斗配比须为 4获客 / 3建信 / 3转化，当前为 "
                f"{stage_counts['获客']}获客 / {stage_counts['建信']}建信 / {stage_counts['转化']}转化"
            )
    elif row_count > 0:
        for st_name in VALID_STAGES:
            if stage_counts[st_name] == 0:
                errors.append(f"漏斗阶段缺少 '{st_name}' 覆盖（须覆盖获客/建信/转化三阶段）")
        acq_ratio = stage_counts["获客"] / row_count
        if not (0.28 <= acq_ratio <= 0.58):
            warnings.append(
                f"获客占比 {acq_ratio:.0%} 偏离建议区间（约 35%–50%），可检查前3秒拉新分配"
            )

    # Zero-fabrication audit on case review rows
    case_rows = [ln for ln in data_rows if "案例复盘" in ln]
    if case_rows and not any("【待补" in r or "@" in r for r in case_rows):
        warnings.append("案例复盘行既未引用 @真实账号 证据也未标注【待补实拍素材】，请核实零编造红线")

    return {
        "ok": len(errors) == 0,
        "tier": tier,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "row_count": row_count,
            "dimensions": dim_counts,
            "stages": stage_counts,
            "perspectives": {p: c for p, c in perspective_counts.items() if c > 0},
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate tk-painpoint-fission output.")
    parser.add_argument("--input", "-i", default="-", help="Markdown file path or '-' for stdin")
    parser.add_argument(
        "--tier",
        choices=["auto", "small", "medium", "rich", "product-bank", "custom"],
        default="auto",
        help="Evidence tier: small(8-10), medium(12-15), rich(15-20), product-bank(25-35), auto(8-60)",
    )
    parser.add_argument(
        "--expect-count",
        type=int,
        default=0,
        help="Exact expected row count (0 uses tier range bounds)",
    )
    parser.add_argument(
        "--no-require-perspectives",
        action="store_true",
        help="Allow legacy outputs without 【拍摄视角：...】 prefixes",
    )
    args = parser.parse_args()

    if args.input == "-":
        raw = sys.stdin.read()
    else:
        raw = Path(args.input).read_text(encoding="utf-8")

    result = validate_fission_text(
        raw,
        tier=args.tier,
        expect_count=args.expect_count,
        require_perspectives=not args.no_require_perspectives,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    sys.exit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
