---
name: duolingo-automation
description: 多邻国（Duolingo）自动化答题规则——遇到听力题、口语题时怎么跳过，选取章节时优先「晋升传奇」，进入路径后优先选最新单元外框不一样的节点并总结其特征，阶段小测与宝箱的完成流程，每道题都用最新截图重新量卡片中心的点击规则，以及禁止点击 iPhone 镜像的「主屏幕」「App 切换器」按钮、不得退出多邻国；另含沙箱下 Swift Vision OCR 的 module cache 配置与截图避坑。当需要自动操作多邻国做题目、刷章节、选课，或询问多邻国听力/口语题如何处理时使用。
whenToUse: 用户要求自动做多邻国题目 / 刷课 / 选章节，或问多邻国听力题、口语题怎么处理时。
---

# 多邻国自动化规则

本 skill 固化多邻国的自动化答题策略。**任何操作多邻国界面的流程都必须先套用下面的规则。**

## 规则一：听力题、口语题一律不做

遇到听力题或口语题，**跳过，不作答、不猜选、不录音**。

### 判断标准

| 类型 | 判断依据（满足任一即算） |
| --- | --- |
| 听力题 | 需听音频才能作答，如「选择听到的词」；界面出现喇叭图标 + 波形 |
| 口语题 | 需开口说话 / 朗读 / 复述；界面出现麦克风图标、录音按钮或波形录音标识 |

### 跳过顺序

1. **优先点界面上的「不做」按钮**：

   | 界面按钮文案 | 作用 |
   | --- | --- |
   | 「现在不做听力题」 | 跳过听力题 |
   | 「现在不做口语题」 | 跳过口语 / 录音 |

2. 没有对应按钮时，直接跳过该题或结束本轮，继续下一题——**不要**尝试作答、猜选或录音。

### 翻译题的「输入答案」选项

「翻译单词」等翻译题即使界面出现麦克风按钮，只要底部有**「输入答案」**，就点「输入答案」改用键盘作答（**不要点麦克风、不录音**），不要当作口语题跳过。

## 规则二：选章节优先「晋升传奇」

进入章节选择界面时：

- 如果出现「晋升传奇」的**开始按钮**，选 **「晋升传奇 + xx 经验」** 那一项（xx 为界面给的经验值档位，看到哪个选哪个）
- 没有该按钮时，按正常章节流程选择

## 规则三：最新单元选「外框不一样」的节点

进入多邻国路径后：

- 优先选**最新单元中外框与周围节点不同**的节点：外圈带高亮光环，可能还有浅蓝色小箭头。
- **看外框，不看图标**：图标可能是奖杯、星星、耳机、书本等，不一定是奖杯。
- 选中后先**总结该节点的特征**（位置、外框/高亮样式、图标、标题、弹窗文案、经验值等），再按节点提示开始。

## 规则四：阶段小测（完成一单元）与宝箱

- 上一节还没学完时，路径上常剩下带**绿色多层外环的花边徽章**节点（中间有数字，如「21」）；点开是**「阶段小测」**弹窗：「看看学过的内容掌握了多少 / 开始 +45 经验」。要完成这一节/单元，就点「开始 +xx 经验」。
- 绿色外环节点不一定是课：本次点开另一个外环节点是「电台：骑自行车的快乐」听力练习，按规则点「现在不做听力题」跳过；跳过/开箱后路径会重排，继续找新出现的高亮节点。
- 「阶段小测」实测流程（2026-12-28）：
  1. 介绍页「小测一下吧！答对 12 题即可通关，继续往下学。」→ 点「继续」。
  2. 逐题作答；答错不会当场锁死，会先继续下一题。达到 12/12 后出现「再来试试刚刚答错的卡片吧~」→「继续」重做错题。
  3. 达标后出现「来点语法收个尾吧！」→「继续」，做语法收尾题（进度会继续累加，如 13/12、14/12）。
  4. 蓝天白云/猫头鹰动画约 5–10 秒，不要以为卡住 → 结算页「你成功提升了你的英语分数！🇺🇸 21」→ 点「领取奖励」（**不要点左侧分享图标**）。
  5. 「至尊宝箱 / 点击开箱！」→ 直接点开 → 动画后出现「你完成了一个单元，赚取了一块碎片！继续加油！」→ 点「领取碎片」→ 拼图说明页点「知道了」→ 回到路径（徽章点亮闪光）。
