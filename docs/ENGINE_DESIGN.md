# Amio3D — Engine Design & Contracts

## 1. Coordinate & Math Contracts
- **Units:** Meters (world space), degrees at public APIs unless noted, radians inside trig helpers.
- **Matrix convention:** Document row-major vs. column-major upload in one place; keep transpose/upload logic inside `renderer.py` / `shader.py`, not scattered in scenes.
- **Safety:** Guard zero-length vectors in normalization; handle `width == 0 or height == 0` framebuffers without crashing.

## 2. Geometry & Mesh Contract
- **Single source of truth:** `engine/geometry/primitives.py` produces `(N, 8)` `float32` triangle buffers (`pos3, norm3, uv2`).
- **Factory rule:** `primitive_factory.py` wraps `primitives.py` first. Keep `cube.py`–`capsule.py` as stubs or re-exports until shape-specific logic justifies splitting.
- **Mesh lifecycle:** Decouple VAO creation from single-shader assumptions before adding shadow, outline, or UI passes.

## 3. Subsystem Boundaries
- **Platform (`window.py`, `input.py`):** Owns GLFW lifecycle, framebuffer size, key/mouse deltas. No GL draw calls.
- **Rendering (`shader.py`, `camera.py`, `renderer.py`):** Owns shader compilation/uniforms, view/projection math, depth/clear state, and draw submission.
- **Core (`transform.py`, `game_object.py`, `scene.py`):** Owns TRS matrices, entity composition, and update/render dispatch.
- **Physics (`physics_world.py`):** Fixed-timestep PyBullet step; syncs transforms cleanly without leaking solver state into `Mesh`.
- **Editor (`viewport.py`, `ui_renderer.py`):** Renders 3D scene into an offscreen framebuffer/texture first; composites UI quads afterward so depth/scissor state never bleeds.

## 4. Integrated GPU & Cyberdeck Guardrails
- Measure frame time and `GL_RENDERER` early.
- Cache shaders, textures, and buffers (`resource_cache.py`); avoid per-frame allocations in the render loop.
- Move heavy matrix inversions off hot fragment paths where practical.