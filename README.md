# tk-painpoint-fission

**TikTok / 短视频单痛点五维裂变与 6 视角拍摄切角 Agent Skill**

围绕 **单一核心高转化母痛点（或核心痒点/爽点）**，结合 **5 大内容切角维度 × 6 大显性拍摄视角 × 3 阶段漏斗**，按真实评论与素材证据水位动态输出不重样拍摄切角与双语钩子，配套 **「无新证据即停机」** 机制彻底杜绝同义词换皮与虚构编造。

---

## 核心能力 / Features

- **母痛点四层解剖与启发式选优**：通过表层困扰 → 场景触发 → 深层根因 → 付费动因及 5 项权重评分锁定最值得深打的唯一母痛点，划清同题/跑题边界。
- **按证据水位动态弹性区间 +「无新证据即停机」**：
  - 单视频小样本（有效评 `<30` 条）：**8–10 条**（含 10 写法基准 `4获客/3建信/3转化`）
  - 单视频中样本（总评 `50–150` 条）：**12–15 条**
  - 单视频富样本（总评 `>150` 条）：**15–20 条**
  - 多视频单品总库（3–5 条视频去重汇总）：**25–35 条**
  - 放量矩阵模式（切角 × 多视角正交叠加）：**40–60+ 条**（绝不虚构新痛点，耗尽真实信号立即停机）
- **显性化 6 大标准拍摄视角**：强制在第 5 列前缀 **`【拍摄视角：<视角名>】`**，直接指导摄影师机位拍法并保持 5 列表结构与飞书/看板向下兼容：
  - `不露脸POV` / `真人口播反转` / `双物对比实测` / `评论翻牌答疑` / `场景沉浸跟拍` / `微距拆解实测`
- **五大正交裂变维度**：`人群阶段` / `真实场景` / `常见误区`（错诊·错做·错序·错判）/ `方法策略` / `案例复盘`（缺实证须标 `【待补实拍素材】`）。
- **内置 Python 校验器**：`scripts/validate_fission_output.py` 支持 `--tier small|medium|rich|product-bank|auto`，自动检查 5 维度覆盖、6 大拍摄视角标签、漏斗比例、重复钩子与跨境违禁词。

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
    │   ├── five-dimensions-and-dedup.md
    │   └── output-templates-and-examples.md
    └── scripts/
        └── validate_fission_output.py
```

---

## 快速安装 / Installation

```bash
git clone https://github.com/<your-username>/tk-painpoint-fission.git
cp -r tk-painpoint-fission/tk-painpoint-fission ~/.agents/skills/
```

或者直接下载 `dist/tk-painpoint-fission.skill` 归档包在支持 Skill 的桌面端导入。

---

## 使用示例 / Quick Usage

### 1. 对 AI 助手直接说：

> 使用 `tk-painpoint-fission`，先盘点我提供的产品评论与素材里的真实独立信号数量，锁定唯一母痛点并按证据水位生成 5 维裂变表，第 5 列标注 6 大标准拍摄视角，耗尽真实信号即停机。

### 2. 本地校验输出（支持证据档位参数）：

```bash
python3 tk-painpoint-fission/scripts/validate_fission_output.py --tier auto --input fission_output.md
# 或按实际样本明确指定：--tier small | medium | rich | product-bank
```

---

## 方法论灵感致谢 & 开源协议

- 选题裂变结构受「单一母痛点五维裂变」内容策划思路启发，经独立原创重构为面向跨境/国内短视频实拍团队的证据动态化、视角显性化、可编程校验的成熟 Skill。
- License: [MIT License](LICENSE)
