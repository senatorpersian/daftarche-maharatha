# TechDraw 工程图参考

## 目录
1. [页面与模板](#页面与模板)
2. [视图类型](#视图类型)
3. [视图方向](#视图方向)
4. [标注](#标注)
5. [导出](#导出)

---

## 页面与模板

### 创建页面

```python
page = doc.addObject("TechDraw::DrawPage", "Page")
template = doc.addObject("TechDraw::DrawSVGTemplate", "Template")
template.Template = "/path/to/template.svg"
page.Template = template
```

### 内置模板路径

模板位于 `FreeCAD资源目录/Mod/TechDraw/Templates/`

获取资源目录:
```python
import FreeCAD as App
templates_dir = os.path.join(App.getResourceDir(), "Mod", "TechDraw", "Templates")
```

### 常见模板文件名

| 规格 | 横向 | 纵向 |
|---|---|---|
| A4 | `A4_LandscapeTD.svg` | `A4_Portrait.svg` |
| A3 | `A3_LandscapeTD.svg` | `A3_Portrait.svg` |
| A2 | `A2_LandscapeTD.svg` | — |
| A1 | `A1_LandscapeTD.svg` | — |
| A0 | `A0_LandscapeTD.svg` | — |

文件名可能因 FreeCAD 版本而异，`find_template()` 函数会自动搜索多个候选名。

---

## 视图类型

| 类型 | FreeCAD 对象 | 用途 |
|---|---|---|
| 普通视图 | `TechDraw::DrawViewPart` | 标准正交/等轴测视图 |
| 剖视图 | `TechDraw::DrawViewSection` | 显示内部结构 |
| 局部放大 | `TechDraw::DrawViewDetail` | 放大显示局部细节 |
| 注释 | `TechDraw::DrawViewAnnotation` | 文字注释 |
| 尺寸标注 | `TechDraw::DrawViewDimension` | 长度/角度/半径标注 |
| 剪裁视图 | `TechDraw::DrawViewClip` | 裁剪区域内的视图 |
| 电子表格 | `TechDraw::DrawViewSpreadsheet` | 嵌入表格数据 |

### 创建普通视图

```python
view = doc.addObject("TechDraw::DrawViewPart", "FrontView")
page.addView(view)
view.Source = [body]           # 源对象列表
view.Direction = App.Vector(0, -1, 0)  # 前视方向
view.X = 100                  # 页面 X 位置 (mm)
view.Y = 150                  # 页面 Y 位置 (mm)
view.Scale = 1.0               # 比例
```

### 创建剖视图

```python
section = doc.addObject("TechDraw::DrawViewSection", "SectionA")
page.addView(section)
section.BaseView = front_view          # 基础视图
section.SectionNormal = App.Vector(1, 0, 0)  # 剖切面法线
section.SectionOrigin = App.Vector(0, 0, 0)  # 剖切面原点
```

### 创建局部放大视图

```python
detail = doc.addObject("TechDraw::DrawViewDetail", "DetailA")
page.addView(detail)
detail.BaseView = front_view
detail.AnchorPoint = App.Vector(50, 30, 0)  # 放大中心
detail.Scale = 2.0
detail.Radius = 15  # 放大区域半径 (mm)
```

---

## 视图方向

标准正交投影方向向量:

| 视图 | Direction 向量 | 说明 |
|---|---|---|
| 前视 | `(0, -1, 0)` | 从 Y 轴负方向看 |
| 后视 | `(0, 1, 0)` | 从 Y 轴正方向看 |
| 俯视 | `(0, 0, 1)` | 从 Z 轴正方向看 |
| 仰视 | `(0, 0, -1)` | 从 Z 轴负方向看 |
| 右视 | `(1, 0, 0)` | 从 X 轴正方向看 |
| 左视 | `(-1, 0, 0)` | 从 X 轴负方向看 |
| 等轴测 | `(1, -1, 1)` | 标准等轴测视角 |

### 三视图标准布局

```
        俯视 (100, 280)
前视 (100, 150)    右视 (230, 150)
                  等轴测 (300, 280)
```

---

## 标注

### 尺寸标注类型

| Type 属性 | 说明 |
|---|---|
| `"Distance"` | 两点间距离 |
| `"DistanceX"` | 水平距离 |
| `"DistanceY"` | 垂直距离 |
| `"Radius"` | 半径 |
| `"Diameter"` | 直径 |
| `"Angle"` | 角度 |

### 创建尺寸标注

```python
dim = doc.addObject("TechDraw::DrawViewDimension", "Dim1")
dim.Type = "DistanceX"
dim.References2D = [(view, "Edge1")]  # 引用视图中的边
dim.X = 100  # 标注位置
dim.Y = 200
page.addView(dim)
```

### 引用格式

- 边: `"Edge1"`, `"Edge2"`, ...
- 顶点: `"Vertex1"`, `"Vertex2"`, ...
- 面: `"Face1"`, `"Face2"`, ...

两点间距离:
```python
dim.References2D = [(view, "Vertex1"), (view, "Vertex3")]
```

---

## 导出

### PDF 导出

在 GUI 环境下:
```python
import TechDrawGui
TechDrawGui.exportPageAsPdf(page, "/path/to/output.pdf")
```

### SVG 导出

```python
import TechDrawGui
TechDrawGui.exportPageAsSvg(page, "/path/to/output.svg")
```

### DXF 导出

```python
import TechDraw
TechDraw.writeDXFPage(page, "/path/to/output.dxf")
```

**注意**: PDF 和 SVG 导出通常需要 GUI 环境（`TechDrawGui`）。无头模式下可导出 DXF。
