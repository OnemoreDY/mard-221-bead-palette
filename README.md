# MARD 221 Bead Color Palette (`mard-221-bead-palette`)

> **MARD 221 核心拼豆色卡开源数据集（JSON & CSV）** · 覆盖 `A–M` 九大基础色系共 **221 个核心色号**，提供自然排序、标准 HEX 与 sRGB 三通道数值，开箱用于拼豆制图软件、像素画量化配色、材料清单统计与教学研究。
>
> Open-source **MARD 221 core fuse-bead color palette dataset** in structured JSON and UTF-8 CSV formats, covering **221 core color codes** across 9 series (`A` through `M`), naturally sorted with exact HEX and sRGB (`r, g, b`) values.

---

## 在线工具与衍生应用 / Interactive Tools & Live Reference

本数据集由 **[万莫（Wanmo）](https://dyonemore.com/about/)** 整理并在开源协议下维护，同时直接用于在线拼豆制图工具 **[万莫拼豆图纸（原豆绘）](https://bead.dyonemore.com/)** 的底层配色引擎：

- **可交互色卡速查表 / Interactive Color Chart**：[MARD 221 核心色卡速查表](https://bead.dyonemore.com/mard-color-chart/)（按 `A–M` 分组展示全部 221 个色块、支持色号/HEX 检索与一键复制）
- **尺寸与豆板对照表 / Size & Pegboard Guide**：[拼豆图纸尺寸与豆板规格对照表](https://bead.dyonemore.com/size-guide/)（`16×16` 至 `128×128` 格对应 `2.6mm` 迷你豆与 `5mm` 常规豆成品尺寸、`52×52` 与 `29×29` 拼板数量换算）
- **在线制图工作台 / Online Pattern Generator**：[万莫拼豆图纸工作台](https://bead.dyonemore.com/)（支持照片/插画转 MARD 网格图纸、去纯色背景，导出 A4 分区打印 PDF、高清网格 PNG 与采购清单 CSV）
- **开发者主页 / Maintainer**：[万莫独立站](https://dyonemore.com/about/)

![MARD 221 核心色卡速查表](docs/mard-color-chart.png)

---

## 色系分布统计 / Series Breakdown (221 Core Colors)

数据集从上游 291 色原表中提取最常用的 `A、B、C、D、E、F、G、H、M` 共 **9 个核心系列**（未改动任何上游 RGB 数值，有意略去 `P / Q / R / T / Y / ZG` 特殊扩展系列以保持基础色域一致性）：

| 系列 Prefix | 数量 Count | 色号范围 Range | 常见色调覆盖 / Typical Hues |
|:---:|---:|:---:|---|
| `A` | 26 | `A1 – A26` | 浅米黄、柠檬黄、明黄与暖橙色系 / Cream, lemon yellow & warm orange |
| `B` | 32 | `B1 – B32` | 嫩绿、苹果绿、青绿与墨绿色系 / Lime, grass green, teal & forest green |
| `C` | 29 | `C1 – C29` | 冰青、天蓝、湖蓝与深藏青色系 / Ice cyan, sky blue, azure & navy |
| `D` | 26 | `D1 – D26` | 蓝紫、靛蓝、葡萄紫与薰衣草紫 / Periwinkle, indigo, violet & lavender |
| `E` | 24 | `E1 – E24` | 浅粉、樱花粉、桃红、玫红与藕粉 / Pastel pink, peach, magenta & mauve |
| `F` | 25 | `F1 – F25` | 珊瑚红、番茄红、正红与酒红色系 / Coral, crimson, true red & maroon |
| `G` | 21 | `G1 – G21` | 肤色、杏橘、焦糖、棕咖与深褐 / Skin tones, apricot, caramel & brown |
| `H` | 23 | `H1 – H23` | 纯白、米白、暖灰、冷灰与纯黑色 / White, off-white, warm/cool grays & black |
| `M` | 15 | `M1 – M15` | 莫兰迪低饱和灰绿、灰粉与灰棕 / Muted Morandi desaturated tones |
| **合计 Total** | **221** | — | **A–M 九大基础系列全覆盖** |

---

## 文件结构与字段规范 / Files & Data Schema

```text
mard-221-bead-palette/
├── data/
│   ├── mard-221.json          # 结构化 JSON（含元数据、各系列计数与 221 条自然排序色卡）
│   └── mard-221.csv           # 标准 UTF-8 CSV（1 行表头 + 221 行数据，与 JSON 顺序一致）
├── scripts/
│   └── verify.py              # 纯 Python 标准库数据完整性与排序校验脚本
├── docs/
│   ├── mard-color-chart.png   # MARD 221 核心色卡速查表预览图
│   └── cat-48x48-guide.png    # 48×48 小橘猫拼豆图纸实测对照图
├── LICENSE                    # MIT License
├── THIRD_PARTY_NOTICES.md     # 上游 maxcleme/beadcolors MIT 许可与 commit 归属声明
└── README.md
```

### 1. `data/mard-221.json`

顶层元数据包含 `brand`、`label`、`totalColors`、`seriesCounts`、`source`、`commit`、`license`，`colors` 数组按字母前缀 `A..M` 与数字编号自然升序排列（`A1, A2, ..., A10, ..., M15`）：

```json
{
  "brand": "MARD",
  "label": "MARD · 221 核心色（社区参考）",
  "totalColors": 221,
  "seriesCounts": {
    "A": 26,
    "B": 32,
    "C": 29,
    "D": 26,
    "E": 24,
    "F": 25,
    "G": 21,
    "H": 23,
    "M": 15
  },
  "source": "https://github.com/maxcleme/beadcolors/blob/f97ff4283d03cef5cd7e1071a86f5892e0c0c61b/raw/mard.csv",
  "commit": "f97ff4283d03cef5cd7e1071a86f5892e0c0c61b",
  "license": "MIT",
  "colors": [
    {
      "code": "A1",
      "series": "A",
      "hex": "#f9f0cd",
      "r": 249,
      "g": 240,
      "b": 205
    },
    {
      "code": "A2",
      "series": "A",
      "hex": "#fbfbd4",
      "r": 251,
      "g": 251,
      "b": 212
    }
  ]
}
```

### 2. `data/mard-221.csv`

```csv
code,series,hex,r,g,b
A1,A,#f9f0cd,249,240,205
A2,A,#fbfbd4,251,251,212
A3,A,#fafc9f,250,252,159
```

---

## CIELAB 与 RGB 配色工程建议 / Engineering Notes: CIELAB vs. RGB

在将照片或插画转换为拼豆网格时，如何将像素颜色映射到这 221 个色号会直接决定成品观感：

1. **用线性光 sRGB 做区域重采样（Area Resampling in Linear-Light RGB）**
   直接对伽马编码的 sRGB（`0–255`）求像素均值会偏暗。建议先按 IEC 61966-2-1 公式反伽马展开到线性光空间，按 Alpha 透明度加权求网格均值后再转回感知空间；半透明边缘（如覆盖率 `< 50%`）可直接留空以减少毛刺。
2. **用 CIELAB (D65) 替代欧氏 RGB 匹配最近色号**
   人眼对亮度、绿红和黄蓝通道的敏感度并不均匀，RGB 直线距离相近的两组数值在视觉上可能完全偏色（例如浅灰误判为浅绿或淡紫）。推荐将 `r, g, b` 转换至 **CIELAB (D65)** 并计算 $\Delta E_{76}$（或 $\Delta E_{2000}$）寻找最接近的 MARD 色号。这也是 [万莫拼豆图纸工作台](https://bead.dyonemore.com/) 采用的底层思路。
3. **控色合并（Palette Reduction）防“杂豆”**
   照片或抗锯齿边缘往往产生大量仅出现 1–2 颗的过渡色。实际工程中建议支持颜色数量上限（如 `8–18` 色用于动漫/插画、`16–28` 色用于宠物/人像），在色卡映射后按出现频次保留主导色号并重新归并其余像素，能显著降低线下分豆与备料成本。
4. **屏幕参考值与实物色差提醒 / Screen vs. Physical Beads Disclaimer**
   本仓库中的 HEX/RGB 数值是社区整理的**屏幕显示参考值**，并非 MARD 厂商官方分光测色数据。不同批次拼豆粒子、热熔熨烫前后及不同显示器之间存在色差，商业制作或大批量采购前请务必以实体色卡及物理豆样核对为准。

---

## 场景调参与 A4 打印 / CSV 导出规范 / Parameter Guide & A4 Print / CSV Spec

结合真实制图与打印实操，以下是将宠物照片或动漫头像转换为 MARD 221 拼豆图纸的推荐参数与输出规范：

### 1. 宠物实拍与动漫头像推荐参数 / Recommended Grid & Color Limits

| 题材 / Subject | 推荐格数 / Grid | 最多颜色 / Max Colors | 2.6mm 迷你豆参考尺寸 | 52×52 迷你板 |
| :--- | :---: | :---: | :---: | :---: |
| Q 版萌系 / 表情包 | `32 × 32` | `10–14` | 约 `8.32 × 8.32 cm` | 1 块以内 |
| 常规动漫头像 / 立绘 | `48–64` | `10–18` | 约 `12.48–16.64 cm` | 1 块 / `2×2` 块 |
| 单色猫 / 大头宠物照 | `48 × 48` | `12–18` | 约 `12.48 × 12.48 cm` | 1 块整板 |
| 三花 / 长毛犬实拍 | `64–96` | `16–28` | 约 `16.64–24.96 cm` | `2×2` 块 |
| 双宠合影 / 写实摆画 | `96–128` | `24–36` | 约 `24.96–33.28 cm` | `2×2` / `3×3` 块 |

- **四连通边缘泛洪去纯色背景（不误删眼白）/ 4-Connected Edge Flood-Fill**：从画布四条外边缘出发，按容差（默认 `30`，可调范围 `5–90`）清理相连的纯色底。被深色轮廓包围的眼白、高光与白肚皮不会与边缘连通，因此**不会被误掏空**。复杂家居/户外背景建议先抠出透明底 PNG（Alpha 覆盖率 `< 50%` 的网格自动留空）。

### 2. A4 分区打印 PDF 与防乱码 CSV / Printing & CSV Export

- **PDF 三段式结构**：全图总览页 → 双栏用豆清单（每页最多 60 色）→ **每页最多 `40×40` 格 A4 分区详图**（如 `48×48` 格自动拆为 `2×2 = 4` 张详图，共 6 页 PDF）。每 5 格画粗线、每 10 格画深色主线，每页保留全局真实行列坐标。打印请选 **A4 纵向 100% 原始比例**（勿选 2 合 1 缩印，勿垫透明板当 1:1 底图）。
- **CSV 备料清单**：导出采用 **UTF-8 BOM 编码** 防止 Excel / WPS 打开中文乱码，并对单元格执行表格公式转义。线下备豆建议主力色号多留 **10%–15%** 损耗余量，点缀色多留 **3–5 颗**。
- **延伸阅读 / Guides**：[宠物照片转拼豆教程](https://bead.dyonemore.com/guides/pet-photo-to-bead-pattern/) · [动漫头像转拼豆教程](https://bead.dyonemore.com/guides/anime-to-bead-pattern/) · [A4 分区打印与 CSV 指南](https://bead.dyonemore.com/guides/bead-pattern-a4-printing/)

---

## 代码读取与校验示例 / Quick Usage & Verification

### Python 读取示例

```python
import json
from pathlib import Path

palette = json.loads(Path("data/mard-221.json").read_text(encoding="utf-8"))
by_code = {item["code"]: item for item in palette["colors"]}
print(palette["totalColors"], by_code["G14"])
# 221 {'code': 'G14', 'series': 'G', 'hex': '#8d614c', 'r': 141, 'g': 97, 'b': 76}
```

### JavaScript / Node.js 读取示例

```js
import fs from 'node:fs';

const palette = JSON.parse(fs.readFileSync('data/mard-221.json', 'utf8'));
console.log(palette.totalColors, palette.seriesCounts);
```

### 运行内置数据校验 / Run Verification Script

```bash
python scripts/verify.py
```

---

## 数据来源与开源协议 / Provenance & License

- **本仓库协议 / Repository License**：[MIT License](./LICENSE)
- **原始数据来源 / Upstream Source**：[`maxcleme/beadcolors`](https://github.com/maxcleme/beadcolors)
  - 固定提交 / Pinned Commit：`f97ff4283d03cef5cd7e1071a86f5892e0c0c61b`
  - 原始文件 / Source File：[`raw/mard.csv`](https://github.com/maxcleme/beadcolors/blob/f97ff4283d03cef5cd7e1071a86f5892e0c0c61b/raw/mard.csv)
  - 原始协议 / Upstream License：MIT License (`Copyright (c) 2020 maxcleme`)，详见 [THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md)
