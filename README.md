# tk-painpoint-fission

**TikTok / 短视频单痛点五维裂变与拍摄切角 Agent Skill**

围绕 **单一核心高转化母痛点（或核心痒点/爽点）**，从 **人群阶段 / 真实场景 / 常见误区 / 方法策略 / 案例复盘** 五个互不重叠的维度与 **获客 / 建信 / 转化** 三阶段漏斗，系统裂变 **10 至 100 种语义绝不重复的拍摄切角与双语开场钩子**，告别换近义词凑数与虚构假案例。

---

## 核心能力 / Features

- **母痛点四层解剖与启发式选优**：用表层困扰 → 场景触发 → 深层根因 → 付费动因配合 5 项权重评分锁定最值得深打的唯一母痛点，并划清同题/跑题边界。
- **五大正交裂变维度**：
  - `人群阶段`（同一买单客群的不同认知/使用阶梯）
  - `真实场景`（具体可拍时空瞬间与动作冲突）
  - `常见误区`（错诊 / 错做 / 错序 / 错判四类反常识纠偏）
  - `方法策略`（低门槛自查动作与规格抉择口诀）
  - `案例复盘`（真实评论/对比实证驱动，无素材显式标 `【待补实拍素材】` 零编造）
- **三档灵活性 + 严格漏斗配比**：
  - 默认 **10 写法模式**（5 维 × 2 条，严格 `4 获客 / 3 建信 / 3 转化`，直接兼容飞书多维表格与看板）
  - 可按需扩展 **25 / 50 / 100 条** 选题矩阵库
  - 支持任选一条编号直接展开 6 段可执行拍摄脚本
- **内置 Python 校验器**：`scripts/validate_fission_output.py` 自动核验 5 维度覆盖度、漏斗比例、重复切角与跨境医疗违禁词。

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

或者直接使用 `dist/tk-painpoint-fission.skill` 归档包在桌面客户端导入。

---

## 使用示例 / Quick Usage

### 1. 对 AI 助手直接说：

> 使用 `tk-painpoint-fission`，围绕我这款产品（或刚刚拆解出的核心 VOC 痛点）先锁定唯一母痛点与同题边界，再用 5 维裂变给出 10 种不重样的拍摄切角（按 4 获客 / 3 建信 / 3 转化输出 5 列表）。

### 2. 本地校验输出结构与配比：

```bash
python3 tk-painpoint-fission/scripts/validate_fission_output.py --input fission_output.md
```

---

## 方法论灵感致谢 & 开源协议

- 选题裂变结构受「单一母痛点五维裂变」内容策划思路启发，经独立原创重构为面向跨境/国内短视频实拍团队的多档位工程化 Skill（含可编程语义去重、漏斗校验与飞书看板兼容格式）。
- License: [MIT License](LICENSE)
