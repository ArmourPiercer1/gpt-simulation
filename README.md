# GPT 粒子追踪仿真 — Claude Code Skills 套件

一套 **Claude Code skills**，让 Claude 端到端地协助你使用 **GPT (General Particle Tracer)** 做带电粒子束流动力学仿真：编写 `.in` 输入 deck → 运行 `gpt` → 读 `.gdf` 分析出图 → MR 参数扫描 / `gdfsolve` 寻优。

技能内容从工作区内的 6 份 GPT 官方手册（OCR 成 `*/full.md`）蒸馏而来，并已在本机 GPT 3.55 上实测验证。

---

## 功能

| 技能 | 调用方式 | 功能 |
|---|---|---|
| **`gpt`** | 自动（模型可调用） | 入口/编排：全流程导航 + 环境自检(preflight) + 运行护栏；携带全部速查表、模板、词汇表 |
| **`gpt-input`** | `/gpt-input` | 编写/修改 `.in` deck：粒子分布、元素、空间电荷、输出触发，收尾静态自检 |
| **`gpt-run`** | `/gpt-run` | 安全运行：preflight → 低粒子数冒烟(自动) → 大运行(先征询) → 产物入 `sims/<name>/` |
| **`gpt-analyze`** | `/gpt-analyze` | 读 `.gdf`（easygdf）→ 束流参数(对齐 `gdfa`) → 标准诊断图（包络/发射度/能量/相空间） |
| **`gpt-scan`** | `/gpt-scan` | MR 参数扫描 + `gdfsolve` 单目标寻优 |
| **`gpt-csr`** | `/gpt-csr` | 相干同步辐射：`csr1d` 处理 chicane/压缩器中束团能损 |
| **`gpt-bem`** | `/gpt-bem` | 边界元法：`BEMdraw`→`BEMmesh`→`BEMsolve`→`BEMcharges` 导入真实电极静场 |

覆盖范围：核心追踪、初始分布、空间电荷、`gdfa` 分析、像差分析（`aberrations`）、MR 扫描、`gdfsolve`；**CSR**（`gpt-csr`）与 **BEM**（`gpt-bem`）已实现为独立技能。`gdfmgo` 多目标优化仍为扩展缝（见 `HANDOVER.md`）。

---

## 运行依赖

1. **GPT (General Particle Tracer)** —— 已安装且在 PATH 上。本机为 3.55（BEM/GPU 版），装在 `C:\Program Files\General Particle Tracer\`。技能**不封装** GPT，直接命令行调用 `gpt` / `gdfa` / `mr`。
2. **`GPTLICENSE`** —— 命令行运行 `gpt` 必需的 license 号，存在**环境变量**里。（技能永不打印其值。）
3. **Python 环境（仅用于分析/出图）** —— `uv` 管理的 `.venv`，**Python 3.12**，依赖：`easygdf`、`numpy`、`matplotlib`、`scipy`。GPT 运行本身不需要 Python。

---

## 安装与配置

### 1. 让 GPT 可执行文件上 PATH

把安装目录的 `bin\` 加入 PATH：

```powershell
# 一次性检查
gpt -H        # 打印用法即表示 OK；报 "command not found" 则需加 PATH
```

如未在 PATH：将 `C:\Program Files\General Particle Tracer\bin` 加入系统/用户 PATH。

### 2. 设置 GPTLICENSE

```powershell
# 检查是否已设（只看有没有，不显示值）
if ($env:GPTLICENSE) { "GPTLICENSE 已设置" } else { "未设置" }
```

如未设：`setx GPTLICENSE <你的license号>`（然后重开终端）。

### 3. Python 分析环境（uv）

在**要跑分析的工作区**里：

```bash
uv venv --python 3.12
uv add easygdf numpy matplotlib scipy
uv run python -c "import easygdf, numpy, matplotlib"   # 验证
```

> 说明：`gpt`/`gdfa`/`mr` 路径与 `GPTLICENSE` 都走环境变量，脚本里不硬编码任何路径——换机器只需照上面配好环境即可。

---

## 快速上手

最简单的方式是让 Claude 驱动整条流水线（入口技能 `gpt` 会自动介入 GPT 相关请求）；也可手动逐阶段调用：

```
/gpt-input     # 从 templates/ 选一个起点 deck 改成你的算例
/gpt-run       # 先冒烟验证，再正式运行，产物落在 sims/<name>/
/gpt-analyze   # 出 envelope/emittance/energy/phasespace 图
/gpt-scan      # （可选）扫参数或用 gdfsolve 寻优
```

命令行手动跑（技能内部也是这么调的）：

```bash
gpt   -o sims/demo/out.gdf sims/demo/deck.in          # 追踪
gdfa  -o std.gdf sims/demo/out.gdf time stdx nemixrms # 统计
uv run python .claude/skills/gpt-analyze/scripts/gpt_plot.py sims/demo/out.gdf sims/demo/plots
```

### 起点模板（`.claude/skills/gpt/templates/`）

| 模板 | 装置 | 演示 |
|---|---|---|
| `solenoid.in` | 2 MeV 束 + 螺线管 | 磁聚焦、`snapshot`+`screen` |
| `quadscan.in` + `scan.mr` | 四极双合透镜 | 可扫变量 + MR 能量扫描 |
| `photoinjector.in` | 光阴极 100 pC | `settdist` 发射、空间电荷、`erect` 枪场 |
| `accel.in` | 均匀场静电加速 | `erect`、能量增益 |
| `gdfsolve_waist.in` + `waist.sol` | 四极双合透镜 | `gdfsolve` 求根定束腰（`CSalphax=0`） |

---

## 目录结构

```
.claude/skills/
├── gpt/                    入口技能（模型可调用）
│   ├── SKILL.md
│   ├── CONTEXT.md          领域词汇表
│   ├── reference/          9 张命令速查表
│   └── templates/          起点 deck + scan.mr + waist.sol
├── gpt-input/SKILL.md      写 deck
├── gpt-run/SKILL.md        运行（护栏：冒烟自动、大运行先问）
├── gpt-analyze/            分析出图
│   ├── SKILL.md
│   └── scripts/            gpt_read.py / gpt_stats.py / gpt_plot.py（可移植）
└── gpt-scan/SKILL.md       MR 扫描 + gdfsolve

scripts/                    开发用校验脚本（非运行时）
docs/adr/                   架构决策记录
```

---

## 排错（preflight 常见项）

| 症状 | 原因 / 处理 |
|---|---|
| `gpt: command not found` | `bin\` 未在 PATH → 加入后重开终端 |
| `No valid GPT license` | `GPTLICENSE` 未设 → `setx GPTLICENSE …` |
| `ModuleNotFoundError: easygdf` | 分析环境缺依赖 → `uv add easygdf numpy matplotlib scipy` |
| `gdfa` 扫描曲线全是初始值 | MR + 同时有 `snapshot`/`screen` 会塌缩到 t=0 → 扫描用 screen-only deck（见 `reference/scan-optimize.md`） |

更多说明见各技能的 `SKILL.md` 与 `.claude/skills/gpt/reference/`。开发/架构信息见 [`HANDOVER.md`](HANDOVER.md)。
