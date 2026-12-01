---
name: tk-painpoint-fission
description: Transforms a single high-converting customer pain point, itch, or core product value into 10 to 100 non-redundant short-video angles and bilingual TikTok opening hooks across five dimensions (audience stages, real scenarios, common myths, actionable strategies, case reviews) balanced across acquisition, trust-building, and conversion funnels. Use when multiplying content angles from one product, VOC insight, or viral benchmark without repeating synonyms, creating Feishu 5-dim 10-angle breakdown columns, building a 25/50/100 topic bank, or expanding a selected angle into a shootable storyboard.
license: MIT
---

# TK 单痛点五维裂变与拍摄切角引擎

围绕 **单一核心高转化母痛点（或核心痒点/爽点）**，从五个互不重叠的观察切口持续打透同一精准买单人群，彻底解决“换汤不换药凑数量”和“拍完一条就不知道下一条拍什么”的困局。

---

## 一、核心原则（全流程强制遵守）

1. **一题打透，绝不跑题**：所有裂变角度必须服务于同一个核心母痛点与同一精准买单人群，不允许用同义词换皮或滑向无关宽泛热点。
2. **语义去重高于表面字数**：每条必须有独立的“谁 / 哪一秒场景 / 哪个误判 / 哪一步动作 / 哪类实证”；只换数字、称呼或近义词一律判定重复重写。
3. **案例复盘零编造**：输入素材中已提供真实评论、退货或对比数据时直接引用；缺少真实客户案例时必须标注 **`【待补实拍素材】`**，给出采集拍法清单，严禁虚构人物、时间、成交额或效果图。
4. **合规红线**：全输出严禁医疗治疗或绝对化承诺词（`cure / treat / heal / miracle / best / painfree / deforming / 100%` 及 `#fyp / #viral`）。

---

## 二、渐进式资料加载指南

按需读取对应参考文档：

- 需要从多个候选中评估筛选唯一母痛点（四层解剖 + 五维评分 + 同题边界）时，读取 `references/mother-painpoint-rubric.md`。
- 需要查看 5 大维度展开准则、误区 4 子类、语义去重规则与不同档位（10 / 25 / 50 / 100 条）配比表时，读取 `references/five-dimensions-and-dedup.md`。
- 需要查看 **10 写法精华表模板（兼容飞书看板与多维表格）**、**选题库扩展模板**、**单条扩写口播分镜模板** 及跨品类示范时，读取 `references/output-templates-and-examples.md`。

---

## 三、档位与模式路由

- **模式 A｜高密度 10 写法模式（默认·单爆款/看板裂变推荐）**：围绕 1 个母痛点输出 **5 维度 × 每维 2 条 = 10 种不重样拍法**，严格按 **`4 获客 / 3 建信 / 3 转化`** 配比输出 5 列 10 行 Markdown 表，每行自带中英双语前 3 秒钩子、心理卡点与实拍提示。
- **模式 B｜矩阵选题库模式（25 / 50 / 100 条）**：当用户明确要求“裂变 25 / 50 / 100 个选题”或提供完整产品手册时，按 `references/five-dimensions-and-dedup.md` 对应档位配比一次完整输出（不中途截断询问）。
- **模式 C｜单条展开拍片脚本模式**：当用户指定某条编号要求扩写口播大纲或分镜脚本时，结合既有真实素材展开为 6 段可执行脚本并列出仍需补拍的实证清单。

---

## 四、标准 5 步执行流

### Step 1｜锚定精准付费人群与 1 个母痛点
若用户已输入 `tk-voc-consumer-insight` 产出的 VOC 洞察，直接取评论区最高共鸣或最强转化矛盾点；若仅给产品描述，按 `references/mother-painpoint-rubric.md` 做 3 选 1 启发式评分，输出完整母痛点句式：
`【锁定核心母痛点/核心爆点】<【谁】在【什么真实场景】遭遇【什么阻碍/渴望】，导致【什么结果】难以实现>（依据：<账号/点赞/真实调研或标明待验证>）`

### Step 2｜划定同题与跑题边界
写明 `【同题边界与配比】`，说明哪类细分角度可以纳入手册、哪类外延话题必须剔除（例如偏离购买群体或滑向泛生活方式空谈），并锁定本次档位与漏斗比例（如 `5维×2切角=10种不重样写法（4获客 / 3建信 / 3转化）`）。

### Step 3｜五维裂变生成（带转化阶段与中英钩子）
按固定顺序展开五维：`人群阶段` → `真实场景` → `常见误区` → `方法策略` → `案例复盘`。每行必须先构建内部信息原子（目标人/场景瞬间 + 核心冲突 + 独立新判断 + 推动动作），再输出干脆口语化的中英钩子与可拍画面动作。

### Step 4｜语义去重自检
对照 `references/five-dimensions-and-dedup.md` 四项重叠条件逐行检查：若两条内容面向同一子场景且给出相同判断动作，立即合并重写其中一条，确保语义 100% 各自成立（注：正文禁止保留任何禁用词）。

### Step 5｜确定性脚本校验
交付前必须运行自带校验脚本检查母痛点行、边界行、5 列固定表头、5 维度覆盖率、获客/建信/转化比例、违禁词与高频钩子重复提示：

```bash
python3 scripts/validate_fission_output.py --input path/to/fission_output.md
```

确认退出码为 `0` 且无错误项后再交付结果。
