
import sys
from pathlib import Path

import glfw
import moderngl

from engine.rendering.renderer import Renderer
from engine.rendering.mesh import Mesh
from engine.rendering.camera import Camera
from engine.core.transform import Transform

from engine.geometry.primitives import (
    cube,
    plane,
    triangle,
    sphere,
    icosphere,
    cylinder,
    cone,
    capsule,
    torus,
    disc,
    pyramid,
    triangular_prism,
)


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent
SHADER_DIR = ROOT / "shaders"


# --------------------------------------------------
# WINDOW
# --------------------------------------------------

def create_window():

    if not glfw.init():
        raise RuntimeError("GLFW initialization failed.")

    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(
        glfw.OPENGL_PROFILE,
        glfw.OPENGL_CORE_PROFILE
    )

    window = glfw.create_window(
        1280,
        720,
        "Amio3D - Primitive Showcase",
        None,
        None,
    )

    if not window:
        glfw.terminate()
        raise RuntimeError("Could not create GLFW window.")

    glfw.make_context_current(window)
    glfw.swap_interval(1)

    return window


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    window = create_window()

    ctx = None
    renderer = None
    meshes = {}

    try:

        # Create ModernGL context
        ctx = moderngl.create_context(require=330)

        print("OpenGL:", ctx.info.get("GL_VERSION"))
        print("GPU:", ctx.info.get("GL_RENDERER"))

        # Create renderer
        renderer = Renderer(
            ctx,
            shader_directory=SHADER_DIR,
        )

        # ------------------------------------------
        # CREATE PRIMITIVE MESHES
        # ------------------------------------------

        primitive_data = {

            "Ground": plane(16.0),

            "Cube": cube(1.0),

            "Triangle": triangle(1.0),

            "Sphere": sphere(1.0, 32, 24),

            "Icosphere": icosphere(1.0, 2),

            "Cylinder": cylinder(0.5, 2.0, 32),

            "Cone": cone(0.5, 1.5, 32),

            "Capsule": capsule(),

            "Torus": torus(),

            "Disc": disc(),

            "Pyramid": pyramid(),

            "Prism": triangular_prism(),
        }

        for name, vertices in primitive_data.items():

            meshes[name] = Mesh(
                ctx,
                renderer.program,
                vertices,
            )

            print(f"Created mesh: {name}")

        # ------------------------------------------
        # OBJECT POSITIONS AND COLORS
        # ------------------------------------------

        objects = [

            ("Cube",       -4.5, 0.0, -2.0, (0.9, 0.3, 0.2)),
            ("Triangle",  -1.5, 0.0, -2.0, (0.9, 0.7, 0.2)),
            ("Sphere",     1.5, 0.0, -2.0, (0.2, 0.6, 1.0)),
            ("Icosphere",  4.5, 0.0, -2.0, (0.3, 0.9, 0.6)),

            ("Cylinder",  -4.5, 0.0,  1.0, (0.8, 0.4, 0.9)),
            ("Cone",      -1.5, 0.0,  1.0, (1.0, 0.5, 0.2)),
            ("Capsule",    1.5, 0.0,  1.0, (0.3, 0.8, 0.9)),
            ("Torus",      4.5, 0.0,  1.0, (0.9, 0.8, 0.3)),

            ("Disc",      -3.0, 0.0,  4.0, (0.6, 0.8, 0.3)),
            ("Pyramid",    0.0, 0.0,  4.0, (0.9, 0.4, 0.4)),
            ("Prism",      3.0, 0.0,  4.0, (0.4, 0.6, 0.9)),
        ]

        # ------------------------------------------
        # CAMERA
        # ------------------------------------------

        camera = Camera(
            position=(10.0, 9.0, 13.0),
            target=(0.0, 0.0, 1.0),
            fov=60.0,
            aspect=1280 / 720,
            near=0.1,
            far=100.0,
        )

        # ------------------------------------------
        # OBJECT TRANSFORMS
        # ------------------------------------------

        ground_transform = Transform(
            position=(0.0, -1.1, 0.0),
        )

        object_transforms = {}

        for name, x, y, z, color in objects:

            object_transforms[name] = Transform(
                position=(x, y, z),
                rotation=(0.0, 0.0, 0.0),
                scale=(1.0, 1.0, 1.0),
            )

        # ------------------------------------------
        # RENDER LOOP
        # ------------------------------------------

        while not glfw.window_should_close(window):

            glfw.poll_events()

            width, height = glfw.get_framebuffer_size(window)

            if width == 0 or height == 0:
                continue

            ctx.viewport = (0, 0, width, height)

            # Update camera aspect ratio
            camera.set_aspect_ratio(width, height)

            renderer.begin_frame(
                color=(0.08, 0.09, 0.12)
            )

            # Draw ground
            renderer.draw_mesh(
                meshes["Ground"],
                ground_transform,
                camera,
                color=(0.28, 0.30, 0.33),
            )

            # Draw all primitive objects
            for name, x, y, z, color in objects:

                renderer.draw_mesh(
                    meshes[name],
                    object_transforms[name],
                    camera,
                    color=color,
                )

            glfw.swap_buffers(window)

    finally:

        # ------------------------------------------
        # CLEANUP
        # ------------------------------------------

        for mesh in meshes.values():
            mesh.release()

        if renderer is not None:
            renderer.release()

        if ctx is not None:
            ctx.release()

        glfw.destroy_window(window)
        glfw.terminate()

        print("Amio3D shutdown complete.")


if __name__ == "__main__":

    try:
        main()

    except Exception as error:
        print("Amio3D error:", error)
        sys.exit(1)
