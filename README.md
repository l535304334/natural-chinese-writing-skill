# 自然中文写作与修订 (`natural-chinese-writing`)

一套跨场景的中文自然写作与修订 Agent Skill。它不靠禁用词黑名单，也不以“降低 AI 率”为目标，而是针对**具体的写作毛病**下手：空泛开场、空壳动词、凑数排比、无依据拔高、端水逃避判断、礼貌溢价、角色千人一面。

核心判断标准只有一条：**这段话有没有达成这次写作的目的。** 通知要让人知道下一步，论证要让人看懂依据，教程要让人顺利做出来，故事要让人相信人物会这样做。

## 它能做什么

| 能力 | 说明 |
|---|---|
| **四类任务** | 从材料起草、按范围局部修订、只给修改意见（诊断）、学习本人样文偏好 |
| **七类文体** | 学术与研究材料、技术文档与项目报告、工作邮件与日常消息、观点与科普、个人随笔与经验分享、小说对白与故事、演讲与口播稿（含混合文体） |
| **十大病灶治理** | 针对动作名词化、三件套强迫症、八股戴帽、欧化长定语、端水判断、情绪标签、常识垫场、无分母伪精确、礼貌溢价、句式匀速与强行拔高 |
| **带“别改”边界** | 每条规则都写清何时使用、怎么改、何时别改——原句已经准确自然时直接保留，不凑工作量 |

### 看一个简短对照（虚构示例）

- **改前**：“随着线上协作的普及，团队对导出功能进行了全面优化，不仅显著提升了系统稳定性，而且有效增强了用户体验，更为后续发展奠定了基础。本次迭代将单次导出上限由 1 万条改为 5 万条。综上所述，未来可期。”
- **改后**：“本次更新把单次导出上限从 1 万条提到了 5 万条。”（其余“稳定性/体验提升”因原材料未提供依据，已移除；如需保留，请补对应数据。）

---

## 怎么下载并用上（直接把下面指令发给你的 AI）

### 方式一：发给支持终端或联网的 AI 编程助手

适用工具：Antigravity、Codex、Claude Code、Cursor 等支持 Agent Skills 的工具。

**1. 安装到用户级全局目录（跨项目可用）**——复制下面整段发给你的 AI：

```text
请帮我下载并安装这个中文写作 Skill：
仓库地址：https://github.com/l535304334/natural-chinese-writing-skill

请按下面步骤安全操作：
1. 先确认我当前使用的 AI 工具对应的用户级 Skills 目录（常见如 ~/.agents/skills/ 或 ~/.claude/skills/）。
2. 检查目标目录下是否已经存在同名文件夹 natural-chinese-writing；如果已存在，先停下来问我如何处理，不要直接覆盖。
3. 在不改动其他文件的前提下，克隆仓库或下载内容，将完整的 Skill 目录放到 <用户级Skills目录>/natural-chinese-writing/。
4. 完成后检查 SKILL.md、agents/openai.yaml、references/ 是否齐全，并告诉我绝对路径；如果需要新建对话或重启才能生效，顺便提醒我。
```

**2. 只安装到当前项目（不碰全局目录）**——复制下面整段发给你的 AI：

```text
请把 https://github.com/l535304334/natural-chinese-writing-skill 下载到当前项目的 .agents/skills/natural-chinese-writing/ 目录。
动手前先检查该路径是否已存在；如果已存在就停下来告诉我，不要覆盖。放好后核对 SKILL.md 和 references/ 里的相对链接是否完整，不要修改项目里的其他文件。
```

**常见平台 Skill 目录对照**（先核对工具当前版本，不自动安装或覆盖已有技能）：

| 使用范围 | 安装后应看到的入口路径 |
|---|---|
| 通用用户级（Antigravity / Codex 等，macOS/Linux） | `~/.agents/skills/natural-chinese-writing/SKILL.md` |
| 通用用户级（Windows） | `%USERPROFILE%\.agents\skills\natural-chinese-writing\SKILL.md` |
| Claude Code 用户级 | `~/.claude/skills/natural-chinese-writing/SKILL.md` |
| 仅当前项目 | `<项目根目录>/.agents/skills/natural-chinese-writing/SKILL.md` |