- **遇到宝箱直接打开**（用户 2026-12-28 指示）：路径上的「打开」气泡、结算里的「至尊宝箱」都直接点开并领取。
- 翻译单词「运动」应填 `exercise`（`sports` 被判错，会在错题回顾中再次出现）。

## 操作规范：点卡片中心，优先点「检查」「继续」

- 选择答案时，点击**卡片中心位置**（不要点边缘）。
- 作答完成后，**优先点击「检查」「继续」「冲啊」「领取经验」这类按钮**；出现结算或推进提示时，同样优先点对应按钮进入下一步。
- **不要点击「分享」「退出」这类按钮**，也不要点击分享图标（方框+向上箭头的绿色图标，见 [share-icon.png](assets/share-icon.png)）或左上角的 ✕ 关闭图标（见 [close-icon.png](assets/close-icon.png)）。
- **不要点击 iPhone 镜像窗口右上角的「主屏幕」（九宫格）和「App 切换器」（叠放手机）按钮，不要退出多邻国**（见 [forbidden-mirroring-buttons.png](assets/forbidden-mirroring-buttons.png)）。答题卡住时也不要靠它们退出或切 App，而是按「点击坐标」一节重新量坐标解决。
- 路径滚动尽量在屏幕右侧空白区域操作，避免误触宝箱/节点。弹出联赛通知（如「XX 进入了钻石锦标赛的决赛！」）时只点**「关闭」**，**不要点「发送恭喜」**。

## 点击坐标：每道题都用最新截图重新量（踩坑）

- **优先用 CUA 虚拟鼠标**：用窗口截图上的像素坐标 `window.click([x, y])` 点击。不要用系统级全局点击脚本（`tap.sh`、`clickx`）；`click()` 返回 `dispatched: true` 也只代表已派发，不代表点中。
- **不要沿用上一题的坐标**：每道题的气泡行数、留白和版式（尤其「新单词」页）会让词卡整体上下移动，y 不是固定值。
  - 例如：`Who is on the boat?` 的词卡文字框在 y≈1281–1326（中心≈1303）；照抄上一题的 y=1245 会偏高约 58px，点在卡片上沿外的空白，看起来像「点不动」。
- 正确流程：取**当前**截图（宽高以 `getScreenshot()` 返回为准；实测 804×1772 对应窗口 402×886 点，像素 = 点 ×2）→ 用 OCR（macOS Vision）或像素边界框量出**这张截图**里目标卡片/按钮的 bbox 中心 → 点一下 → 立刻截图确认答题区出现该词或卡片高亮。**没出现就重新量坐标**，不要重复盲点同一点，也不要先归因于「输入卡住」。
- 窗口几何会变：iPhone 镜像窗口可能被舞台管理器缩成 47×150（本次实测 42×141）缩略图，此时 `getScreenshot()` / `click()` 会报 `WINDOW_CHANGED`（也可能是 `Window moved or resized` / `Window display and accessibility bounds disagree`）。调用 `app.activate()` 把窗口展开，等 `getWindows()` 的 bounds 稳定（本次展开后 365×805，截图 730×1610）再截图；不要用旧截图坐标去点改过尺寸的窗口。
- **窗口会反复缩回、`activate()` 也可能被拒**：本次 `activate()` 多次报 `USER_ACTIVE: Recent keyboard activity on this Mac`（用户刚发消息/打字时）。→ 捕获异常后隔约 1.2 s 重试激活；激活成功后先等约 0.7 s，截图遇到 `WINDOW_CHANGED` 就短等重试。**把「activate → 等待 → getScreenshot（重试）→ click → 再截图确认」放进同一个 `run_code` 程序里连续执行**；跨程序时窗口常已缩回，旧窗口对象/坐标也不可靠，每次都重新 `getWindows()` → `getWindow()` → 截图 → 再量坐标。
- 逐题重测后坐标正确仍无反应，再考虑焦点/状态问题；回主屏再点小组件回来会保留课程进度，可作兜底。

## OCR：用 Swift Vision，别踩沙箱 module cache 的坑

- 用本 skill 的 `scripts/ocr.swift`（macOS Vision）：先把最新截图复制到工作区，再跑 `./scripts/ocr.sh <png>`。输出每行 `文字 [x,y WxH]`（截图像素坐标，中心 = `x+W/2, y+H/2`）。
- **不要直接跑 `swift scripts/ocr.swift ...`**：沙箱不能写系统 `$TMPDIR/C/clang/ModuleCache`，会报 `unable to open output file ... SwiftShims...pcm: Operation not permitted`，或 swift-driver 直接 SIGTRAP。
  - 已验证的办法：把既有系统 ModuleCache 复制到工作区 `.cache/modules`，用 `swift -module-cache-path "$PWD/.cache/modules" scripts/ocr.swift <png>`；`./scripts/ocr.sh` 已封装这条命令。
  - 缓存丢了：`mkdir -p .cache && cp -R "$(dirname "$TMPDIR")/C/clang/ModuleCache" .cache/modules`。
