# Amio3D — Current State & Handoff Truth

- **Project Name:** Amio3D (MIT License, Omio Rahman, 2026)
- **Stack:** Python, `glfw`, `moderngl`, `numpy` (planned: `pybullet`)
- **Graphics Target:** OpenGL 3.3 Core; Windows, Linux, integrated GPUs, and cyberdeck hardware
- **Editor Rule:** Custom ModernGL UI (no Dear ImGui)

## Ground Rule for Humans & AI
Assume **every file not explicitly listed as implemented below is empty**. Do not claim a subsystem works until its contract and test pass.

## Implemented / Shared So Far
- `main.py` — v0.1 bootstrap spinning colored cube (`try/finally` cleanup).
- Root smoke test (`test_engine.py` placeholder) — verifies GLFW, ModernGL, NumPy, and GL renderer/vendor strings.
- `engine/geometry/primitives.py` — space-indented generator (`position 3 + normal 3 + uv 2`, `float32`); 12 shapes + `circle_points` (line-strip data, not a `Mesh`).
- `engine/geometry/__init__.py` — empty package marker.
- `engine/rendering/mesh.py` — VBO/VAO wrapper for `"3f 3f 2f"`.
- `shaders/3d.vert` & `shaders/3d.frag` — `model` + `mvp` uniforms, normal matrix transform, ambient + directional diffuse lighting.
- Root validator & scene sketch (`test_primitives.py`, `test_scene_sketch.py` placeholders) — validator checks shape/layout; scene sketch is an incomplete draft and needs import/loop/matrix wiring.
- primitives
- mesh
- renderer(incomplete)

## Architecture Tree (Kept Intact; Unmarked = Empty Stub)
Amio3D/
├── main.py
├── test_engine.py
├── test_primitives.py
├── test_scene_sketch.py
├── requirements.txt
├── docs/
│   ├── HANDOFF_STATE.md
│   ├── ENGINE_DESIGN.md
│   └── MILESTONE_PLAN.md
├── engine/
│   ├── core/ (application.py, engine.py, scene.py, game_object.py, component.py, transform.py)
│   ├── platform/ (window.py, input.py)
│   ├── rendering/ (renderer.py, camera.py, shader.py, mesh.py, material.py, render_batch.py, frustum_culling.py, lighting.py)
│   ├── geometry/ (__init__.py, primitive_factory.py, primitives.py, cube.py, sphere.py, plane.py, cylinder.py, cone.py, capsule.py)
│   ├── physics/ (physics_world.py, rigidbody.py, collider.py)
│   ├── particles/ (particle.py, emitter.py, particle_system.py)
│   ├── resources/ (asset_manager.py, texture_loader.py, model_loader.py, resource_cache.py)
│   └── profiling/ (profiler.py, hardware_detector.py, memory_monitor.py, performance_budget.py, warnings.py)
├── editor/ (editor.py, viewport.py, ui_renderer.py, ui_element.py, panel.py, button.py, label.py, text_input.py, font.py, hierarchy.py, inspector.py, asset_browser.py, menu_bar.py)
├── shaders/ (3d.vert, 3d.frag, ui.vert, ui.frag)
├── projects/demo/ (project.json, scenes/demo.json, assets/)
└── tests/ (test_geometry.py, test_scene.py, test_performance.py)

## Open Debt
- Add `__init__.py` to `engine/`, `engine/rendering/`, and `engine/core/` as those packages are activated.
- Align root test imports to `engine.geometry.primitives` and `engine.rendering.mesh`.
- Clamp `icosphere` `asin` input; normalize `cone` tip normal; guard `Mesh.release()` against double/partial cleanup.