安装说明以 [Agent Skills 规范](https://agentskills.io/specification)、[Codex 官方技能文档](https://developers.openai.com/codex/skills)、[Antigravity 官方技能文档](https://antigravity.google/docs/skills/) 及对应宿主版本为准。Antigravity 也有产品自身的个人目录 `~/.gemini/config/skills/`；不保证其他宿主自动发现路径相同。

如果你更习惯手动用命令行下载：

```bash
git clone https://github.com/l535304334/natural-chinese-writing-skill.git ~/.agents/skills/natural-chinese-writing
```

*(Windows PowerShell 可把目标路径换成 `$env:USERPROFILE\.agents\skills\natural-chinese-writing`)*

### 方式二：不想安装，让联网 AI 临时照着用

```text
请先读取 https://raw.githubusercontent.com/l535304334/natural-chinese-writing-skill/main/SKILL.md（如有需要再读同仓库 references/ 下的对应文件），然后严格按里面的规则帮我处理下面这段文字：
【在这里粘贴你的材料或原稿，并说明写给谁、要正文还是只要意见】
```

### 方式三：普通网页对话 AI（无需安装、无需联网读仓库）

把仓库里的 [prompts/daily-writing-prompt.md](prompts/daily-writing-prompt.md) 复制到 ChatGPT、Gemini、Claude 网页版、DeepSeek、Kimi 等对话框开头即可。也可以直接复制下方精简版：

```text
请按以下规则帮我起草、修改或评价中文内容：
1. 先认清谁在对谁说、双方关系、写作目的、渠道和不能改动的内容。能确定就直接判断，不展示分析表格；缺关键事实或承诺时再简短追问。
2. 消除具体的 AI 味儿毛病：删掉换题也成立的开场与常识垫场；去掉“进行/实现/赋能”等空壳动词，还原成具体动作和可核对结果；不强凑三件套排比；拆开超长定语；不端水逃避判断；不写无依据拔高和鸡汤结尾。
3. 保真且最小改动：留住准确的原句，只改真正影响理解、语气或准确度的地方；原句够好直接保留。严守数字、时间、引文、否定、限定词（若、仅、可能、分别、拟）和承诺强度，不编造理由、经历、产品细节、道歉或未授权的约定。
4. 有样文时学节奏、礼貌层级和边界感，不照抄原词，不把克制书面改热成熟络口语。
5. 按要求交付：只要意见就按轻重定位问题、不越界给整段改写稿；不鉴定作者身份，不以 AI 检测分数为目标。直接引文、受访者原话、代码、路径及内部标点逐字保留。需要作者独立完成的论文、作业只做论证诊断、可选表达和已有原稿语言反馈，不代写可直接提交的正文，不伪造数据、文献或引文。
```

---

## 日常怎么使唤它（示例）

- **起草**：“把‘原定周四交付，接口联调未完成，周三下午给出新的时间评估’分别写成同事群消息、给客户的邮件和项目周报。”
- **只修语病**：“这句只改语病，别扩写：‘测试集仅用于评价最终方案。’”
- **只要意见**：“帮我看看这段周报哪里太口语化，按轻重列出位置和理由，别直接改稿。”
- **学你的风格**：“这是我平常写的两段回复：[样文]。按我的语气帮我婉拒今晚的聚餐，别编理由，也别替我承诺下次再约。”
- **小说与对白**：“把这句‘你还来吗？’放进刚吵完架的两个人对话里，留点停顿和潜台词，别让角色讲道理。”

---

## 边界与红线

- **不用于**纯数据排序、格式转换、代码编写等非写作任务。
- **不凭文风鉴定作者身份**。
- **不以 AI 检测分数或规避检测为优化目标**，也不承诺降低检测率。
- **不通过故意造错、打乱标点、堆砌口语或生造个人经历来伪装“人味”**。
- 要求作者独立完成的学术任务不代写，不伪造事实、引用、文献与数据；仅提供诊断、可选表达和原稿语言反馈。直接引文、代码及确需保留的原话逐字保留。

---

## 目录结构

| 路径 | 内容 |
|---|---|
| [SKILL.md](SKILL.md) | 入口规则：适用范围、触发边界、四类任务、五步工作法、核心取舍表 |
| [agents/openai.yaml](agents/openai.yaml) | Skill 选择器显示名与简短描述 |
| [references/genres.md](references/genres.md) | 七类常见文体的目标、做法、别改边界与混合文体原则 |
| [references/anti-ai-craft.md](references/anti-ai-craft.md) | 十类高频中文 AI 味儿病灶对照、改法与三个自检手艺 |
| [references/cases.md](references/cases.md) | 保留的学术取舍案例与跨场景独立虚构示例 |
| [references/validation.md](references/validation.md) | 结构校验、隔离调用演练与修订记录（含未验证项说明） |
| [prompts/daily-writing-prompt.md](prompts/daily-writing-prompt.md) | 免安装日常写作前置指令完整版 |
| [tests/test_skill_contract.py](tests/test_skill_contract.py) | 本地结构、便携规则一致性和合成验收例的可重复检查 |
| [tests/synthetic-evals.json](tests/synthetic-evals.json) | 8道独立虚构压力题、评分锚点、示范与反例，可用来做将来的独立模型演练 |
| [LICENSE](LICENSE) | MIT 开源协议 |

## 验证状态

已完成本地结构/编码/相对链接校验与独立只读子代理的三轮隔离调用演练（触发边界、跨场景任务、未见迁移题及回归复测），详情见 [references/validation.md](references/validation.md)。不同平台（Antigravity / Codex / Claude Code 等）的原生自动发现与卡片展示需在对应环境安装后自行实测。

本地复查不需要安装额外包或调用模型：

```shell
python -B tests/test_skill_contract.py
```

该脚本验证结构、明确边界和8个原创示范/反例的确定性评分锚点，不证明任何模型实际会按规则写作。真实模型输出须另行独立评分，不能把示范当作实测。

## 许可

本项目采用 [MIT License](LICENSE)。
