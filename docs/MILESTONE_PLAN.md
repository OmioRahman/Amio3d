# Amio3D — Milestone & Build Plan

Rule: **Finish one milestone's exit check before starting the next.** Keep `particles/`, `frustum_culling.py`, and full `text_input.py` parked until Milestone 4 passes.

## M0 — Hygiene & Imports (Done / Finalize)
- Confirm Amio3D naming everywhere.
- Add missing `__init__.py` markers; fix root test import paths; run `test_primitives.py`.
- **Exit check:** Zero `ImportError`, `IndentationError`, or `TabError`.

## M1 — Primitive Showroom Vertical Slice
- Build minimal `shader.py`, `camera.py` (static/orbit), and `renderer.py`.
- Wire `test_scene_sketch.py` to render the ground plane + all primitives at distinct positions and colors.
- **Exit check:** Window opens, all shapes are visible and unstacked, clean shutdown on close.

## M2 — Transforms, Camera Controls & GameObjects
- Implement `window.py`, `input.py`, `transform.py`, `game_object.py`, and `scene.py`.
- Add WASD + mouse look and per-object position/rotation/scale.
- **Exit check:** `main.py` is a thin launcher; scene renders from `Scene`.

## M3 — Offscreen Viewport & Minimal Editor
- Add `shaders/ui.vert`, `shaders/ui.frag`, `editor/viewport.py`, `editor/ui_renderer.py`, `panel.py`, and `button.py`.
- Add primitive spawn buttons and FPS/frame-time readout.
- **Exit check:** Scene renders inside viewport texture with working UI and no depth/clipping bugs.

## M4 — Scene I/O, Physics & Profiling
- Implement `asset_manager.py`, `resource_cache.py`, `projects/demo/scenes/demo.json` load/save.
- Add fixed-step `physics_world.py` + `profiling/hardware_detector.py` + `performance_budget.py`.
- **Exit check:** Demo scene loads, simulates, and logs frame budget on target Windows/Linux/cyberdeck hardware.