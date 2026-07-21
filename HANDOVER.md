# HANDOVER — GPT Skills 套件开发交接

面向后续开发者：本套件的架构、进度、验证方式与路线图。用户使用说明见 [`README.md`](README.md)。

---

## 1. 项目概览

**目标**：把 GPT (General Particle Tracer) 的使用能力封装成 Claude Code skills，让 Claude 能端到端驱动 GPT（写 deck → 运行 → 分析 → 扫描/寻优），并把 6 份 OCR 手册蒸馏成随技能走的精炼参考。

**方法**：实现前先做了一轮 20 问 grilling 锁定全部关键决策（结论见 §3；完整方案见计划文件 `~/.claude/plans/gpt-skills-uv-venv-python-scripts-20-20-stateful-sketch.md`）。

**现状**：v1 全部建成并通过验证（§4、§5）。可直接使用；扩展项见 §7。

---

## 2. 架构

### 2.1 技能套件（1 入口 + 6 聚焦 + 共享参考）

```
gpt (模型可调用, 唯一常驻 description)      ← 携带 GPT 触发词，编排全流程
├── reference/  11 张速查表                 ← 共享，渐进披露(按需 Read)；含 bem.md / csr.md
├── templates/  起点 deck                    ← 共享
├── CONTEXT.md  词汇表(domain-modeling)      ← 共享
└─➤ 指向 6 个聚焦技能:
    gpt-input / gpt-run / gpt-analyze / gpt-scan / gpt-csr / gpt-bem  (均 disable-model-invocation)
```

**调用模型取舍**（遵循 `writing-great-skills`）：只有入口 `gpt` 用 model-invocation，携带 GPT 触发词，是**唯一常驻 context 的 description**（控制 context load）；4 个聚焦技能设 `disable-model-invocation: true`，用户可直接 `/gpt-run`，入口技能在驱动时用 markdown 相对路径 pointer 指向它们的 `SKILL.md`。若日后要让 Claude 自主直达某聚焦技能，把该技能的 frontmatter 改为可调用即可。

### 2.2 三条贯穿原则

1. **不封装 GPT**（ADR-0001）：技能做 preflight 检查（`gpt`/`gdfa`/`mr` 在 PATH、`GPTLICENSE` 已设、easygdf 可导入），未配好则**指导用户配置**，配好则直接命令行调用。只有 `.gdf` 分析出图是 Python。
2. **执行层服从用户**：`gpt-run`/`gpt-scan` 写死运行护栏——低粒子数**冒烟自动**，大粒子数/空间电荷/长追踪/扫描寻优等**大运行先征询**。
3. **可移植**：技能自带全部参考/模板/运行时脚本；产物 `.in`/`.gdf`/图写到**调用工作区**的 `sims/<name>/`（相对 CWD）。因此从项目级 `.claude/skills/` 整套复制到全局 `~/.claude/skills/` 即可用。

### 2.3 数据流

```
deck.in --[gpt]--> out.gdf --[easygdf | gdfa]--> numpy/统计 --[matplotlib]--> PNG
                         \--[mr]--> scan.gdf --[gdfa group_by=param]--> 曲线
                         \--[gdfsolve + .sol]--> 最优解
```

`gpt_stats.py` 的统计定义与 `gdfa` 对齐（发射度 `sqrt(⟨x²⟩⟨GBx²⟩−⟨x·GBx⟩²)`，Courant-Snyder 用 `x'=Bx/Bz`），并经金标准回归验证（§5）。

---

## 3. 关键设计决策（20 问结论）

| 决策 | 结论 |
|---|---|
| 核心任务 / 角色 | 全流程闭环；能力层完整、执行层服从用户 |
| 受众 / 形态 | 束流专家优先 + 新手扩展缝；技能套件 + 共享参考 |
| 存放 / 手册 | 先项目级 → 后全局；速查表(蒸馏) + `full.md` 兜底 |
| 读 GDF / Python | easygdf 为主(经 gdf2a 校验)、gdf2a 兜底；venv = Python 3.12 |
| 编排 / 定位 / license | 不封装 + preflight；依赖 PATH；`GPTLICENSE` 环境变量 |
| v1 物理 / 调参 | 核心+分布+空间电荷+gdfa+Aberrations；MR + gdfsolve |
| 产物 / 运行 / 校验 | 调用工作区 `sims/<name>/`；冒烟自动、大运行先问；跑前先冒烟 |
| 交付 | 起点模板库；标准诊断图；CONTEXT.md 词汇表；tutorial 做金标准 |