- **不要用 JXA（`osascript -l JavaScript`）的 Vision 代替**：fast 只支持英文，中文会乱码（如 “3 2 YISJ”），accurate 直接 `ok=false`。
- **2026-12-28 实测：Vision OCR 可能整体不可用**。先确认使用绝对规范路径 `OCR_MODULE_CACHE="$PWD/.cache/modules"`：`duolingo-automation/.cache/modules` 是指向 `../../.cache/modules` 的软链，同一缓存经两个路径出现会让 swift 报 `module '_DarwinFoundation1' is defined in both ...` / `cannot load underlying module for '_DarwinFoundation1'`。但编译通过后 Vision 运行时仍可能对所有图片报 `TextRecognition.CRImageReaderError.unknownError`（旧截图、WebP、转存 PNG/JPEG 都失败，`VNImageRequestHandler(url:)` 和独立编译的二进制同样失败；新建 module cache 还可能让 swiftc 直接 SIGTRAP）。→ **不要卡在 OCR**：直接看 `getScreenshot()` 返回的图读题，用 Pillow/OpenCV 量像素；按钮用颜色验证（如「检查」可用时为亮绿、未输入时为灰；弹窗「开始 +45 经验」按钮是浅绿底 `RGB≈(232,248,218)`），坐标从**当前截图**重新量。
- **截图格式**：CUA `getScreenshot()` 返回的是 **WebP（可能没有扩展名）**；用 PIL 打开并另存为与后缀一致的 PNG/JPEG 再看或 OCR。历史 `shots/*.png` 也有实际是 WebP 的（`read_image` 会报 `.png extension declares image/png, but bytes use a different image format`），不要被后缀骗了。
- **不要用 `cp` 覆盖旧截图**：旧文件（如 `shots/step002.png`）是 400 只读，`cp` 报 Permission denied 后 OCR 会读到上次会话的旧图，让人误判屏幕。→ 每次用新的唯一文件名（如 `shots/s20261216_0001.png`、`shots/t001_xxx.png`），并用 `md5 -q <新文件> <shot.path>` 确认一致再 OCR。
- OCR 把相邻词卡合并成一行时（如「天气 我们孩子」），**不要点这个合并 bbox 的中心**。裁剪这块放大 1.5× 再 OCR：`python3 scripts/crop_ocr.py <源图> x0 y0 x1 y1 1.5 <裁剪图>`，然后 `./scripts/ocr.sh <裁剪图>`；原图坐标 = `裁剪坐标 / 1.5 + (x0, y0)`。
- 截图尺寸以 `getScreenshot()` 返回的 width/height 为准（本次是 804×1772，窗口 402×886）；窗口 bounds 变了，旧坐标不要沿用。
- 同一按钮点了 2–3 次都「没反应」时，先 `app.activate()` 重新激活 iPhone 镜像窗口，等 0.5–1 秒，再用最新截图重新量坐标点一次（2026-12-16 在宝石结算页点「继续」就是这样通过的）。

## 填空输入与绿色按钮定位（2026-12-16 实测）

- 「完成翻译」的下划线空：先用 `win.click()` 点中下划线空白处，再用 **app 级** `mirror.typeText("relax")` 输入。**`win.typeText` 不支持**（会抛 `Window-scoped keyboard input is not supported on current platform`）。输入后截图确认文字已填入，再点「检查」。
- **填空（下划线空）要直接点下划线本身**：本次「填空」题（如 `___ go!`、`Who ___ he?`）点输入框中心不会聚焦，文字不会出现；要点中下划线的空白处（按最新截图量，例如 x≈130/175/290、y≈1360）再 app 级 `mirror.typeText(...)`。输入成功后「检查」会从灰变亮绿，再点提交。
- 「继续」「检查」「轻松碾压！」「厉害了我！」等绿色按钮的白字 OCR 常读不出来，别凭感觉估按钮中心：跑 `python3 scripts/btncenter.py <shot.png>`，它会找下半屏最大的绿色连通块并输出 `CENTER x y`（实测约 398,1601）。找不到绿块多半是过渡动画/加载中，等 1–2 秒重截图再量。
- 本次教训：把「继续」的中心估成 y≈1530 结果连点多次没反应——真实按钮 bbox 中心是 y≈1601。点完没换屏先怀疑没点中 bbox 中心（重新截图标/像素量），不要立刻归因「卡住」。
- OCR 把两个词卡合并（「是我」「船 在」「艾玛有」）时，用 `scripts/crop_ocr.py` 裁剪放大 1.5–2× 后再 OCR：`原图坐标 = 裁剪坐标 / scale + (x0, y0)`；仍读不到就用截图目测后点一下，立即截图确认。
- 结算页的「继续」不一定是绿色（例如蓝底的「我成功了」「领取经验」「打开宝箱」），此时按 OCR 文本 bbox 中心点。

