# 辅助脚本

这些是 macOS 上的辅助工具，只负责**看图、量坐标**；真正的点击仍应通过 CUA 的窗口级鼠标（`window.click`）去做。

| 脚本 | 说明 |
| --- | --- |
| `ocr.sh <image.png>` | 调用 Swift Vision 做中英文 OCR，逐行输出 `文字<TAB>[x,y WxH]` |
| `ocr.swift` | OCR 源码（`scripts/ocr.sh` 会调用它） |
| `crop_ocr.py <src> x0 y0 x1 y1 [scale] <out>` | 裁剪并放大一块区域再 OCR，默认 `scale=1.5` |
| `btncenter.py <screenshot>` | 在下半屏找最大绿色连通块，输出按钮中心 `CENTER x y` |

## OCR 坐标怎么读

`ocr.sh` 的输出形如：

```text
继续	[300,1560 210x80]
```

方括号里是**截图像素坐标**：左上角 `(x, y)`，宽高 `W×H`。中心点 = `x + W/2, y + H/2`。

## 依赖

- macOS + Xcode Command Line Tools（提供 `swift`）：`xcode-select --install`
- Python 3 + Pillow（`crop_ocr.py`、`btncenter.py`）：`python3 -m pip install pillow`

## 用法

```bash
./scripts/ocr.sh shot.png
python3 scripts/crop_ocr.py shot.png 0 1200 800 1500 1.5 crop.png
./scripts/ocr.sh crop.png
python3 scripts/btncenter.py shot.png
```

`crop_ocr.py` 得到的 OCR 坐标要换算回原图：`原图坐标 = 裁剪坐标 / scale + (x0, y0)`。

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