决策依据见 `docs/adr/0001-no-wrapper-env-dependency-preflight.md` 与计划文件。

---

## 4. 开发进度

| 阶段 | 内容 | 状态 |
|---|---|---|
| Phase 0 | `.venv` 重建到 3.12 + 依赖；easygdf↔gdf2a 校验闸 | ✅ 完成 |
| Phase 1 | 9 张 `reference/` 速查表 + `CONTEXT.md` 词汇表 | ✅ 完成 |
| Phase 2 | 5 个模板（从 `tutorial/` 提炼）+ 金标准回归脚本 | ✅ 完成 |
| Phase 3 | 运行时脚本 `gpt_read/stats/plot` + 5 个 `SKILL.md` | ✅ 完成 |
| Phase 4 | ADR-0001 + 端到端联调 | ✅ 完成 |
| Phase 5（扩展） | CSR (`gpt-csr`) + BEM (`gpt-bem`) 技能/参考/模板 + 验证 | ✅ 完成 |

环境实况：Python 3.12.12；easygdf 2.1.1 / numpy 2.5.1 / scipy 1.18.0 / matplotlib 3.11.0。GPT 3.55（BEM/GPU），`gpt`/`gdfa`/`mr` 在 PATH，`GPTLICENSE` 已设。

---

## 5. 验证与测试

两道校验闸在 `scripts/`，随时可复跑：

```bash
# ① 读取器：easygdf 与官方 gdf2a 数值一致
uv run python scripts/check_easygdf_vs_gdf2a.py
#   → 8100 行 × 8 列，最大相对差 5e-10，PASS

# ② 金标准：gpt_stats 复现 gdfa 全部 prog
uv run python scripts/run_golden.py
#   → 12 prog(stdx/avgG/nemixrms/CSbetax…) 全部 ok，PASS
```

- `scripts/golden_deck.in` 是金标准专用 deck（有限发射度，让 Courant-Snyder 非奇异）。
- 5 个模板均已实跑通过（含 photoinjector 空间电荷、MR 扫描出聚焦曲线、gdfsolve 收敛到束腰）。
- **CSR**：`csr_chicane` 单弯冒烟——束团过弯后 mean `dG < 0`（相干辐射能损），`csr1d` 元素验证通过（全 DESY 基准需 MPI）。
- **BEM**：`bem_sphere` 全流程 `BEMdraw→BEMmesh→BEMsolve→BEMcharges`——导入的轴上场 `fEz` 对比解析 `V·R/z²` 误差 <0.9%，`Vbem` 对比 `V·R/z` 一致。
- 端到端：deck→冒烟→full→出图，产物落在 `sims/<name>/`（已验证相对 CWD、可移植）。
- preflight 负路径：去掉 `GPTLICENSE` 后 `gpt` 报 "No valid GPT license"，证明检查有效。

> 注：改动 `gpt_stats.py` 或参考中的定义后，**必须复跑 `run_golden.py`**。

---

## 6. 文件地图

```
.claude/skills/gpt/SKILL.md              入口 + preflight + 护栏 + pipeline 导航
.claude/skills/gpt/CONTEXT.md            词汇表
.claude/skills/gpt/reference/*.md        elements/distributions/spacecharge/output/
                                         analysis-gdfa/coordinates-units/aberrations/
                                         scan-optimize/cli/csr/bem
.claude/skills/gpt/templates/*           solenoid/quadscan(+scan.mr)/photoinjector/
                                         accel/gdfsolve_waist(+waist.sol)/README/
                                         csr_chicane/bem_sphere.geom(+bem_import.in)
.claude/skills/gpt-input/SKILL.md        写 deck（步骤 + 静态自检）
.claude/skills/gpt-run/SKILL.md          preflight → 冒烟 → full（护栏）
.claude/skills/gpt-analyze/SKILL.md      读+统计+出图
.claude/skills/gpt-analyze/scripts/      gpt_read.py / gpt_stats.py / gpt_plot.py
.claude/skills/gpt-scan/SKILL.md         MR + gdfsolve
.claude/skills/gpt-csr/SKILL.md          CSR (csr1d) — chicane/压缩器能损
.claude/skills/gpt-bem/SKILL.md          BEM 全流程（几何→网格→求解→导入）

scripts/check_easygdf_vs_gdf2a.py        校验闸①
scripts/run_golden.py + golden_deck.in   校验闸②
docs/adr/0001-*.md                       不封装决策
<手册> GPT-BEM/ GPT-CSR/ Aberrations/ ProgRef/ UserManual-part1/2/  (full.md = 长尾兜底)
```

