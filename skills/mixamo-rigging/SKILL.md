---
name: mixamo-rigging
description: Auto-rig a Blender-generated humanoid character via Mixamo (mixamo.com) using the Playwright browser MCP, then apply and download motion-captured animations as FBX for Unity. Requires the user to log in with their own Adobe ID — I never handle passwords.
metadata:
  type: workflow
  domain: blender, unity
  triggers: mixamo, rig, auto-rig, skeleton, animate character, walk cycle, apply animation, rig humanoid
  related-skills: character-artist, character-archetypes, unity-character-import
---

# Mixamo Auto-Rigging (via Playwright)

Mixamo (mixamo.com, Adobe) auto-fits a human skeleton to an uploaded humanoid mesh and lets you apply motion-captured animations, exporting a rigged + animated FBX for Unity. This skill drives Mixamo through the **Playwright MCP browser**.

## Hard constraints
- **Login is the user's job.** Mixamo requires an Adobe ID. Navigate to the login page and hand off; the user types their password in the browser window. Never ask for, read, or store credentials.
- **Mesh must be humanoid**, T-pose or A-pose, single mesh, clean silhouette. Quadrupeds/creatures fail → for those use Blender Rigify instead.
- **Mixamo's 3D viewer is flaky for automation.** The upload/auto-rig/download form steps are reliable; the in-browser character preview is not. Prefer the form/button flow; hand off to the user for marker confirmation if the preview hangs.
- **Export "FBX for Unity."** Skin "Mixamo" for a single rig, or "Humanoid" if you'll re-target in Unity.

## Prerequisites on the Blender side (before upload)
1. Single mesh, arms ~45° (A-pose) or 90° (T-pose), feet flat at z=0, facing forward. No huge accessories that break the silhouette.
2. Apply transforms (location/rotation/scale) before export.
3. Export FBX via `execute_blender_code`:
   ```python
   bpy.ops.export_scene.fbx(
       filepath=r"D:\MixamoUpload\char.fbx",
       use_selection=True,
       apply_scale_options='FBX_SCALE_ALL',
       bake_anim=False,
       mesh_smooth_type='FACE')
   ```
   Keep the path ASCII and short.

## Playwright workflow
1. `browser_navigate` → `https://www.mixamo.com/`.
2. Dismiss the cookie banner if present (click "Don't Enable" — minimal cookies).
3. If "Log In" is visible → **user is not logged in**. Click "Log In" → Adobe ID page opens → **hand off to the user to log in.** Resume when the snapshot shows the logged-in state (account chip replaces "Log in", "My Characters" visible).
4. Go to **Characters** → click **"Upload a character"**. File chooser opens → `browser_file_upload` with the absolute path to the FBX.
5. Wait for upload + auto-rig ("Rigging..."). The rigger then shows marker points (chin, wrists, elbows, knees, groin, feet). For automation, accept defaults and click **Next** / **Confirm**. If a step hangs, hand off to the user to confirm markers manually, then resume.
6. Character appears in "My Characters". Switch to **Animations** → search/select (Idle, Walk, Run, Jump, Wave…). Toggle **In Place** for movement animations so the character doesn't translate (better for Unity root-motion control).
7. **Download** → Format **"FBX for Unity"**, Skin **"Mixamo"** (or "Humanoid"), Frames: first export **"Including mesh"** (master, carries mesh+rig); per-animation exports use **"Without skin"** (just the clip) to keep Unity small. Save to `D:\MixamoDownload\<name>_<anim>.fbx`.
8. Repeat 6–7 for each animation. Keep ONE master (mesh+rig+idle) + N per-anim clips (no skin).

## Unity handoff
Pass the downloads to the `unity-character-import` skill: master → `Assets/Models/`, per-anim → `Assets/Animations/`, build the Animator Controller.

## When Mixamo automation fails
- 3D preview never loads / markers won't confirm → hand the step to the user; they click through in the same browser window, you resume after.
- Session expired mid-flow → re-navigate, user logs in again.
- Non-humanoid character → abandon Mixamo; use Blender Rigify or AccuRIG (manual desktop app).