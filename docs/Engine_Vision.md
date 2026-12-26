# Amio3D — Engine Vision

**Version:** 1.0
**Year:** 2026
**Author:** Omio Rahman
**License:** MIT

---

## 1. Project Overview

Amio3D is a lightweight, modular, Python-driven 3D game engine designed to make 3D game development accessible on modest hardware.

The project aims to provide a complete development environment with a shared engine foundation, an integrated custom editor, procedural geometry tools, rendering, physics, asset management, scripting and game-building capabilities.

Amio3D prioritises simplicity, performance, modularity and accessibility rather than attempting to reproduce the complexity of large commercial engines.

The engine will be developed primarily with Python, GLFW, ModernGL, NumPy and OpenGL 3.3 Core.

Its architecture will allow developers to use the engine through Python code while also providing a visual editor for creating, editing, testing and managing projects.

## 2. Core Philosophy

Amio3D follows these principles:

### Lightweight by design
The engine should avoid unnecessary dependencies, heavyweight frameworks and features that impose excessive hardware requirements.

### Modular architecture
Engine systems should have clearly defined responsibilities and should be independently testable.

### Python-driven development
Python should remain the primary language for engine development, game logic, scripting and developer-facing tools.

### Integrated workflow
The editor and game runtime should share the same underlying engine systems rather than becoming separate, incompatible applications.

### Accessible hardware
The engine should prioritise compatibility with modest desktop and laptop hardware, including integrated graphics where practical.

### Practical functionality
Features should solve actual development problems. Complexity should not be introduced simply to imitate larger engines.

### Expandability
The architecture should support future improvements without requiring unnecessary rewrites of existing systems.

## 3. Technology Foundation

The initial technology foundation is:

| Technology | Responsibility |
|---|---|
| Python | Engine, tools and game scripting |
| GLFW | Window creation and input handling |
| ModernGL | OpenGL rendering interface |
| NumPy | Mathematical and numerical operations |
| OpenGL 3.3 Core | Graphics compatibility baseline |
| PyBullet | Optional initial physics backend |

The engine should avoid making heavyweight or platform-specific dependencies mandatory unless a feature genuinely requires them.

Additional libraries may be introduced when justified by a specific subsystem.

## 4. Rendering and Graphics

Amio3D will provide a modular 3D rendering system.

Planned capabilities include:

- 3D mesh rendering.
- Perspective and orthographic cameras.
- Transform and matrix operations.
- Materials and texture support.
- Diffuse and ambient lighting.
- Directional and multiple light sources.
- Shadow rendering.
- Framebuffers and render targets.
- Basic post-processing.
- Mesh batching and draw-call optimisation.
- Frustum and distance-based culling.
- Level of Detail (LOD).
- Debug rendering.
- Performance monitoring.

The initial rendering foundation will target OpenGL 3.3 Core.

Advanced graphics features will be introduced incrementally and will not be mandatory for basic projects.
### Visibility and Level of Detail

The initial OpenGL 3.3 implementation will use CPU-side
visibility calculations.

- Frustum culling using bounding spheres or AABBs.
- Distance-based visibility culling.
- Distance or screen-size-based LOD selection.
- LOD hysteresis to prevent rapid switching.
- Optional occlusion-query support where practical.

GPU-driven compute culling is not part of the OpenGL 3.3 baseline.

Culling and LOD may initially be implemented within existing
rendering modules and separated into dedicated modules when
their responsibilities justify it.

## 5. Geometry and Procedural Modelling

Geometry creation should be one of Amio3D's accessible features.

The engine will provide:

- Basic geometric primitives.
- Procedural mesh generation.
- Custom mesh construction.
- Mesh normal generation and recalculation.
- Smooth and flat shading support.
- UV coordinate generation.
- Tangent generation for normal mapping.
- Procedural terrain generation.
- Road and environment generation.
- Geometry validation and inspection.

The geometry system should maintain a consistent mesh-data format and avoid duplicated implementations.

Additional modelling functionality should extend the existing geometry system rather than fragment it unnecessarily.

## 6. Materials, Textures and Baking

Amio3D should support practical asset workflows from external modelling applications such as Blender.

Planned capabilities include:

