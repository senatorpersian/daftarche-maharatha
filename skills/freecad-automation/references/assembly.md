# Assembly 参考

## 目录
1. [装配方式选择](#装配方式选择)
2. [内置 Assembly 工作台](#内置-assembly-工作台)
3. [Part 工作台简单装配](#part-工作台简单装配)
4. [Placement 定位](#placement-定位)
5. [干涉检查](#干涉检查)

---

## 装配方式选择

| 方式 | 适用场景 | FreeCAD 版本 |
|---|---|---|
| 内置 Assembly | 需要运动约束的装配体 | 1.0+ |
| Assembly4 插件 | 需要 LCS（局部坐标系）定位 | 0.19+ |
| Part::Compound | 静态装配，无需约束 | 所有版本 |
| App::Link | 引用外部文件的轻量级装配 | 0.19+ |

**建议**: FreeCAD 1.0+ 优先使用内置 Assembly 工作台；老版本用 Part::Compound + Placement 手动定位。

---

## 内置 Assembly 工作台

### 创建装配体

```python
asm = doc.addObject("Assembly::AssemblyObject", "Assembly")
```

### 插入组件（通过 App::Link）

```python
# 从外部文件
linked_doc = App.openDocument("/path/to/part.FCStd")
link = doc.addObject("App::Link", "MyPart")
link.setLink(linked_doc.getObject("Body"))
link.Placement.Base = App.Vector(x, y, z)
asm.addObject(link)

# 从当前文档
link = doc.addObject("App::Link", "PartCopy")
link.setLink(doc.getObject("Body"))
asm.addObject(link)
```

### 约束/连接类型

| 类型 | FreeCAD 对象 | 说明 |
|---|---|---|
| 固定 | `Assembly::JointFixed` | 完全固定相对位置 |
| 旋转 | `Assembly::JointRevolute` | 允许绕轴旋转 |
| 滑动 | `Assembly::JointSlider` | 允许沿轴平移 |
| 圆柱 | `Assembly::JointCylindrical` | 旋转 + 平移 |
| 球 | `Assembly::JointBall` | 三自由度旋转 |
| 平面 | `Assembly::JointPlanar` | 沿平面移动 |

**注意**: 约束 API 在不同 FreeCAD 版本间差异较大。建议在 GUI 中先手动测试约束类型，确认 API 可用后再脚本化。

### 约束示例

```python
joint = doc.addObject("Assembly::JointFixed", "FixedJoint")
joint.Object1 = link1
joint.Object2 = link2
# 具体的面/边引用取决于版本
doc.recompute()
```

---

## Part 工作台简单装配

适用于不需要运动约束的静态组合。

### 化合物（Compound）

```python
shapes = [obj1.Shape, obj2.Shape, obj3.Shape]
compound = Part.makeCompound(shapes)
result = doc.addObject("Part::Feature", "Assembly")
result.Shape = compound
```

### 布尔合并（Fuse）

```python
fused = shape1.fuse(shape2)
result = doc.addObject("Part::Feature", "FusedAssembly")
result.Shape = fused
```

区别: Compound 保留各零件独立，Fuse 合并为单一实体。

---

## Placement 定位

### 基本定位

```python
obj.Placement = App.Placement(
    App.Vector(x, y, z),          # 位置 (mm)
    App.Rotation(yaw, pitch, roll) # 旋转 (度)
)
```

### Rotation 构造方式

```python
# 欧拉角 (偏航/俯仰/滚转，度)
rot = App.Rotation(yaw_deg, pitch_deg, roll_deg)

# 绕轴旋转
rot = App.Rotation(App.Vector(0, 0, 1), 45)  # 绕 Z 轴旋转 45°

# 四元数
rot = App.Rotation(q0, q1, q2, q3)
```

### 相对定位

```python
# 在现有位置基础上偏移
current = obj.Placement
offset = App.Placement(App.Vector(10, 0, 0), App.Rotation())
obj.Placement = offset.multiply(current)
```

---

## 干涉检查

```python
common = shape1.common(shape2)
interference_volume = common.Volume  # mm³
if interference_volume > 0.001:
    print(f"干涉! 体积 = {interference_volume:.3f} mm³")
```

### 批量干涉检查

```python
parts = [obj1, obj2, obj3]
for i in range(len(parts)):
    for j in range(i + 1, len(parts)):
        vol = parts[i].Shape.common(parts[j].Shape).Volume
        if vol > 0.001:
            print(f"{parts[i].Name} ↔ {parts[j].Name}: {vol:.3f} mm³")
```
