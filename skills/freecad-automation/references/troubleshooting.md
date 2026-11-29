# 故障排查参考

## 目录
1. [导入错误](#导入错误)
2. [文档与对象错误](#文档与对象错误)
3. [几何体错误](#几何体错误)
4. [草图问题](#草图问题)
5. [导出失败](#导出失败)
6. [版本兼容性](#版本兼容性)

---

## 导入错误

### `ImportError: No module named 'FreeCAD'`

**原因**: FreeCAD 库路径未加入 `sys.path`。

**解决**:
```python
# 方法 1: 使用 fc_connect.py（自动检测路径）
import sys
sys.path.insert(0, "/path/to/freecad-automation/scripts")
from fc_connect import new_document

# 方法 2: 手动添加路径
import sys
# macOS
sys.path.insert(0, "/Applications/FreeCAD.app/Contents/Resources/lib")
# Linux
sys.path.insert(0, "/usr/lib/freecad/lib")
import FreeCAD as App

# 方法 3: 使用 freecadcmd 运行脚本（推荐）
# freecadcmd myscript.py
```

### `ImportError: No module named 'Part'`

**原因**: Part 模块未加载。

**解决**:
```python
import FreeCAD
import Part  # 需要 FreeCAD 已经初始化
```

Part 模块依赖 FreeCAD 初始化，确保先 `import FreeCAD`。

### `ImportError: No module named 'TechDrawGui'`

**原因**: `TechDrawGui` 是 GUI 模块，无头模式不可用。

**解决**: 在无头模式下跳过 GUI 相关操作：
```python
try:
    import TechDrawGui
    TechDrawGui.exportPageAsSvg(page, path)
except ImportError:
    print("跳过 SVG 导出（需要 GUI 环境）")
    # 使用 DXF 替代
    import TechDraw
    TechDraw.writeDXFPage(page, path.replace(".svg", ".dxf"))
```

---

## 文档与对象错误

### `AttributeError: 'NoneType' object has no attribute ...`

**原因**: `doc.getObject("Name")` 返回 None（对象不存在）。

**解决**:
```python
obj = doc.getObject("Body")
if obj is None:
    raise ValueError("对象 'Body' 不存在，请检查名称是否正确")
    # 可用 list_objects(doc) 查看所有对象
```

### 模型不更新（看不到变化）

**原因**: 修改属性后未调用 `recompute()`。

**解决**:
```python
pad.Length = 20
doc.recompute()  # 必须调用才能更新几何体
```

### `FreeCAD::Document::addObject`: TypeError

**原因**: 对象类型名称拼写错误或工作台未加载。

**常见正确类型名**:
```python
"PartDesign::Body"       # 而不是 "PartDesign:Body"
"TechDraw::DrawPage"     # 而不是 "TechDraw:DrawPage"
"Sketcher::SketchObject" # Sketch 对象
```

---

## 几何体错误

### Shape 无效 / 布尔运算失败

**症状**: `shape.isValid()` 返回 False，或 `cut()/fuse()` 抛出异常。

**解决步骤**:
```python
# 1. 检查 Shape 有效性
print("有效:", shape.isValid())
print("体积:", shape.Volume)
print("面数:", len(shape.Faces))

# 2. 尝试修复
fixed = shape.removeSplitter()

# 3. 确保为实体（非开放曲面）
solid = Part.makeSolid(shape)

# 4. 检查布尔运算前两体积
print("体积 A:", shapeA.Volume)
print("体积 B:", shapeB.Volume)
# 如果体积为 0 则几何体退化
```

### `OCC::StdFail_NotDone` / OpenCascade 几何异常

**原因**: 几何计算失败，通常由退化几何、过小特征或数值精度问题导致。

**解决**:
- 避免极小尺寸（< 0.001 mm）
- 避免完全共面的布尔操作（加微小偏移）
- 检查草图是否完全约束

---

## 草图问题

### 草图过约束 / 欠约束警告

- **过约束**: 删除多余约束，检查是否重复添加了相同约束
- **欠约束**: 确认所有几何元素都有足够约束（通常需要固定一个点或线）

### 拉伸后形状异常

**检查**:
1. 草图轮廓是否闭合（所有端点重合）
2. 草图是否有自相交线
3. 轮廓方向（外轮廓 CCW，内孔 CW）

```python
# 检查草图是否有问题
sketch.validate()
```

### 草图附着平面错误

```python
# 确认平面名称
# XY_Plane = 俯视平面
# XZ_Plane = 前视平面
# YZ_Plane = 右视平面
sketch = doc.addObject("Sketcher::SketchObject", "Sketch")
sketch.AttachmentSupport = body.getObject("XZ_Plane")  # 前视平面
sketch.MapMode = "FlatFace"
```

---

## 导出失败

### STEP 导出为空文件

**原因**: Shape 未计算或为空。

**解决**:
```python
doc.recompute()
print("体积:", body.Shape.Volume)  # 应 > 0
body.Shape.exportStep(path)
```

### STL 精度太低

```python
# 减小 tolerance 以提高精度（文件变大）
from fc_export import export_stl
export_stl(body, "output.stl", tolerance=0.01)  # 默认 0.1
```

---

## 版本兼容性

| 功能 | FreeCAD 0.19 | FreeCAD 0.20 | FreeCAD 0.21 | FreeCAD 1.0+ |
|---|---|---|---|---|
| Part Design 基础特征 | ✓ | ✓ | ✓ | ✓ |
| TechDraw 工程图 | ✓ | ✓ | ✓ | ✓ |
| App::Link | ✓ | ✓ | ✓ | ✓ |
| 内置 Assembly 工作台 | ✗ | ✗ | ✗ | ✓ |
| STEP 导入/导出 | ✓ | ✓ | ✓ | ✓ |
| 新版约束 API | 部分 | ✓ | ✓ | ✓ |

### 检测当前版本

```python
import FreeCAD as App
version = App.Version()
print(f"FreeCAD {version[0]}.{version[1]}.{version[2]}")
major = int(version[0])
minor = int(version[1])

if major >= 1:
    print("支持内置 Assembly 工作台")
else:
    print("使用 Part::Compound 或 Assembly4 插件")
```

### 常见平台差异

| 平台 | FreeCAD 路径 | 运行命令 |
|---|---|---|
| macOS | `/Applications/FreeCAD.app/Contents/Resources/lib` | `freecadcmd script.py` |
| Linux (apt) | `/usr/lib/freecad/lib` | `freecadcmd script.py` |
| Linux (AppImage) | `<AppImage挂载点>/usr/lib` | `./FreeCAD.AppImage --console script.py` |
| Windows | `C:\Program Files\FreeCAD 1.0\bin` | `FreeCADCmd.exe script.py` |
