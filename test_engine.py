
import glfw
import moderngl
import numpy as np

print("ModernGL:", moderngl.__version__)
print("NumPy:", np.__version__)

if not glfw.init():
    raise RuntimeError("GLFW initialization failed")

try:
    glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
    glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)
    glfw.window_hint(
        glfw.OPENGL_PROFILE,
        glfw.OPENGL_CORE_PROFILE
    )

    window = glfw.create_window(
        800, 600, "Amio 3D Test", None, None
    )

    if not window:
        raise RuntimeError("Window creation failed")

    glfw.make_context_current(window)

    ctx = moderngl.create_context(require=330)

    print("OpenGL version:", ctx.version_code)
    print("GPU:", ctx.info["GL_RENDERER"])
    print("Vendor:", ctx.info["GL_VENDOR"])

    while not glfw.window_should_close(window):
        glfw.poll_events()

        ctx.clear(0.08, 0.09, 0.13, 1.0)

        glfw.swap_buffers(window)

    ctx.release()
    glfw.destroy_window(window)

finally:
    glfw.terminate()
