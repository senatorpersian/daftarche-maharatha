# Part Modeling 参考

## 目录
1. [Part Design 工作流](#part-design-工作流)
2. [Sketcher 几何元素](#sketcher-几何元素)
3. [Sketcher 约束](#sketcher-约束)
4. [Part Design 特征](#part-design-特征)
5. [Part 工作台几何体](#part-工作台几何体)
6. [Part 布尔运算](#part-布尔运算)

---

## Part Design 工作流

```
Document → Body → Sketch (on Plane) → Feature (Pad/Pocket/...) → 重复
```

### 基准面名称

| 名称 | 别名 | 法线方向 |
|---|---|---|
| `XY_Plane` | Top | Z 轴正方向 |
| `XZ_Plane` | Front | Y 轴负方向 |
| `YZ_Plane` | Right | X 轴正方向 |

### Body 创建

```python
body = doc.addObject("PartDesign::Body", "Body")
```

每个 Body 维护独立的特征树，所有 Part Design 特征必须属于某个 Body。

---

## Sketcher 几何元素

### addGeometry() 方法

| 几何类型 | 构造方式 | 参数 |
|---|---|---|
| 直线 | `Part.LineSegment(p1, p2)` | p1, p2: `App.Vector(x, y, 0)` |
| 圆 | `Part.Circle(center, normal, radius)` | center: Vector, normal: `App.Vector(0,0,1)`, radius: mm |
| 圆弧 | `Part.ArcOfCircle(circle, start_rad, end_rad)` | 角度为弧度 |
| B样条 | `Part.BSplineCurve()` | `.interpolate(points)` |

**注意**: 所有 2D 草图几何的 Z 坐标必须为 0。

### 构造线

```python
sketch.addGeometry(line, True)  # 第二个参数 True = 构造线
```

构造线不参与拉伸，仅用于辅助定位。

---

## Sketcher 约束

### Sketcher.Constraint() 参数格式

| 约束类型 | 创建方式 | 参数说明 |
|---|---|---|
| 固定点 | `Constraint("Fixed", geo_idx)` | geo_idx: 几何元素索引 |
| 重合 | `Constraint("Coincident", g1, pt1, g2, pt2)` | pt: 1=起点, 2=终点, 3=圆心 |
| 水平 | `Constraint("Horizontal", geo_idx)` | 线段水平 |
| 垂直 | `Constraint("Vertical", geo_idx)` | 线段垂直 |
| 相等 | `Constraint("Equal", g1, g2)` | 两几何长度/半径相等 |
| 对称 | `Constraint("Symmetric", g1, pt1, g2, pt2, sym_line, sym_pt)` | 关于对称线对称 |
| 相切 | `Constraint("Tangent", g1, g2)` | 两曲线相切 |
| 垂直约束 | `Constraint("Perpendicular", g1, g2)` | 两线垂直 |
| 距离 | `Constraint("Distance", g1, value)` | 线段长度 |
| 水平距离 | `Constraint("DistanceX", g1, pt1, g2, pt2, value)` | X 方向距离 |
| 垂直距离 | `Constraint("DistanceY", g1, pt1, g2, pt2, value)` | Y 方向距离 |
| 半径 | `Constraint("Radius", g1, value)` | 圆/弧半径 |
| 角度 | `Constraint("Angle", g1, g2, value_rad)` | 角度为弧度 |
| 锁定 | `Constraint("Lock", g1, pt1)` | 固定点的 X/Y 位置 |

### 点引用编号

- `1` = 起点 (StartPoint)
- `2` = 终点 (EndPoint)
- `3` = 圆心 (Centre)
- `-1` (geo_idx) = 原点
- `-2` (geo_idx) = X 轴

### 外部几何引用

```python
sketch.addExternal("Body", "Edge1")  # 引用 Body 上的边
# 引用后索引从 -3 开始递减
```

---

## Part Design 特征

### Pad（拉伸）

```python
pad = doc.addObject("PartDesign::Pad", "Pad")
pad.Profile = sketch
pad.Length = 10  # mm
pad.Type = 0     # 0=Dimension, 1=ToLast, 2=ToFirst, 3=ToFace
pad.Reversed = False
pad.Midplane = False  # True = 双向对称拉伸
pad.Length2 = 5       # Midplane=False 时的反向长度
```

| Type 值 | 含义 |
|---|---|
| 0 | 指定长度 (Dimension) |
| 1 | 到最后一个面 (ToLast) |
| 2 | 到第一个面 (ToFirst) |
| 3 | 到指定面 (ToFace) |

### Pocket（挖槽）

与 Pad 参数相同，但方向相反（去除材料）。

```python
pocket = doc.addObject("PartDesign::Pocket", "Pocket")
pocket.Profile = sketch
pocket.Length = 5
pocket.Type = 0  # 同 Pad；1=ThroughAll 贯穿
```

### Revolution（旋转体）

```python
rev = doc.addObject("PartDesign::Revolution", "Revolution")
rev.Profile = sketch
rev.Axis = (sketch, ["N_Axis"])  # 绕草图的某轴旋转
rev.Angle = 360  # 度
```

### Fillet（圆角）

```python
fillet = doc.addObject("PartDesign::Fillet", "Fillet")
fillet.Base = (body_feature, ["Edge1", "Edge2"])
fillet.Radius = 2  # mm
```

### Chamfer（倒角）

```python
chamfer = doc.addObject("PartDesign::Chamfer", "Chamfer")
chamfer.Base = (body_feature, ["Edge1"])
chamfer.Size = 1  # mm
chamfer.ChamferType = 0  # 0=Equal, 1=TwoDistances, 2=DistanceAngle
```

### LinearPattern（线性阵列）

```python
pattern = doc.addObject("PartDesign::LinearPattern", "LinPattern")
pattern.Originals = [feature]
pattern.Direction = (sketch, ["N_Axis"])
pattern.Length = 50   # 总跨度 mm
pattern.Occurrences = 5  # 包含原始实例的总数
```

### PolarPattern（环形阵列）

```python
pattern = doc.addObject("PartDesign::PolarPattern", "PolarPattern")
pattern.Originals = [feature]
pattern.Axis = (sketch, ["N_Axis"])
pattern.Angle = 360   # 度
pattern.Occurrences = 6
```

### Shell（抽壳）

```python
shell = doc.addObject("PartDesign::Thickness", "Shell")
shell.Base = (feature, ["Face1"])  # 移除的面
shell.Value = 2       # 壁厚 mm
shell.Reversed = False
```

---

## Part 工作台几何体

直接创建参数化几何体，无需 Body/Sketch。

| 函数 | 对象类型 | 关键参数 |
|---|---|---|
| `Part.makeBox(l, w, h)` | 长方体 | 长/宽/高 (mm) |
| `Part.makeCylinder(r, h)` | 圆柱体 | 半径/高度 (mm) |
| `Part.makeSphere(r)` | 球体 | 半径 (mm) |
| `Part.makeCone(r1, r2, h)` | 圆锥 | 底部/顶部半径, 高度 |
| `Part.makeTorus(r1, r2)` | 圆环 | 主半径/管半径 |

### 赋予 Shape 给文档对象

```python
shape = Part.makeBox(10, 20, 30)
obj = doc.addObject("Part::Feature", "MyBox")
obj.Shape = shape
```

---

## Part 布尔运算

```python
# 差集（减去）
result = shape1.cut(shape2)

# 并集（合并）
result = shape1.fuse(shape2)

# 交集（公共部分）
result = shape1.common(shape2)
```

布尔运算返回新的 `Part.Shape`，需赋给 `Part::Feature` 才能在文档中显示。

### Part 工作台布尔特征（参数化）

```python
cut = doc.addObject("Part::Cut", "Cut")
cut.Base = obj1
cut.Tool = obj2

fuse = doc.addObject("Part::Fuse", "Fuse")
fuse.Base = obj1
fuse.Shape2 = obj2

common = doc.addObject("Part::Common", "Common")
common.Base = obj1
common.Shape2 = obj2
```
