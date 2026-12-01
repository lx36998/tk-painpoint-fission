---
name: tk-painpoint-fission
description: Transforms a single high-converting customer pain point, itch, or core product value into evidence-backed short-video angles paired with 6 explicit shooting perspectives (faceless POV, talking-head reversal, side-by-side comparison test, comment reply QA, immersive scenario follow-shot, macro teardown) across 5 dimensions and acquisition/trust/conversion funnels. Automatically scales output volume by real review-evidence density (8-20 angles per single video, 25-35 across multi-video product banks, or 40-60+ matrix combinations) with a strict stop-on-exhaustion guard to prevent synonym padding and fabrication.
license: MIT
---

# TK 单痛点五维裂变与拍摄切角引擎（证据动态档 + 6 大显性拍摄视角）

围绕 **单一核心高转化母痛点（或核心痒点/爽点）**，结合 **5 大内容切角维度 × 6 大显性拍摄视角 × 3 阶段漏斗**，按真实评论与素材证据水位动态扩充可拍切角，彻底告别“硬凑 100 条注水换皮”与“有角度不会拍”。

---

## 一、核心原则（全流程强制遵守）

1. **一题打透，绝不跑题**：所有切角必须围绕同一个核心母痛点与同一精准买单人群。
2. **证据水位定上限 +「无新证据即停机」**：严禁为凑数把同一观点同义换词或凭空虚构场景；每新增 1 条切角，必须绑定前文未复用过的真实 `@账号`/评论信号或可拍物理细节（或显式标 `【待补实拍素材】`）。一旦真实信号耗尽立即停机并注明原因。
3. **拍摄视角显性化**：第 5 列必须强制前缀 `【拍摄视角：<6大标准视角之一>】`，让摄影师拿到表就能决定机位、景别与是否出镜，同时 100% 向下兼容飞书多维表格与看板 5 列表头。
4. **合规红线**：全输出严禁医疗治疗或绝对化承诺词（`cure / treat / heal / miracle / best / painfree / deforming / 100%` 及 `#fyp / #viral`）。

---

## 二、渐进式资料加载指南

- 需要评估筛选唯一母痛点（四层解剖 + 五维评分 + 同题边界）时，读取 `references/mother-painpoint-rubric.md`。
- 需要查看 **证据水位动态档位表**、**无新证据即停机清单**、**6 大标准拍摄视角词典**、5 维拆解与 4 条去重红线时，读取 `references/five-dimensions-and-dedup.md`。
- 需要查看 **飞书/看板兼容 5 列表模板**、**多视角矩阵扩量模板**、**单条扩写 6 段拍摄大纲** 与跨品类示范时，读取 `references/output-templates-and-examples.md`。

---

## 三、档位与模式路由

1. **单视频证据动态模式（默认·单爆款拆解 / 飞书表 / 实时看板）**：
   - 小样本（有效评 `<30` 条）：**8–10 条**；
   - 中样本（有效评 `30–100` 条）：**12–15 条**；
   - 富样本（有效评 `>100` 条）：**15–20 条**；
   - 若用户明确指定 `10写法` 且证据充足，可输出基准 `10 条`（4 获客 / 3 建信 / 3 转化）。
2. **跨视频单品母痛点总库模式**：汇总 3–5 条同品类竞品视频真实 VOC 时，去重整合出 **25–35 条**（每维 5–7 条）。
3. **内容切角 × 拍摄视角矩阵扩展模式**：仅当用户明确要求排期放量时，在已验证真实切角基础上正交切换 `2–3` 种拍摄视角，产出 **40–60+ 条** 绝不虚构新痛点的分镜变体。
4. **单条展开拍片脚本模式**：指定任意编号，展开为 6 段分镜脚本并附上实拍素材核对清单。

---

## 四、标准 5 步执行流

### Step 1｜锚定母痛点与证据水位盘点
优先基于实采评论与口播统计**独立真实信号条数**（不同顾虑/人群/争议/场景总数），按 `references/mother-painpoint-rubric.md` 锁定唯一母痛点并写出：
`【锁定核心母痛点/核心爆点】<【谁】在【什么场景】遭遇【什么阻碍/渴望】，导致【什么结果】难以实现>（依据：<@账号+点赞数 / 实测来源>）`

### Step 2｜划定同题边界、档位上限与停机线
写明 `【同题边界与配比】`，说明本次归入的证据水位档位（如 `单视频富样本·实采信号 16 条 → 输出 16 条，40%/35%/25% 漏斗分布，无新证据即停机`）。

### Step 3｜5 维度 + 6 视角协同生成
按顺序展开 `人群阶段` → `真实场景` → `常见误区` → `方法策略` → `案例复盘`，5 个维度全部覆盖；每条必须绑定真实信号或标 `【待补实拍素材】`，并在第 5 列严格以 `【拍摄视角：<6大视角之一>】` 开头给出机位拍法（同一批输出至少包含 3 种以上不同拍摄视角）。

### Step 4｜语义去重与停机审查
对照 `references/five-dimensions-and-dedup.md` 逐行核对：若新增两条共享同一子场景与相同动作建议，立即删重并检查是否已达真实信号尽头。

### Step 5｜确定性脚本校验
交付前运行确定性校验脚本：

```bash
python3 scripts/validate_fission_output.py --tier auto --input path/to/fission_output.md
```

可按需指定 `--tier small|medium|rich|product-bank` 或 `--expect-count <N>`。确认退出码为 `0` 后再交付。
