# Amio3D — Development History

This document records the development workflow, important commands, implementation checks, and validation performed during Amio3D development.

**Project:** Amio3D
**Developer:** Omio Rahman
**License:** MIT
**Development period:** December 2026

---

## 1. Development Environment

- Operating system: Manjaro Linux
- Language: Python
- Graphics API: OpenGL 3.3 Core
- Windowing: GLFW
- Rendering: ModernGL
- Mathematics: NumPy
- Python virtual environment: `gameenv2`

Activate the development environment from the project root:

```bash
source gameenv2/bin/activate
```

---

## 2. Initial Project Execution

Run the initial engine bootstrap:

```bash
python main.py
```

Run the engine environment smoke test:

```bash
python test_engine.py
```

Inspect the project directory:

```bash
ls
```

Inspect the project location:

```bash
pwd
```

Inspect the engine architecture:

```bash
find engine -maxdepth 3 -type f | sort
```

---

## 3. Geometry Validation

Run the primitive geometry validator:

```bash
python test_primitives.py
```

**Result:** All 12 primitive generators passed validation.

The geometry system uses a consistent vertex format:

- Position: 3 floats
- Normal: 3 floats
- UV coordinates: 2 floats
- Data type: `float32`

---

## 4. Rendering and Mesh Checks

Verify the Mesh module imports:

```bash
python -c "from engine.rendering.mesh import Mesh; print('Mesh module imports OK')"
```

Verify the Renderer, Camera, and Transform imports:

```bash
python -c "from engine.rendering.renderer import Renderer; from engine.rendering.camera import Camera; from engine.core.transform import Transform; print('Renderer integration imports OK')"
```

**Result:** Import checks passed.

---

## 5. Transform Validation

Test Transform construction and matrix generation:

```bash
python -c "from engine.core.transform import Transform; t = Transform(position=(2, 3, 4), rotation=(0, 45, 0)); print(t.get_matrix()); print('Transform OK')"
```

Check model, view, and projection matrix dimensions:

```bash
python -c "from engine.rendering.camera import Camera; from engine.core.transform import Transform; c=Camera(); t=Transform(position=(1,2,3)); print('Model:',t.get_matrix().shape); print('View:',c.get_view_matrix().shape); print('Projection:',c.get_projection_matrix().shape); print('Integration OK')"
```

**Result:** Transformation and camera matrix checks passed.

---

## 6. Camera Validation

Test camera construction and matrix generation:

```bash
python -c "from engine.rendering.camera import Camera; c = Camera(); print('View:', c.get_view_matrix().shape); print('Projection:', c.get_projection_matrix().shape); print('Camera OK')"
```

**Result:** View and projection matrix checks passed.

---

## 7. GameObject Validation

Test GameObject construction and Transform ownership:

```bash
python -c "from engine.core.game_object import GameObject; obj = GameObject('TestCube'); print(obj.name); print(obj.transform.get_matrix().shape); print('GameObject OK')"
```

Test component attachment, lookup, update, and removal using:

```bash
python test_object.py
```

**Result:** Component and GameObject integration checks passed.

---

## 8. Integrated Primitive Showcase

Run the integrated rendering demonstration:

```bash
python test_scene_sketch.py
```

**Result:** Successfully rendered the primitive showcase using GLFW, ModernGL, Mesh, Renderer, Camera, and Transform.

The showcase includes the ground plane and 11 positioned primitive objects with individual colours.

The application also completed its shutdown and resource cleanup sequence.

---

## 9. Current Validation Summary

| System | Validation |
|---|---|
| Python environment | Smoke test performed |
| Primitive geometry | 12/12 passed |
| Mesh module | Import passed |
| Transform | Matrix test passed |
| Camera | Matrix test passed |
| Renderer integration | Import and showcase passed |
| GameObject | Construction and component tests passed |
| Integrated showcase | Successful execution |

---

## 10. Development Notes

- The primitive geometry library remains centralized in `engine/geometry/primitives.py`.
- Rendering uses the Camera and Transform interfaces rather than requiring scenes to calculate matrices manually.
- GameObject owns its Transform and manages attached Components.
- The integrated primitive showcase is a development validation tool, not the final engine application.
- Scene management, editor integration, physics, serialization, profiling, and other future systems remain subject to their milestone exit checks.

---

## 11. Future Validation Policy

New engine systems should have documented tests before being marked implemented.

A successful import alone does not establish that a subsystem works. Functional tests and integration checks are required where applicable.

Development history should be updated when significant architectural changes, new subsystems, fixes, or milestone validations occur.
