# tk-painpoint-fission (v2.0)

**跨类目、跨平台通用单痛点三维裂变与拍摄架构 Agent Skill（6 驱 × 7 载 × 6 锤）**

围绕 **单一核心高转化母痛点（或核心痒点/爽点）**，将 **「为什么买（6 大购买驱动轴）」**、**「用什么壳子拍（7 大内容载体：6 视频 + 1 图文）」** 与 **「塞什么狠镜头（6 类视觉锤）」** 彻底正交解耦；完整保留 **「证据水位动态上限 + 无新证据即停机」** 与 **「双语原文引用 `【[N赞]:英文...;中文...】`」**，彻底杜绝同义词换皮、概念打架、虚构编造与“有角度不会拍”。

---

## v2.0 核心升级点 / What's New in v2.0

1. **真正正交的 6 驱 × 7 载 × 6 锤（全 4 字通用命名，零类目/零平台绑定）**：
   - **6 大购买驱动轴（Conversion Drivers）**——基于 Sheth-Newman-Gross 消费价值理论、Bain 30 价值元素、JTBD 4 推拉力、Eugene Schwartz 5 级认知与 Meta Andromeda PDA：
     - `痛点直击` (`Pain Push`)
     - `人群场景` (`Persona Context`)
     - `机制效果` (`Mechanism Pull`)
     - `新奇反差` (`Epistemic Novelty`)
     - `情绪向往` (`Desire & Identity`)
     - `信任促单` (`Proof & Conversion`)
   - **7 大内容载体（Content Formats · 6 视频 + 1 图文）**——融合千川投放载体、TikTok Creative Codes 与美区 BTS 信任模型：
     - 🟢 `产品展演` (`Visual Demo`) · 🟢 `情景实操` (`Faceless POV`) · 🟢 `评图拆解` (`QA Breakdown`)
     - 🟡 `真人口播` (`Talking Head`) · 🟡 `实景幕后` (`Behind-the-Scenes`) · 🟠 `剧情访谈` (`Skit & Interview`)
     - 🟢 `图文轮播` (`Photo Carousel`)
   - **6 类视觉锤（Visual Hooks）**——基于 Daniel Kahneman 系统 1 视觉显著性与 McQuarrie 视觉修辞分类：
     - `痛点特写` (`Pain Close-up`) · `对比实测` (`Side-by-Side`) · `极限拆测` (`Stress Teardown`)
     - `质感堆叠` (`Texture & Scale`) · `反常奇观` (`Visual Anomaly`) · `情绪吸睛` (`Face & Social Signal`)
2. **第 5 列双标签锁定**：强制前缀 **`【载体：<7载之一>｜视觉锤：<6锤之一>】`**，保持 5 列表结构向下兼容飞书多维表格与看板。
3. **证据水位动态上限 +「无新证据即停机」**：
   - 单视频小样本（有效评 `<30` 条）：**8–10 条**（含 10 写法基准 `4获客/3建信/3转化`）
   - 单视频中样本（总评 `50–150` 条）：**12–15 条**
   - 单视频富样本（总评 `>150` 条）：**15–20 条**
   - 多视频单品总库（3–5 条视频去重汇总）：**25–35 条**
   - 放量矩阵模式（切角 × 载体/视觉锤正交叠加）：**40–60+ 条**（耗尽真实信号立即停机）
4. **双语原文引用与去账号脱敏规范**：分析列正文省略 `@账号` 句柄，凡引用真实评价或原片口播统一标为 **`【[N赞]:英文原文;中文翻译】`** 或 **`【[原片口播]:英文原文;中文翻译】`**。
5. **内置 v2.0 Python 校验器**：`scripts/validate_fission_output.py` 自动检查 6 驱覆盖、7 载 × 6 锤标签、双语引文格式、无 `@账号` 泄露、漏斗比例、重复钩子与跨境违禁词（支持 `--legacy` 兼容 v1.x）。

---

## 目录结构 / Repository Layout

```text
tk-painpoint-fission/
├── README.md
├── LICENSE
├── .gitignore
├── dist/
│   └── tk-painpoint-fission.skill
└── tk-painpoint-fission/
    ├── SKILL.md
    ├── agents/
    │   └── openai.yaml
    ├── references/
    │   ├── mother-painpoint-rubric.md
    │   ├── six-drivers-formats-hooks-and-dedup.md
    │   └── output-templates-and-examples.md
    └── scripts/
        └── validate_fission_output.py
```

---

## 快速安装 / Installation

```bash
git clone https://github.com/lx36998/tk-painpoint-fission.git
cp -r tk-painpoint-fission/tk-painpoint-fission ~/.agents/skills/
```

或者直接下载 `dist/tk-painpoint-fission.skill` 归档包在支持 Skill 的桌面端导入。

---

## 使用示例 / Quick Usage

### 1. 对 AI 助手直接说：

> 使用 `tk-painpoint-fission`，先盘点产品评论与素材里的真实独立信号数量，锁定唯一母痛点（引用原文用 `【[N赞]:英文;中文】` 并省略 `@账号`），按证据水位围绕 6 大购买驱动轴生成 5 列表，第 5 列前缀 `【载体：<7载之一>｜视觉锤：<6锤之一>】`，耗尽真实信号即停机。

### 2. 本地校验输出（支持证据档位与兼容模式）：

```bash
python3 tk-painpoint-fission/scripts/validate_fission_output.py --tier auto --input fission_output.md
# 可选参数：--tier small | medium | rich | product-bank | --legacy
```

---

## 方法论与开源协议

- 融合消费价值理论（Sheth-Newman-Gross）、Bain 30 Value Elements、JTBD 4 Forces、Eugene Schwartz 5 级认知、Meta Andromeda PDA 创意多样性及 Kahneman 系统 1 视觉神经科学重构。
- License: [MIT License](LICENSE)