- Diffuse and albedo textures.
- Normal maps.
- Emission maps.
- Vertex colours.
- Material properties.
- UV mapping.
- Multiple UV channels where required.
- Imported materials.
- Baked lighting and ambient occlusion textures.

Offline baking should be prioritised over expensive real-time baking.

The engine should be able to consume assets prepared in Blender without requiring developers to recreate their materials and lighting entirely inside Amio3D.
### Runtime and Offline Baking

Amio3D will primarily consume baked assets at runtime.

Heavy baking operations, including lightmap generation,
ambient occlusion baking and other offline processing,
should be handled by external tools or optional editor tools.

Optional baking utilities may eventually be provided under
`tools/baking.py`.

Runtime rendering should focus on efficiently consuming
the resulting textures, UV coordinates and vertex data.

## 7. Model and Asset Management

The engine should support importing and managing external assets.

Planned capabilities include:

- 3D model importing.
- glTF and GLB support.
- Texture loading.
- Material loading.
- Audio asset loading.
- Resource caching.
- Asset databases.
- Resource references.
- Asset inspection and organisation.

Imported models should follow a predictable internal representation that integrates with the renderer and scene system.

## 8. Scene and Object System

Amio3D will use a scene-based architecture.

The core object system should support:

- Scenes.
- Game objects.
- Components.
- Transforms.
- Parent-child relationships.
- Object creation and destruction.
- Scene management.
- Object selection.
- Component attachment.
- Scene loading and saving.

The object and component architecture should remain understandable and flexible without introducing unnecessary abstraction.

## 9. Physics and Collision

Amio3D will provide a modular physics system.

Planned capabilities include:

- Physics worlds.
- Rigid bodies.
- Colliders.
- Collision detection.
- Collision response.
- Physics materials.
- Gravity.
- Basic character interaction.
- Fixed-timestep physics updates.

The initial implementation may use PyBullet as an optional physics backend.

Physics should remain modular so alternative implementations can be considered in the future.

## 10. Animation and Particles

The engine should eventually support common animation and visual-effect workflows.

Planned animation capabilities include:

- Skeletal structures.
- Skeletons and bones.
- Animation clips.
- Keyframes.
- Animation playback.
- Basic animation blending.
- Particle emitters.
- Particle systems.
- Particle rendering.

These systems should be introduced after the foundational scene, mesh and rendering systems are stable.

## 11. Audio

Amio3D should eventually provide an integrated audio system.

Planned capabilities include:

- Audio device management.
- Audio sources.
- Audio listeners.
- Sound playback.
- Volume control.
- Spatial audio.
- Basic audio management.

Audio should be modular and should not impose unnecessary dependencies on projects that do not use it.

## 12. Scripting and Game Logic

Python will be the primary game-logic language.

The scripting system should support:

- Game scripts.
- Script attachment to objects.
- Access to engine functionality.
- Input handling.
- Object interaction.
- Scene interaction.
- Runtime script management.

The scripting API should be documented and consistent so that developers can build games without needing to modify the engine's internal code.

## 13. Integrated Editor

Amio3D will include a custom integrated editor built on the same engine foundation.

The editor should provide a practical environment for creating and managing 3D projects.

Planned editor functionality includes:

- Project creation and management.
- 3D scene viewport.
- Object hierarchy.
- Object selection.
- Inspector panel.
- Transform controls and gizmos.
- Asset browser.
- Material editing.
- Scene management.
- Console and debugging tools.
- Performance monitoring.
- Undo and redo.
- Play and stop controls.

The editor will use GLFW and the engine's rendering foundation.

It will not depend on Dear ImGui, Qt or another heavyweight GUI framework as a mandatory requirement.

The editor interface will be developed incrementally, with usability and responsiveness prioritised over unnecessary visual complexity.

## 14. Serialization and Project Management

Projects and scenes should be portable and understandable.

Planned functionality includes:

- Project configuration.
- Scene serialization.
- Object and component serialization.
- Resource references.
- Asset organisation.
- Project settings.
- Versioned project formats.
- Reliable save and load operations.

Project files should be designed with future compatibility and maintainability in mind.

## 15. Profiling and Performance

Performance should be considered throughout development rather than added only at the end.

Planned monitoring capabilities include:

- Frames per second.
- Frame time in milliseconds.
- Minimum and maximum frame times.
- Performance statistics.
- Draw-call counts.
- Visible and culled object counts.
- Active LOD information.
- Memory monitoring.
- Hardware information.
- Performance warnings.

