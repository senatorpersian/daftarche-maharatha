---
name: blender-retopology
description: Manual retopology workflow guidance for Blender MCP. Use when user requests retopology, topology cleanup, low-poly conversion, mesh optimization for animation/games, quad remeshing, edge flow correction, or topology island creation. Triggers on phrases like "using BlenderRetopology skill", "retopologize", "retopo", "reduce polycount", "low poly version", "clean topology", "edge loops", "quad mesh", "topology islands", "animation-ready mesh", "game-ready mesh", or when working with sculpted models that need optimization for export or animation.
---

# Blender Retopology Skill

Manual retopology methodology for creating clean, animation-ready quad meshes from high-poly sculpts via Blender MCP.

## Core Principle

All retopology reduces to three shapes: **Circles**, **Rectangles**, and **Cylinders**. Master these and you can retopologize anything.

## Setup Sequence

Execute in order before retopologizing:

1. **Backup**: Duplicate model (Shift-D), hide in disabled collection
2. **Decimate**: Add decimate modifier, ratio 0.05-0.15 (target ~200k-500k polys), apply
3. **Isolate**: Hide all but target piece (work piece-by-piece)
4. **Create retopo plane**: Add plane, scale small, position at starting location
5. **Shrinkwrap modifier**: Add to plane with these settings:
   - Mode: Project
   - Axis: Negative + Positive
   - Target: decimated mesh
6. **Snap settings**: Face project ON, "Project Individual Elements" ON
7. **Mirror modifier** (if applicable): Add with Clipping ON
8. **Visibility**: New material with distinct viewport color

## The Three Shapes

### Circle (Caps, Fingers, Cylindrical Features)

Fill circles maintaining even edge count for clean loop cuts:

| Edges | Fill Method |
|-------|-------------|
| 6 | Triangle fan with center vertex |
| 8 | Grid fill or manual quad pattern |
| 10+ | Radial quad fill to center |

**Key rule**: Always even edge count. Raised circle centers = fingers, horns, tentacles.

### Rectangle (Flat Fills, Connectors)

Fill by loop cutting in both directions. Rectangles are circles-in-disguise for topology purposes.

### Cylinder (Body Parts, Limbs)

Circle caps + rectangular body. Extend circles into cylinders for torso, limbs, neck.

## Topology Islands Strategy

1. **Visualize edge flow**: Imagine drawing contour lines on model
2. **Identify major features**: Each becomes an island (face, body, hands, ears)
3. **Start with fewest quads possible**: Easier to add detail than remove
4. **Islands within islands**: Sub-features (mouth inside face island)

## Connecting Islands: The 4-to-2 Pattern

When islands have mismatched edge counts, use pole-based reduction patterns:

```
32 edges (4 fingers × 8) → 18 edges (hand)

Step 1: Connect finger islands horizontally
Step 2: Apply 4-to-2 pattern at joints
Step 3: Verify loop cuts flow correctly
```

Pattern placement rules:
- Place poles where detail increase needed (elbows, knees)
- Use knife tool to add edge loops for deformation zones
- Let unnecessary loops "run into the void" (terminate at edges)

## Loop Cut Validation

**Good topology**: Loop cuts add detail locally without propagating elsewhere.

Test: Can you add loop cuts to increase detail on one part without adding polys where you don't need them?

- ✓ Loop stays within island or terminates cleanly
- ✗ Loop propagates across entire mesh

## Smoothing Workflow

After rough retopology:

1. **Apply + re-add shrinkwrap**: Smoothing operates before modifier
2. **LoopTools "Space"**: Even out vertex distribution along edges
3. **Sequence**:
   - Space the boundary loops first
   - Space center lines
   - Select all, deselect spaced verts
   - Vertex → Smooth Vertices (adjust settings)
4. **Final shrinkwrap**: Re-project smoothed mesh

## MCP Operation Mapping

When instructing Blender MCP, map operations to available functions:

| Retopo Task | MCP Approach |
|-------------|--------------|
| Create base plane | Object creation + transform |
| Add shrinkwrap | Modifier add with parameters |
| Extrude edges | Mesh edit mode operations |
| Loop cut | Edge subdivision tools |
| Smooth vertices | Vertex smooth with iterations |
| Apply modifier | Modifier apply function |

## Common Issues

| Problem | Solution |
|---------|----------|
| Shrinkwrap creates spikes | Extrude with snap OFF, then re-enable |
| Loop cuts affect other areas | Topology needs island separation |
| Uneven vertex spacing | LoopTools Space before smooth |
| Triangles blocking loop cuts | Merge to quads or fill with quads |
| Mesh doesn't stick to surface | Check shrinkwrap target, snap settings |

## Workflow Checklist

Before starting:
- [ ] Original backed up and hidden
- [ ] Decimated copy created
- [ ] Working piece-by-piece

During retopology:
- [ ] Starting with minimal quads
- [ ] Maintaining even edge counts on circles
- [ ] Thinking about loop cuts at each step
- [ ] Islands clearly defined

Before finishing:
- [ ] Shrinkwrap applied and re-added for smoothing
- [ ] Vertices spaced evenly
- [ ] Global smooth applied
- [ ] Loop cuts verified on final mesh

## Reference

See `references/patterns.md` for detailed edge reduction patterns and pole placement diagrams.
