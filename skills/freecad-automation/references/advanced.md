# 高级功能参考

## 目录
1. [FEM 有限元分析](#fem-有限元分析)
2. [钣金（SheetMetal）](#钣金-sheetmetal)
3. [曲面建模（Surface）](#曲面建模-surface)
4. [自定义属性与元数据](#自定义属性与元数据)
5. [宏与脚本最佳实践](#宏与脚本最佳实践)

---

## FEM 有限元分析

FEM 工作台提供静力、模态、热传导等分析。

### 基本流程

```python
# 1. 创建分析容器
analysis = doc.addObject("Fem::FemAnalysis", "Analysis")

# 2. 添加网格（需要 GUI 或 gmsh 工具）
mesh = doc.addObject("Fem::FemMeshGmsh", "Mesh")
mesh.Part = body

# 3. 添加材料
mat = doc.addObject("App::MaterialObject", "Material")
mat.Material = {
    "Name": "Steel",
    "YoungsModulus": "200000 MPa",
    "PoissonRatio": "0.30",
    "Density": "7900 kg/m^3",
}
fem_mat = doc.addObject("Fem::Material", "FemMaterial")
fem_mat.Material = mat.Material
analysis.addObject(fem_mat)

# 4. 添加约束（固定支撑）
fixed = doc.addObject("Fem::ConstraintFixed", "FixedFace")
fixed.References = [(body, "Face1")]
analysis.addObject(fixed)

# 5. 添加载荷（压力）
pressure = doc.addObject("Fem::ConstraintPressure", "Pressure")
pressure.References = [(body, "Face3")]
pressure.Pressure = 1.0  # MPa
analysis.addObject(pressure)
```

### 运行分析

```python
# 需要 CalculiX 等求解器已安装
solver = doc.addObject("Fem::SolverCalculiX", "Solver")
solver.WorkingDir = "/tmp/fem_work"
analysis.addObject(solver)
doc.recompute()
```

**注意**: FEM 分析在无头模式下受限，建议在 FreeCAD GUI 中执行求解。

---

## 钣金（SheetMetal）

需要安装 SheetMetal 插件（FreeCAD Addon Manager）。

### 基本钣金件

```python
# 折弯特征
bend = doc.addObject("SheetMetal::AddBend", "Bend")
bend.base = sketch_feature
bend.Angle = 90   # 折弯角度
bend.Radius = 1   # 折弯半径
bend.thickness = 2  # 板厚

# 展开
unfold = doc.addObject("SheetMetal::Unfold", "Unfold")
unfold.ActiveBody = body
```

**提示**: 钣金件通常先用 Part Design 建一个平板（Pad），再用 SheetMetal 添加折弯特征。

---

## 曲面建模（Surface）

### 从曲线生成曲面

```python
# 放样（Loft）
loft = doc.addObject("Part::Loft", "Loft")
loft.Sections = [sketch1, sketch2, sketch3]
loft.Solid = True    # False = 开放曲面，True = 实体
loft.Ruled = False   # True = 直纹面
loft.Closed = False  # True = 封闭放样

# 扫掠（Sweep）
sweep = doc.addObject("Part::Sweep", "Sweep")
sweep.Sections = [profile_sketch]
sweep.Spine = (path_sketch, ["Edge1"])
sweep.Solid = True
```

### 曲面填充

```python
fill = doc.addObject("Part::Filling", "Fill")
fill.Order = 0       # 0=G0, 1=G1, 2=G2 连续性
fill.MaxSeg = 9
```

---

## 自定义属性与元数据

### 添加自定义属性

```python
obj = doc.getObject("Body")
obj.addProperty("App::PropertyString", "PartNumber", "Info", "零件编号")
obj.PartNumber = "PN-2024-001"

obj.addProperty("App::PropertyFloat", "Weight", "Info", "重量 (kg)")
obj.Weight = 1.25

obj.addProperty("App::PropertyString", "Material", "Info", "材料")
obj.Material = "6061-T6 铝合金"
```

### 常用属性类型

| 类型 | 用途 |
|---|---|
| `App::PropertyString` | 文本 |
| `App::PropertyFloat` | 浮点数 |
| `App::PropertyInteger` | 整数 |
| `App::PropertyBool` | 布尔值 |
| `App::PropertyLength` | 长度（带单位） |
| `App::PropertyAngle` | 角度（带单位） |
| `App::PropertyEnumeration` | 枚举选项 |
| `App::PropertyLink` | 对象引用 |

---

## 宏与脚本最佳实践

### 参数化设计模式

```python
# 将关键尺寸集中管理
PARAMS = {
    "width":  50.0,   # mm
    "height": 30.0,   # mm
    "depth":  20.0,   # mm
    "fillet": 2.0,    # mm
    "hole_d": 8.0,    # mm
}

def build_part(doc, p):
    body = doc.addObject("PartDesign::Body", "Body")
    sketch = create_sketch(doc, body, "XY_Plane")
    sk_rectangle(sketch, 0, 0, p["width"], p["height"])
    close_sketch(sketch)
    pad(doc, sketch, p["depth"])
    doc.recompute()
    return body
```

### 异常处理

```python
def safe_export(shape, path):
    try:
        shape.exportStep(path)
        return True
    except Exception as e:
        print(f"导出失败 ({path}): {e}")
        # 尝试修复 Shape
        try:
            repaired = shape.removeSplitter()
            repaired.exportStep(path)
            print("修复后导出成功")
            return True
        except Exception as e2:
            print(f"修复后仍失败: {e2}")
            return False
```

### 批量生成

```python
import itertools

def batch_generate(doc, param_grid, output_dir):
    """从参数网格批量生成零件并导出"""
    keys = list(param_grid.keys())
    for values in itertools.product(*param_grid.values()):
        params = dict(zip(keys, values))
        name = "_".join(f"{k}{v}" for k, v in params.items())
        build_part(doc, params)
        obj = doc.getObject("Body")
        obj.Shape.exportStep(f"{output_dir}/{name}.step")
        # 清理，准备下一个
        doc.removeObject(obj.Name)
```
