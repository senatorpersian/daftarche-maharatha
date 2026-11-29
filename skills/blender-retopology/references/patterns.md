# Retopology Patterns Reference

Detailed patterns for edge reduction, pole placement, and island connection.

## Edge Reduction Patterns

### 4-to-2 Pattern (Most Common)

Reduces 4 edge loops to 2 using triangular poles:

```
    |   |   |   |        |       |
====+===+===+===+====  ==+===+===+==
    |   |   |   |        | \ / |
----+---+---+---+----  --+--*--+--
    |   |   |   |        | / \ |
====+===+===+===+====  ==+===+===+==
    |   |   |   |        |       |
    
    Before (4)            After (2)
```

Use at: Finger-to-palm connections, toe-to-foot, where many cylinders merge.

### 3-to-1 Pattern

Reduces 3 edge loops to 1:

```
   |   |   |          |
===+===+===+===    ===+===
   | \ | / |          |
---+---*---+---    ---+---
   | / | \ |          |
===+===+===+===    ===+===
   |   |   |          |
   
   Before (3)      After (1)
```

Use at: Triangular convergence points, tip terminations.

### 2-to-1 Pattern (Simple Merge)

```
   |   |            |
===+===+===      ===+===
   | \ |            |
---+---*---      ---+---
   | / |            |
===+===+===      ===+===
   |   |            |

  Before (2)     After (1)
```

Use at: Loop terminations, edge-of-mesh simplification.

## Circle Fill Patterns

### 6-Edge Circle

```
    +---+
   / \ / \
  +---*---+
   \ / \ /
    +---+
```

Center vertex with 6 quads radiating.

### 8-Edge Circle

```
  +---+---+
  |   |   |
  +---+---+
  |   |   |
  +---+---+
```

Grid pattern, no center pole needed.

### 10+ Edge Circle

```
    +---+---+
   / \     / \
  +   +---+   +
  |   |   |   |
  +   +---+   +
   \ /     \ /
    +---+---+
```

Combination of grid center with radial outer quads.

## Pole Placement Guidelines

**5-pole** (5 edges meeting): Adds curvature, use for convex features
**3-pole** (3 edges meeting): Removes edge loops, use for terminations

### Anatomical Pole Locations

| Location | Pole Type | Purpose |
|----------|-----------|---------|
| Eye corners | 5-pole | Allows eyelid loop |
| Mouth corners | 5-pole | Enables lip loop |
| Nostril | 3/5-pole pair | Nostril loop definition |
| Elbow inner | 5-pole | Deformation support |
| Knee back | 5-pole | Deformation support |
| Finger base | 4-to-2 pattern | Finger-palm transition |

## Head Topology Islands

Standard head breakdown:

```
+------------------+
|    SKULL CAP     |  (connects to face at hairline)
+------------------+
|                  |
|    FACE MASK     |  (main facial features)
|  +----+  +----+  |
|  |EYE |  |EYE |  |  (eye islands)
|  +----+  +----+  |
|     +------+     |
|     | NOSE |     |  (nose island)
|     +------+     |
|    +--------+    |
|    | MOUTH  |    |  (mouth island with inner loops)
|    +--------+    |
+------------------+
|      NECK        |  (cylinder, connects to body)
+------------------+
```

## Hand Topology Islands

Standard hand breakdown:

```
                FINGERS (4 × 8 edges each = 32 total)
                   |  |  |  |
                   v  v  v  v
               +--+--+--+--+--+
               |  |  |  |  |  |
4-to-2 zone -> +--+--+--+--+--+  <- reduce to ~18
               |              |
               |    PALM      |
               |              |
               +--+--+--+--+--+
               |     |        |
            THUMB    WRIST (cylinder to arm)
         (8 edges)  (matches arm)
```

## Loop Flow Principles

### Animation-Critical Loops

These loops must remain unbroken for good deformation:

- **Elbow loop**: Continuous around joint
- **Knee loop**: Continuous around joint
- **Shoulder loop**: Encircles deltoid insertion
- **Hip loop**: Follows leg socket
- **Neck loop**: Continuous collar line
- **Wrist loop**: Perpendicular to arm
- **Ankle loop**: Perpendicular to leg

### Edge Loop Direction

- **Limbs**: Loops perpendicular to bone direction
- **Joints**: Extra loops AT joint line (not between)
- **Face**: Follow muscle directions
- **Torso**: Horizontal bands + vertical center line

## Density Guidelines

Minimum edge loops for deformation:

| Area | Minimum Loops | Notes |
|------|--------------|-------|
| Elbow | 3 | 1 at joint, 1 each side |
| Knee | 3 | 1 at joint, 1 each side |
| Shoulder | 3-4 | Complex rotation |
| Finger joints | 2 per joint | Per knuckle |
| Spine | 5-8 | Depends on bend range |
| Neck | 2-3 | For head rotation |

## Quick Reference: Edge Count Matching

When connecting islands with different edge counts:

| Island A | Island B | Pattern Needed |
|----------|----------|----------------|
| 8 | 8 | Direct connect |
| 8 | 6 | 1× 2-to-1 |
| 8 | 4 | 1× 4-to-2 |
| 12 | 8 | 1× 4-to-2 |
| 16 | 8 | 2× 4-to-2 |
| 32 | 18 | Multiple 4-to-2 in sequence |

Formula: `(A - B) / 2` = number of 2-to-1 reductions needed
