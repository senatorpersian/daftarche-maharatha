---
name: unity-character-import
description: "Import a rigged FBX (from Blender or Mixamo) into a Unity project — FBX import options, material extraction, rig config (Humanoid vs Generic), Animator Controller with clips, and a player prefab. Hybrid: I place files via filesystem; the Unity Editor GUI steps are done by you or UI automation (the Unity MCP here is read-only)."
metadata:
  type: workflow
  domain: unity
  triggers: import fbx, unity character, animator controller, humanoid rig, mixamo import, player prefab, unity materials
  related-skills: mixamo-rigging, unity-android-build, character-artist
---

# Unity Character Import

Bring a rigged + animated FBX into a Unity project as a playable character prefab.

## Tool reality check
The **Unity MCP available here is read-only** (`list_projects`, `list_files_in_project`, `read_file`) — it cannot import assets or build. So this skill is a **filesystem + Editor-GUI hybrid**:
- **Filesystem (I do):** drop FBX/textures into `<Project>/Assets/...`; Unity auto-imports on focus.
- **Editor GUI (you do, or UI automation):** import settings, rig config, Animator, prefab. I give exact click-paths.

## Step 1 — Place files (I do)
- Master FBX (mesh + rig + idle) → `Assets/Models/<CharName>.fbx`
- Per-animation FBX (no skin) → `Assets/Animations/<anim>.fbx` each
- Textures → `Assets/Textures/`
Find the project path via `mcp__unity__list_projects` / `list_files_in_project`.

## Step 2 — FBX import settings (Editor)
Select the master FBX in Project window → Inspector:
- **Model tab:** Scale Factor 1.0; Mesh Compression Off; Read/Write off unless scripts need it.
- **Rig tab:**
  - Mixamo "Humanoid" download → **Humanoid** (Unity re-targets to a standard muscle rig; best for mixing clips). Click **Configure** → confirm green (valid T-pose).
  - Mixamo "Mixamo"/Generic or non-humanoid → **Generic**; set the Avatar root bone. (Humanoid requires a human skeleton.)
- **Animations tab:** rename clips (Idle, Walk, Run, Jump). Toggle **Loop Time** on Idle/Walk/Run. Apply.

## Step 3 — Materials
Select FBX → **Materials** tab → **Extract Materials...** → `Assets/Materials/`. Assign textures (Albedo, Normal, Metallic). Unity 6.5 defaults to URP — use **Universal Render Pipeline/Lit**. For a mobile build, keep textures small (≤512 for body).

## Step 4 — Animator Controller
`Assets/Create/Animator Controller` → `AC_<CharName>`. Open it:
- Drag clips into the grid as states. **Idle** = default (orange).
- Parameters: `Speed` (float), `Grounded` (bool), `Jump` (trigger).
- Transitions: Idle→Walk on `Speed > 0.1`; Walk→Run on `Speed > 1.5`; any→Jump on `Jump`; back on exit time.
- For a first game, Idle↔Walk by Speed alone is enough.

## Step 5 — Player prefab
- Drag master FBX from Project into the Hierarchy.
- **Animator** component (auto with rig) → assign `AC_<CharName>`.
- Add **CharacterController** (kinematic movement) or **CapsuleCollider + Rigidbody** (physics).
- Apply to a folder → prefab. This is your player.

## Step 6 — C# controller (I write) → `Assets/Scripts/PlayerController.cs`
- Read input → `Animator.SetFloat("Speed", move)`.
- Move via `CharacterController.Move` or Rigidbody velocity.
- Jump → `Animator.SetTrigger("Jump")` + upward velocity.
- Mobile tap: `Input.GetMouseButtonDown(0)` works for touch.

## Mobile-specific
- Animator **Culling Mode: Cull Update Transforms** (perf).
- One skin + per-anim FBXs keeps the build small.
- Humanoid compresses better than Generic on mobile in most cases.

Hand off to `unity-android-build` for the APK.