# 辅助脚本

这些是 macOS 上的辅助工具，只负责**看图、量坐标**；真正的点击仍应通过 CUA 的窗口级鼠标（`window.click`）去做。

| 脚本 | 说明 |
| --- | --- |
| `ocr.sh <image.png>` | 调用 Swift Vision 做中英文 OCR，逐行输出 `文字<TAB>[x,y WxH]` |
| `ocr.swift` | OCR 源码（`scripts/ocr.sh` 会调用它） |
| `crop_ocr.py <src> x0 y0 x1 y1 [scale] <out>` | 裁剪并放大一块区域再 OCR，默认 `scale=1.5` |
| `btncenter.py <screenshot>` | 在下半屏找最大绿色连通块，输出按钮中心 `CENTER x y` |
| `ctacenter.py <screenshot> [--full]` | 找下半屏（`--full` 为从 25% 高度起）最大亮色宽按钮（绿/黄/蓝/紫/白通用），输出候选与 `CENTER x y` |
| `find_tokens.py <screenshot> [--min-y 0.35] [--max-w 420]` | 按行识别词牌 / 选项卡的 bbox 与中心，输出 `center=(x,y)` |

## OCR 坐标怎么读

`ocr.sh` 的输出形如：

```text
继续	[300,1560 210x80]
```

方括号里是**截图像素坐标**：左上角 `(x, y)`，宽高 `W×H`。中心点 = `x + W/2, y + H/2`。

## 依赖

- macOS + Xcode Command Line Tools（提供 `swift`）：`xcode-select --install`
- Python 3 + Pillow（`crop_ocr.py`、`btncenter.py`、`ctacenter.py`、`find_tokens.py`）：`python3 -m pip install pillow`

## 用法

```bash
./scripts/ocr.sh shot.png
python3 scripts/crop_ocr.py shot.png 0 1200 800 1500 1.5 crop.png
./scripts/ocr.sh crop.png
python3 scripts/btncenter.py shot.png
python3 scripts/ctacenter.py shot.png
python3 scripts/find_tokens.py shot.png
python3 scripts/ctacenter.py popup.png --full
```

`crop_ocr.py` 得到的 OCR 坐标要换算回原图：`原图坐标 = 裁剪坐标 / scale + (x0, y0)`。

## 词牌 / 按钮检测（推荐，OCR 不可用时也能用）

`find_tokens.py` 直接在截图上找深色底上的亮色圆角框（词牌、答案区 token、小选项卡），按中心 y 分行输出：

```text
-- row 1 (y~1125) --
  center=(135,1125)  bbox=(80,1087,190,1163)  px=1888
  center=(240,1125)  bbox=(202,1087,279,1163)  px=1460
```

输出坐标就是截图里的像素坐标，可以直接传给 CUA 的 `window.click([x, y])`。

`ctacenter.py` 找下半屏最大的亮色宽按钮，兼容「继续/检查/领取经验」在不同页面出现的绿、黄、蓝、紫、白等颜色；启用状态才会被检测到（未启用的灰色按钮不会输出）。弹窗里的金色按钮（如「传奇等级」「开始 +135 经验」）不在底部时，加 `--full` 会从屏幕 25% 高度起找并列出前 5 个候选。

**2027-01-01 实测**：对 716×1580 的已选答案截图，`ctacenter.py` 输出 `CENTER 362 1452`；对灰色未启用的检查按钮截图无输出。

## Swift module cache

沙箱里 Swift 不能写系统的 `$TMPDIR/.../ModuleCache`，所以 `ocr.sh` 默认把 module cache 指到本仓库的 `.cache/modules`（已在 `.gitignore` 里）。可用 `OCR_MODULE_CACHE` 覆盖：

```bash
OCR_MODULE_CACHE=/path/to/module-cache ./scripts/ocr.sh shot.png
```

如果报 `unable to open output file ... SwiftShims...pcm: Operation not permitted`，就把系统的 ModuleCache 复制过来（路径以本机 `$TMPDIR` 为准）：

```bash
mkdir -p .cache
cp -R "$(dirname "$TMPDIR")/C/clang/ModuleCache" .cache/modules
```

不要用 JXA 的 Vision 代替（fast 只识别英文，中文会乱码；accurate 在实测里直接失败）。
