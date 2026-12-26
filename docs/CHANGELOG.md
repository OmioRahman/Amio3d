# Amio3D — Changelog

All notable changes to Amio3D are documented here.

This project follows a milestone-based development approach. Entries describe implemented features, architectural changes, fixes, and validation results.

---

## [Unreleased] — 2026-12-26

### Added

- Implemented `engine/core/transform.py`.
  - Added position, rotation, and scale properties.
  - Added translation, rotation, and scale matrix generation.
  - Added combined transformation matrix generation.
  - Added methods for modifying position, rotation, and scale.
  - Public rotation values use degrees.

- Implemented `engine/rendering/camera.py`.
  - Added camera position and target.
  - Added forward, right, and up direction vectors.
  - Added view matrix generation.
  - Added perspective projection matrix generation.
  - Added camera movement and look-at methods.
  - Added framebuffer aspect-ratio updates.
  - Added basic validation for camera vectors and projection parameters.

- Implemented `engine/core/component.py`.
  - Added the base Component class.
  - Added component ownership through `game_object`.
  - Added component enabled state.
  - Added the `update(delta_time)` interface.

- Implemented and validated `engine/core/game_object.py`.
  - Added object naming and enabled state.
  - Added Transform ownership.
  - Added component attachment and removal.
  - Added component lookup by type.
  - Added per-frame component updates.

### Changed

- Updated `engine/rendering/renderer.py`.
  - Added project-root-relative shader directory resolution.
  - Added `draw_mesh(mesh, transform, camera, color)` interface.
  - Added `draw_mesh_matrices()` for direct matrix-based rendering.
  - Preserved perspective, look-at, identity, translation, scale, and rotation helper methods.
  - Preserved depth testing, frame clearing, shader uniform updates, and resource cleanup.

- Updated `test_scene_sketch.py`.
  - Integrated the new Camera and Transform systems.
  - Replaced manual model, view, and projection matrix handling with the new interfaces.
  - Preserved the primitive showcase, object positions, colours, ground plane, GLFW window, and cleanup logic.
  - Added camera aspect-ratio updates during framebuffer resizing.

- Improved `engine/rendering/mesh.py`.
  - Added vertex array validation.
  - Added float32 and contiguous-array handling.
  - Added protection against repeated or partial resource cleanup.
  - Added validation for empty and incorrectly formatted triangle meshes.

### Validated

- Primitive library: all 12 primitive mesh generators passed validation.
- Mesh module: import test passed.
- Transform: implementation test passed.
- Camera: implementation test passed.
- Renderer, Camera, Transform, and Mesh: integrated primitive showcase executed successfully.
- Component and GameObject: attachment, retrieval, update, and removal tests passed.
- GLFW and ModernGL rendering: primitive showcase displayed successfully with clean shutdown.

### Architecture Notes

- Established the Camera → Transform → Renderer → Mesh integration.
- Established the GameObject → Component relationship.
- Kept `engine/geometry/primitives.py` as the single source of truth for primitive geometry.
- Retained the lightweight GLFW and ModernGL approach.
- Continued targeting OpenGL 3.3 Core.
- Kept the custom editor direction: no Dear ImGui dependency.

### Not Yet Implemented

The following systems remain planned or incomplete:

- Scene management and scene lifecycle.
- GLFW window and input abstraction modules.
- WASD movement and mouse-look camera controls.
- Shader abstraction and material system.
- Render batching and advanced rendering.
- Physics integration with PyBullet.
- Resource and asset management.
- Particle systems.
- Profiling and hardware detection.
- Custom editor interface and viewport.
- Scene serialization and project management.
- Audio and scripting systems.

---

## [0.1] — Initial Foundation

### Added

- Established the Amio3D project structure.
- Added the initial Python, GLFW, ModernGL, and NumPy technology stack.
- Added the initial `main.py` bootstrap with a spinning coloured cube.
- Added initial GLFW and ModernGL context creation.
- Added OpenGL 3.3 Core rendering foundation.
- Added initial vertex and fragment shaders.
- Established the primitive geometry vertex format:
  - Position: 3 floats.
  - Normal: 3 floats.
  - UV coordinates: 2 floats.
  - Total: 8 float32 values per vertex.
- Added the initial GPU Mesh wrapper.
- Added the primitive geometry library.
- Added initial smoke tests and primitive validation scripts.
- Established the initial architecture and milestone documentation.

### Design Decisions

- MIT License.
- Lightweight Python-based engine architecture.
- GLFW for window and input infrastructure.
- ModernGL for graphics rendering.
- NumPy for numerical and transformation operations.
- OpenGL 3.3 Core as the graphics target.
- PyBullet planned for future physics integration.
- Custom ModernGL-based editor UI rather than Dear ImGui.

---

## Versioning Notes

Amio3D is currently under active development.

The `Unreleased` section records changes made during ongoing development. Version numbers will be assigned when meaningful development milestones are completed and validated.

Features listed under future work must not be considered implemented until their corresponding tests and milestone exit checks pass.