Optimisation priorities include:

- Resource caching.
- Avoiding unnecessary per-frame allocations.
- Efficient mesh handling.
- Draw-call reduction.
- CPU-side visibility culling.
- Appropriate geometry complexity.
- Configurable rendering quality.

The engine should provide useful performance information without requiring expensive profiling tools.

## 16. Game Building and Distribution

Amio3D should eventually allow developers to turn projects into standalone games.

Planned capabilities include:

- Project validation.
- Build configuration.
- Asset collection.
- Runtime packaging.
- Standalone game execution.
- Windows and Linux distribution.

The initial focus will be on reliable desktop builds.

Additional platforms may be considered when the architecture and available dependencies support them.

## 17. Default Demonstration Asset — The Jiji

The Jiji will be Amio3D's recurring demonstration and test character.

It is a simple, static, humanoid action-figure-like mannequin with grasshopper-inspired styling.

Its design includes:

- Human male proportions.
- Lightweight, simplified geometry.
- Natural green colouring inspired by the grasshopper commonly heard chirping at night.
- Smooth plastic or toy-like appearance.
- Subtle insect-inspired armour details.
- No antennae.
- No complicated facial details.
- A-pose.
- No animation or rigging in its initial version.

The first implementation should be assembled using Amio3D's own geometric primitives.

The Jiji is a demonstration asset, not a mandatory engine feature.

It will provide a consistent character for testing geometry, transforms, materials, lighting, cameras, physics, importing and editor functionality as those systems develop.

Future static or rigged versions may be created if useful, but they are not requirements for the initial character.

## 18. Target Hardware and Compatibility

Amio3D prioritises practical compatibility with:

- Windows desktop computers.
- Linux desktop computers.
- Modest dedicated GPUs.
- Integrated graphics where supported.

The initial graphics baseline is OpenGL 3.3 Core.

The engine should avoid making ray tracing, Vulkan, hardware-intensive real-time global illumination or other advanced graphics technologies mandatory.

The long-term goal is to make small and medium-sized 3D projects practical on accessible hardware.

Performance expectations must be measured on real hardware rather than assumed.

## 19. Development Strategy

Amio3D will be developed incrementally.

The intended development order is:

1. Project foundation and graphics context.
2. Primitive geometry and mesh rendering.
3. Mathematics and transforms.
4. Camera and input.
5. Scene and object architecture.
6. Materials and textures.
7. Model importing and asset management.
8. Lighting, shadows and rendering improvements.
9. Physics and collision.
10. Animation and particles.
11. Serialization and integrated editor development.
12. Audio and scripting.
13. Profiling and optimisation.
14. Game building and distribution.
15. Stability, documentation and release preparation.

The exact milestone order may change when technical dependencies justify it.

Each milestone should have working, testable results before the project moves into unnecessary complexity.

## 20. Project Rules

The following rules govern Amio3D development:

1. Do not create modules solely because a feature appears in this vision.
2. Avoid duplicated functionality.
3. Prefer simple solutions when they satisfy the requirements.
4. Keep the runtime and editor based on shared engine systems.
5. Keep optional systems optional where practical.
6. Test new functionality before considering it complete.
7. Update the architecture when responsibilities or modules change.
8. Document significant technical decisions.
9. Distinguish planned functionality from implemented functionality.
10. Avoid rewriting working systems without a clear technical reason.
11. Avoid mandatory dependencies that require distro-specific
or AUR-only packages.

Prefer portable dependencies with documented installation
instructions for supported platforms.

## 21. Long-Term Goal

The long-term goal of Amio3D is to become a practical, lightweight and accessible 3D game development environment.

It should provide the essential systems required to create, edit, test and distribute 3D games while remaining understandable to developers who want to work with Python.

Amio3D is not intended to compete with large commercial engines by matching every advanced feature.

Its identity is built around a different goal:

**A complete, modular and lightweight 3D game engine that makes creating games with Python practical on modest hardware.**

EVENTUAL ARCHITECTURE ALINGMENT
engine/
└── rendering/
    ├── frustum_culling.py
    ├── culling.py          # Optional separation
    └── lod.py              # Optional separation

tools/
└── baking.py               # Optional offline utilities
