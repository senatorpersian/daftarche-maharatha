# 文件导出参考

## 格式总览

| 格式 | 扩展名 | 用途 | 导出方法 |
|---|---|---|---|
| STEP | `.step` / `.stp` | 精确 B-Rep，主流交换格式 | `shape.exportStep()` |
| STL | `.stl` | 3D 打印，网格近似 | `shape.exportStl()` / Mesh 模块 |
| IGES | `.igs` / `.iges` | 曲面/曲线，老标准 | `shape.exportIges()` |
| BREP | `.brep` / `.brp` | FreeCAD 原生 B-Rep，精确无损 | `shape.exportBrep()` |
| OBJ | `.obj` | 可视化，带材质信息 | `importOBJ.export()` |
| DXF | `.dxf` | 2D 工程图，AutoCAD | `importDXF.export()` |
| SVG | `.svg` | 2D 矢量，可缩放 | `importSVG.export()` |
| FCStd | `.FCStd` | FreeCAD 原生文档（含历史树） | `doc.saveAs()` |

---

## 常用导出代码

### STEP（推荐：精确交换格式）

```python
from fc_export import export_step
export_step(body, "/output/part.step")

# 或直接用 Shape 方法
body.Shape.exportStep("/output/part.step")
```

### STL（3D 打印）

```python
from fc_export import export_stl
export_stl(body, "/output/part.stl", tolerance=0.1)
# tolerance 越小网格越细，默认 0.1mm
```

### 批量导出多格式

```python
from fc_export import batch_export
results = batch_export(doc, body, "/output/", formats=["step", "stl", "iges"])
# results: {"step": "/output/Body.step", "stl": "/output/Body.stl", ...}
```

### 自动按扩展名导出

```python
from fc_export import export_auto
export_auto(doc, body, "/output/part.step")  # 自动选 STEP 导出
export_auto(doc, body, "/output/part.stl")   # 自动选 STL 导出
```

---

## 格式对比

### STEP vs STL

| 特性 | STEP | STL |
|---|---|---|
| 几何精度 | 精确 B-Rep | 近似网格 |
| 文件大小 | 小 | 大（精度越高越大） |
| 可编辑性 | 高（可导回 CAD） | 低（网格难编辑） |
| 兼容性 | 所有主流 CAD | 3D 打印机/切片软件 |
| 推荐场景 | CAD 交换、加工 | 3D 打印、可视化 |

### IGES 注意事项

- IGES 是老格式（1980年代），某些软件支持不完整
- 对于现代工作流，STEP 是更好的选择
- IGES 更适合面向曲面的数据（曲线/曲面分析）

---

## 导入

### 导入 STEP

```python
import Import
Import.insert("/path/to/part.step", doc.Name)
doc.recompute()
```

### 导入 STL（网格）

```python
import Mesh
Mesh.insert("/path/to/model.stl", doc.Name)
```

### 网格转 Shape（STL → B-Rep）

```python
import Part, MeshPart
mesh_obj = doc.getObject("ImportedMesh")
shape = Part.Shape()
shape.makeShapeFromMesh(mesh_obj.Mesh.Topology, 0.1)  # 精度 0.1mm
solid = Part.makeSolid(shape)
```

---

## 常见错误

| 错误信息 | 原因 | 解决方法 |
|---|---|---|
| `No module named 'Import'` | FreeCAD 路径未配置 | 确认 `fc_connect._ensure_freecad()` 已运行 |
| `exportStep: shape is null` | Shape 未计算 | 调用 `doc.recompute()` 后再导出 |
| `STL export failed` | Mesh 模块不可用 | 回退到 `shape.exportStl()` |
| `exportIges: OCC error` | 几何体有问题 | 先检查 `shape.isValid()`，尝试修复 |
| `permission denied` | 输出目录无写权限 | 检查目录权限或使用 `os.makedirs()` 创建 |

### Shape 有效性检查

```python
shape = body.Shape
if not shape.isValid():
    print("Shape 无效，尝试修复...")
    shape = shape.removeSplitter()  # 移除多余面
    # 或
    shape = Part.makeSolid(shape)   # 强制生成实体
```