---

## 7. 路线图

**本轮已完成扩展**：**CSR**（`gpt-csr`）与 **BEM**（`gpt-bem`）已实现为独立聚焦技能，含参考、模板并端到端验证（§5）。

剩余按优先级：

1. **全局提升**：项目级用稳后，将 `.claude/skills/gpt*` 整套复制到 `~/.claude/skills/`（技能已可移植，直接复制即可）。
2. **`gdfmgo` 多目标优化**：`gpt-scan` 内现留桩；补 NSGA/Pareto 前沿工作流。
3. **新手解释层**：`reference/` 预留接口，加束流物理讲解（发射度、Twiss、空间电荷直觉）而不重构专家层。
4. **纵向发射度 `nemizrms`（eV·s）**：`gpt_stats.py` 目前实现横向发射度 + CS；纵向发射度定义/单位需谨慎，补入后扩金标准 prog 列表。
5. **BEM/CSR 深化**：BEM 目前验证到最小球面例；可补真实 Einzel 透镜端到端 + 像差分析。CSR 全 DESY 基准需 MPI/集群，本地仅验证物理（能损）。

---

## 8. 开发工作流 / 如何扩展

- **加一条元素/prog 到参考**：编辑对应 `reference/*.md`；如涉及 `gpt_stats` 计算，同步更新脚本并**复跑 `run_golden.py`**。
- **加一个模板**：放入 `gpt/templates/`，用 `if(!defined(x)) x=… ;` 保证可独立运行，然后实跑 `gpt -o /tmp/x.gdf 模板` 确认通过，并在 `templates/README.md` 登记。
- **加一个进阶技能（如 `gpt-bem`）**：新建 `.claude/skills/gpt-bem/SKILL.md`（`disable-model-invocation: true`），在入口 `gpt/SKILL.md` 的"Scope"段加一句 pointer；参考素材从对应 `full.md` 定点检索后蒸馏进 `gpt/reference/`。
- **改分析定义**：`gpt_stats.py` 的统计必须与 `gdfa` 对齐——改后 `run_golden.py` 必须仍 PASS。
- Python 一律走 `uv run`（`.venv` 是 3.12，勿用系统/conda 环境；运行时会有 `VIRTUAL_ENV` 不匹配的 warning，可忽略）。

---

## 9. 已知陷阱与经验（血泪）

1. **MR + 混合输出会塌缩到 t=0**：deck 若同时有 `snapshot`/`tout` 和 `screen`，`gdfa <param> stdx` 会对每个扫描值取**首个子组(t=0)**，得到初始束而非目标处。→ 扫描"某处随参数变化的量"要用 **screen-only** deck。已写进 `reference/scan-optimize.md` 与 `quadscan.in`。
2. **零发射度使 Courant-Snyder 奇异**：无初始横向动量的 deck（如 tutorial `Quads/quads.in`）经薄透镜后 x 与 x' 完全相关，几何发射度→0，CS 发散——`gdfa` 会丢弃这些组。金标准因此改用有限发射度的 `golden_deck.in`。核心统计（stdx/emittance/avgG）在两种 deck 上都吻合。
3. **金标准要按坐标对齐**：`gdfa` 丢弃失败的组（如上），所以比对 `gpt_stats` vs `gdfa` 必须按 `time`/`position` 坐标对齐，不能按下标。
4. **Python 3.14 → 3.12**：初始 `.venv` 是 3.14.2，为规避科学栈轮子缺口降到 3.12。
5. **easygdf 无 `__version__`**：用 `pip show easygdf` 查版本；导入本身正常。
6. **`gdf2a -w 16` 约 10 位有效数字**：不是完整 double，故读取器比对容差取 rtol=1e-7 足矣。
7. **手册是 OCR**：公式/符号偶有乱码；所有命令签名都对照过示例 deck 交叉验证。长尾内容回退 `full.md` 或安装目录 `UserManual.pdf`/`ProgRef.pdf`/`GPT-BEM.pdf`。