## 执行检查表

- [ ] 每次截图后先判断当前题目是不是听力题 / 口语题
- [ ] 是的话先找「现在不做听力题」「现在不做口语题」按钮，有就点
- [ ] 翻译题有「输入答案」时，点它用键盘作答，不点麦克风
- [ ] 章节选择界面出现「晋升传奇」时优先选它
- [ ] 最新单元选「外框不一样」的高亮节点，并总结其特征
- [ ] 上一节/当前单元还有未完成的「阶段小测」时：优先点花边徽章节点（数字如 21）→「开始 +xx 经验」
- [ ] 遇到宝箱直接打开并领取；联赛通知只点「关闭」，不点「发送恭喜」
- [ ] 选答案时点击卡片中心位置
- [ ] 每道题都用最新截图重新量卡片 bbox 中心，不沿用上一题坐标
- [ ] 点后确认答题区出现该词；没出现就重新量坐标，不重复盲点
- [ ] 点击只用 CUA 虚拟鼠标，不用系统全局点击脚本
- [ ] OCR 用 `./scripts/ocr.sh`（`-module-cache-path .cache/modules`），不用 JXA，也不要裸跑 `swift`
- [ ] 截图用新文件名，`md5 -q` 确认是新图后再 OCR
- [ ] 点击没反应：`app.activate()` 重激活后重截图、重新量坐标再点
- [ ] 窗口被缩回缩略图或 `activate()` 报 `USER_ACTIVE`：同一程序内重试激活+截图，坐标重新量
- [ ] 「完成翻译」填空：点中下划线空白后用 `mirror.typeText(...)`（`win.typeText` 不支持）
- [ ] 填空下划线：点中下划线空白 → `mirror.typeText` → 看到文字出现且「检查」变亮绿再提交
- [ ] OCR 报 `CRImageReaderError.unknownError` 时：用 Pillow 确认/转存格式，直接看截图 + 像素颜色验证，不卡在 OCR
- [ ] 绿色按钮用 `scripts/btncenter.py` 量像素中心；找不到就等动画重截图
- [ ] 作答完优先点「检查」「继续」「冲啊」「领取经验」这类按钮
- [ ] 不点「分享」「退出」按钮、分享图标（方框+向上箭头）及左上角 ✕ 关闭图标
- [ ] 不点 iPhone 镜像的「主屏幕」「App 切换器」按钮，不退出多邻国
- [ ] 全程不做听力、不开口说话、不录音

## 辅助脚本

本 skill 附带以下 macOS 辅助脚本（路径相对 skill 根目录）：

| 文件 | 用途 |
| --- | --- |
| `scripts/ocr.sh <png>` | Swift Vision OCR，已带 `-module-cache-path .cache/modules`；逐行输出 `文字 [x,y WxH]` |
| `scripts/ocr.swift` | OCR 源码（macOS Vision，`zh-Hans` + `en-US`） |
| `scripts/crop_ocr.py <源图> x0 y0 x1 y1 [scale] <输出图>` | 裁剪 + 放大，处理 OCR 把相邻词卡合并成一行（需要 Pillow） |
| `scripts/btncenter.py <png>` | 找下半屏最大绿色连通块，输出按钮中心 `CENTER x y`（需要 Pillow） |

脚本依赖和使用方式见 [scripts/README.md](scripts/README.md)。OCR 需要可写的 Swift module cache；沙箱中把系统 ModuleCache 复制到工作区 `.cache/modules`，再走 `./scripts/ocr.sh`。

不要使用 `tap.sh`、`clickx` 这类系统级全局点击脚本（它们不属于本仓库，也不符合上面的 CUA 规则）。
