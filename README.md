# 多邻国自动化 Skill · duolingo-automation

> 给 AI Agent 用的多邻国（Duolingo）操作规则：在 macOS「iPhone 镜像」里看屏幕、量坐标、点卡片，按固定策略走完一个单元。

![license: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![platform: macOS](https://img.shields.io/badge/platform-macOS-111111.svg)
![harness: DeepSeek Harness](https://img.shields.io/badge/DeepSeek%20Harness-0.3.0--rc.5-blue.svg)

这是一个 **Agent Skill**（`SKILL.md`）加几个可选的 OCR 小工具，不是多邻国外挂，也不调用任何多邻国账号接口。
它写在多轮真实操作之后：记录「哪类题要跳过、哪个节点优先、每道题怎么重新量坐标、哪些按钮绝对不能点」。

## 这是什么

- 一份给 AI Agent 读的 `SKILL.md`：包含答题策略、点击规则、安全禁区、执行检查表。
- 3 张「千万别点」的图标参照图。
- 6 个 macOS 辅助脚本：Swift Vision OCR、裁剪放大后再 OCR、绿色按钮中心定位、通用亮色 CTA 中心定位、词牌/选项卡 bbox 检测。
- 一份带环境和结果的验证记录：[docs/VERIFICATION.md](docs/VERIFICATION.md)。

技能的操作对象是 **macOS 自带的 iPhone 镜像（iPhone Mirroring）**：Agent 通过 CUA 取窗口截图、用像素脚本/OCR 量坐标、再用窗口级点击操作多邻国。
它不需要多邻国 API，也不需要登录凭据；登录状态来自你已经在 iPhone 上打开的 App。

## 配套的 Agent 与 DSH 插件

这套 skill 不是独立程序，实际执行要靠 **DeepSeek Harness（DSH）桌面版** 的 Agent 能力。验证时用的是这套组合：

| 组成 | 验证过的配置 |
| --- | --- |
| Agent Harness | DeepSeek Harness 桌面版 0.3.0-rc.5 |
| Agent 预设 | **PTC**（持久 PTC，id `ptc`）；在 DSH「设置 → Agent 预设」中选择 |
| 模型 | DeepSeek-V4.1-Flash-1214 |
| DSH 插件 | DSH 内置 **自动电脑操作**（Computer use / CUA）：`@deepseek-ai/dsh-cua` + macOS provider `@deepseek-ai/dsh-cua-macos` |
| 配套 Skill | DSH 内置 `computer-use` + 本仓库的 `duolingo-automation` |
| 系统权限 | macOS「辅助功能」+「屏幕录制」；第一次控制「iPhone 镜像」时给应用授权 |

在 DSH 里把内置的 **自动电脑操作** 插件打开，Agent 预设选 **PTC**；不需要另外安装第三方插件或 MCP。Chat 预设不提供 CUA，不能用。

## 当前验证情况（使用环境）

**截至 2027-01-01：在 macOS + iPhone 镜像 + DeepSeek Harness 的组合上已实测跑通。**
2026-12-13 开始尝试，2026-12-15 首次完整完成一单元，最后一次验证是 2027-01-01。

### 使用环境

| 项目 | 当时的值 |
| --- | --- |
| 验证时间 | 2026-12-13 ～ 2027-01-01（Asia/Shanghai） |
| 电脑 | MacBook Pro（Mac17,13），Apple M5 Pro，24 GB 内存，arm64 |
| 操作系统 | macOS 27.3（26C62） |
| 手机连接 | macOS 自带 iPhone 镜像，iPhone Mirroring.app 2.2 |
| Agent / Harness | DeepSeek Harness 桌面版 0.3.0-rc.5 |
| Agent 预设 | PTC（`ptc`，持久 PTC） |
| 模型 | DeepSeek-V4.1-Flash-1214 |
| DSH 插件 | 内置「自动电脑操作」（Computer use / CUA）：`@deepseek-ai/dsh-cua` + `@deepseek-ai/dsh-cua-macos` |
| 配套 Skill | `computer-use` + 本仓库 `duolingo-automation` |
| OCR | macOS Vision（Swift 6.4.4），本地 `zh-Hans` + `en-US` 识别 |
| 多邻国界面 | 简体中文，iPhone 镜像窗口 |
| 截图 / 窗口 | 实测 804×1772 px / 402×886 pt，另有 812×1788 px / 406×894 pt、716×1580 px / 358×790 pt；尺寸会变，必须从每次截图现取 |

### 实测结果

- ✅ **16 次**明确的「单元 / 传奇挑战完成」结算：**15 次英语 + 1 次日语**。
- ✅ 完整闭环：选高亮节点 → 开始课程 → 逐题作答 → 跳过听力/口语 → 结算 → 领取奖励 → 回到学习路径。
- ✅ 验证过「晋升传奇 + xx 经验」、最新单元里外框不一样的高亮节点、听力/口语题的「现在不做…」按钮、「输入答案」翻译、下划线填空、绿色按钮中心像素定位。
- ✅ 多次拿到 100% 正确率并触发传奇结算（不保证每次）。
- ✅ 2027-01-01 继续验证：完成「描述衣物细节」单元（传奇等级 6/6 + 小故事收尾 →「单元完成！」），英语分数 21.1、连胜 318；新增 find_tokens.py / ctacenter.py 解决目测坐标与按钮变色问题（详见 [docs/RETROSPECTIVE-2027-01-01.md](docs/RETROSPECTIVE-2027-01-01.md)）。
- ⚠️ 中途也有失败或被手动接管的尝试（窗口被舞台管理器缩小、窗口进程不可用等），未计入成功。

### 没有验证

- Windows、Linux、Android、多邻国网页版；
- 其他 Agent Harness、其他 Agent 预设 / 插件组合、其他模型、其他界面语言；
- 其他 iPhone / Mac / 显示器 / 窗口尺寸；
- 长时间无人值守；多邻国改版后的新文案、新版式、新题型。

> 完整逐条记录（含 16 条的时间、单元和分数）见 [docs/VERIFICATION.md](docs/VERIFICATION.md)。
> 听力题和口语题是按设计**永远跳过**的，不是没验证，也不是要猜答案。

## 仓库结构

```text
duolingo-automation/
├── SKILL.md                 # Agent 主文件（DSH 自动发现）
├── README.md
├── LICENSE
├── assets/                  # 3 张禁区图标示意
│   ├── close-icon.png
│   ├── forbidden-mirroring-buttons.png
│   └── share-icon.png
├── scripts/                 # 可选：OCR / 裁剪 / 按钮定位 / 词牌检测
│   ├── README.md
│   ├── ocr.sh
│   ├── ocr.swift
│   ├── crop_ocr.py
│   ├── btncenter.py
│   ├── ctacenter.py
│   └── find_tokens.py
└── docs/
    ├── RULES.md             # 完整中文规则原文
    ├── VERIFICATION.md      # 环境与验证记录
    └── RETROSPECTIVE-2027-01-01.md  # 2027-01-01 错误复盘与提速
```

## 安装

### 给 DeepSeek Harness 用（本 skill 验证过的组合）

用户级安装（所有项目可见）：

```bash
git clone https://github.com/gugugu-b/duolingo-automation.git \
  ~/.dsh/skills/duolingo-automation
```

项目级安装（只在当前项目可见）：

```bash
mkdir -p .dsh/skills
git clone https://github.com/gugugu-b/duolingo-automation.git \
  .dsh/skills/duolingo-automation
```

DSH 会从 `.dsh/skills/<name>/SKILL.md` 发现 skill（本次验证版本为 0.3.0-rc.5）。**目录名保持 `duolingo-automation`**，和 `SKILL.md` frontmatter 里的 `name` 一致。

已经有一份 skill，只想覆盖本地这一份的话，把整个目录 `cp -R` 到上面的位置即可。

### 在 DeepSeek Harness 里启用配套插件

1. 在 DSH「设置 → Agent 预设」里选 **PTC**（持久 PTC）。
2. 在 DSH 的插件页确认内置的 **自动电脑操作（Computer use）** 已启用，并按提示授予 macOS「辅助功能」「屏幕录制」权限。
3. 第一次控制「iPhone 镜像」时，在 DSH 的授权卡片里允许该应用。
4. DSH 内置的 `computer-use` 与本仓库的 `duolingo-automation` 都要在会话中可见（本 skill 要求调用 CUA 前先读 `computer-use`）。

> 这套组合不需要额外的第三方插件或 MCP。

### 可选依赖（跑辅助脚本才需要）

- macOS + Xcode Command Line Tools（`swift`，给 Vision OCR 用）：`xcode-select --install`
- Python 3 + Pillow（`crop_ocr.py` / `btncenter.py` 用）：`python3 -m pip install pillow`
- 要操作多邻国本身，还需要：iPhone 已与 Mac 配对并打开 iPhone 镜像；DSH 的「自动电脑操作」插件已启用并完成授权（见上）。

## 使用方式

在已经加载到 skill 的会话里直接说：

> 用 duolingo-automation 帮我完成一单元多邻国。

也可以只问规则：

> 多邻国听力题 / 口语题怎么处理？

Agent 会先读 `SKILL.md`，然后按它：判题型 → 选章节 → 进入路径 → 每道题重新截图 / OCR → 点击 → 立刻确认。

辅助脚本（在仓库根目录执行）：

```bash
./scripts/ocr.sh shot.png                         # 文字 [x,y WxH]
python3 scripts/crop_ocr.py shot.png 0 1200 800 1500 1.5 crop.png
./scripts/ocr.sh crop.png
python3 scripts/btncenter.py shot.png              # CENTER x y
python3 scripts/ctacenter.py shot.png              # 通用亮色 CTA 中心
python3 scripts/find_tokens.py shot.png            # 词牌/选项卡中心
```

更详细的脚本说明见 [scripts/README.md](scripts/README.md)。

## 规则速览

1. **听力 / 口语一律跳过**：先找界面上的「现在不做听力题」「现在不做口语题」按钮；没有就跳过或结束本轮。不猜、不录音。
   例外：「翻译单词」等翻译题即使有麦克风，只要底部有「输入答案」，就点它改用键盘作答。
2. **选章节优先「晋升传奇 / 传奇等级」**：出现「晋升传奇 + xx 经验」或金色「传奇等级 + xx 经验」开始按钮就选它。
3. **最新单元选外框不一样的节点**：外圈有高亮光环（可能还有浅蓝色小箭头）；看外框不看图标（可能是奖杯、星星、耳机、书本）；选中后先总结该节点特征再开始；6/6 后若还有小故事节点，继续做完直到「单元完成！」。
4. **点卡片中心**；作答完优先点「检查」「继续」「冲啊」「领取经验」这类正向按钮。
5. **别碰禁区**：课程/答题界面不点「分享」「退出」、分享图标、左上角 ✕；误入「分享英语分数」页只点该页自己的 ✕ 返回；不点 iPhone 镜像右上角的「主屏幕」「App 切换器」，不退出多邻国。
6. **每道题都重新量**：用最新截图 + `scripts/find_tokens.py` / `scripts/ctacenter.py` 取 bbox 中心再点；不靠目测，点后立刻确认，没反应就重测，不要重复盲点同一位置。动画停稳后再量；窗口移动后要重新 `getWindow` 取新句柄。
7. 只用 CUA 的**窗口级**点击，不用系统级全局点击脚本；`dispatched: true` 不等于点中。
8. OCR 用 macOS Vision（`scripts/ocr.sh`，带自己的 module cache 路径）；不要用 JXA；截图用新文件名并核对 md5。
9. 「完成翻译」填空：先点中下划线空白，再用 **app 级** `typeText`（`win.typeText` 不支持）；按钮用 `scripts/ctacenter.py` 找像素中心（绿色按钮也可用 `btncenter.py`）。
10. 点「开始」后看到流光 / 旋转动画就是正在加载：只等不重点，别点空白；等最多约 90 秒再重新量。

完整规则（含执行检查表、OCR 沙箱坑）见 [SKILL.md](SKILL.md)，更完整的中文规则原文见 [docs/RULES.md](docs/RULES.md)。

## 已知限制与说明

- **非官方**：与 Duolingo 没有任何关联，未获官方授权。
- 自动操作可能违反多邻国服务条款，存在账号风险；是否使用、如何承担后果请自行判断。
- 这是一套操作策略，不是「全题型 OCR 答题器」：听力 / 口语按设计跳过，翻译题优先键盘输入。
- UI 文案、课程结构、窗口尺寸都会变；规则里写的数值都来自当时实测，使用前以当前截图为准。
- 仓库不包含任何账号、cookies 或原始操作截图，只保留了 3 张图标示意。
- 验证仅限上表这一套环境；其他平台、设备、模型与界面语言没有验证过。

## 贡献

欢迎提 Issue / PR：补充新题型、更新新版 UI 文案、修脚本，或者报告「这个规则已过时」。
提交截图前请先打码：头像、用户名、设备名、好友列表、私信、账号信息都不要露出。

## License

[MIT](LICENSE) © 2026 [咕咕咕 (@gugugu-b)](https://github.com/gugugu-b) · 版本变更见 [CHANGELOG.md](CHANGELOG.md)
