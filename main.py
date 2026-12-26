
import math
import sys

import glfw
import moderngl
import numpy as np


# ============================================================
# Amio 3D ENGINE - BOOTSTRAP
#Mit license Omio Rahman 2026
# Version 0.1
# Python + ModernGL + GLFW
# OpenGL 3.3 Core
# ============================================================


VERTEX_SHADER = """
#version 330

in vec3 in_position;
in vec3 in_color;

uniform mat4 mvp;

out vec3 vertex_color;

void main() {
    gl_Position = mvp * vec4(in_position, 1.0);
    vertex_color = in_color;
}
"""


FRAGMENT_SHADER = """
#version 330

in vec3 vertex_color;

out vec4 frag_color;

void main() {
    frag_color = vec4(vertex_color, 1.0);
}
"""


def normalize(vector):
    length = np.linalg.norm(vector)
    return vector / length


def perspective(fov, aspect, near, far):
    f = 1.0 / math.tan(fov / 2.0)

    matrix = np.zeros((4, 4), dtype=np.float32)

    matrix[0, 0] = f / aspect
    matrix[1, 1] = f
    matrix[2, 2] = (far + near) / (near - far)
    matrix[2, 3] = (2.0 * far * near) / (near - far)
    matrix[3, 2] = -1.0

    return matrix


def look_at(eye, target, up):
    forward = normalize(target - eye)
    right = normalize(np.cross(forward, up))
    upward = np.cross(right, forward)

    matrix = np.identity(4, dtype=np.float32)

    matrix[0, :3] = right
    matrix[1, :3] = upward
    matrix[2, :3] = -forward

    matrix[0, 3] = -np.dot(right, eye)
    matrix[1, 3] = -np.dot(upward, eye)
    matrix[2, 3] = np.dot(forward, eye)

    return matrix


def create_cube():
    faces = [
        # Front
        (
            [(-1,-1,1), (1,-1,1), (1,1,1), (-1,1,1)],
            (1.0, 0.2, 0.2)
        ),
        # Back
        (
            [(1,-1,-1), (-1,-1,-1), (-1,1,-1), (1,1,-1)],
            (0.2, 1.0, 0.2)
        ),
        # Right
        (
            [(1,-1,1), (1,-1,-1), (1,1,-1), (1,1,1)],
            (0.2, 0.4, 1.0)
        ),
        # Left
        (
            [(-1,-1,-1), (-1,-1,1), (-1,1,1), (-1,1,-1)],
            (1.0, 0.8, 0.2)
        ),
        # Top
        (
            [(-1,1,1), (1,1,1), (1,1,-1), (-1,1,-1)],
            (0.8, 0.2, 1.0)
        ),
        # Bottom
        (
            [(-1,-1,-1), (1,-1,-1), (1,-1,1), (-1,-1,1)],
            (0.2, 0.9, 0.9)
        ),
    ]

    vertices = []

    triangle_order = [0, 1, 2, 0, 2, 3]

    for corners, color in faces:
        for index in triangle_order:
            vertices.extend(corners[index])
            vertices.extend(color)

    return np.array(vertices, dtype="f4")


def create_model_matrix(time):
    angle = time * 0.7

    rotation_y = np.array([
        [math.cos(angle), 0, math.sin(angle), 0],
        [0, 1, 0, 0],
        [-math.sin(angle), 0, math.cos(angle), 0],
        [0, 0, 0, 1],
    ], dtype=np.float32)

    rotation_x = np.array([
        [1, 0, 0, 0],
        [0, math.cos(angle * 0.6), -math.sin(angle * 0.6), 0],
        [0, math.sin(angle * 0.6), math.cos(angle * 0.6), 0],
        [0, 0, 0, 1],
    ], dtype=np.float32)

    return rotation_y @ rotation_x


def main():

    # --------------------------------------------------------
    # 1. Initialize GLFW
    # --------------------------------------------------------

    if not glfw.init():
        raise RuntimeError("Could not initialize GLFW")

    window = None
    ctx = None
    program = None
    vbo = None
    vao = None

    try:

        glfw.window_hint(glfw.CONTEXT_VERSION_MAJOR, 3)
        glfw.window_hint(glfw.CONTEXT_VERSION_MINOR, 3)

        glfw.window_hint(
            glfw.OPENGL_PROFILE,
            glfw.OPENGL_CORE_PROFILE
        )

        window = glfw.create_window(
            1280,
            720,
            "Amio 3D Engine - Prototype 0.1",
            None,
            None
        )

        if not window:
            raise RuntimeError("Could not create GLFW window")

        glfw.make_context_current(window)
        glfw.swap_interval(1)

        # ----------------------------------------------------
        # 2. Initialize ModernGL
        # ----------------------------------------------------

        ctx = moderngl.create_context(require=330)

        print("================================")
        print("       AMIO 3D ENGINE")
        print("================================")
        print("OpenGL version:", ctx.version_code)
        print("Renderer:", ctx.info.get("GL_RENDERER"))
        print("Vendor:", ctx.info.get("GL_VENDOR"))

        ctx.enable(moderngl.DEPTH_TEST)

        # ----------------------------------------------------
        # 3. Compile shaders
        # ----------------------------------------------------

        program = ctx.program(
            vertex_shader=VERTEX_SHADER,
            fragment_shader=FRAGMENT_SHADER
        )

        # ----------------------------------------------------
        # 4. Create cube geometry
        # ----------------------------------------------------

        vertices = create_cube()

        vbo = ctx.buffer(vertices.tobytes())

        vao = ctx.vertex_array(
            program,
            [
                (
                    vbo,
                    "3f 3f",
                    "in_position",
                    "in_color"
                )
            ]
        )

        # ----------------------------------------------------
        # 5. Camera setup
        # ----------------------------------------------------

        camera_position = np.array(
            [4.0, 3.0, 6.0],
            dtype=np.float32
        )

        camera_target = np.array(
            [0.0, 0.0, 0.0],
            dtype=np.float32
        )

        camera_up = np.array(
            [0.0, 1.0, 0.0],
            dtype=np.float32
        )

        view = look_at(
            camera_position,
            camera_target,
            camera_up
        )

        # ----------------------------------------------------
        # 6. Main engine loop
        # ----------------------------------------------------

        while not glfw.window_should_close(window):

            glfw.poll_events()

            width, height = glfw.get_framebuffer_size(window)

            if width == 0 or height == 0:
                continue

            ctx.viewport = (0, 0, width, height)

            ctx.clear(
                0.035,
                0.045,
                0.075,
                1.0,
                depth=1.0
            )

            time = glfw.get_time()

            model = create_model_matrix(time)

            projection = perspective(
                math.radians(60.0),
                width / height,
                0.1,
                100.0
            )

            mvp = projection @ view @ model

            program["mvp"].write(
                np.asarray(
                    mvp.T,
                    dtype="f4"
                ).tobytes()
            )

            vao.render(moderngl.TRIANGLES)

            glfw.swap_buffers(window)

    finally:

        # ----------------------------------------------------
        # 7. Clean shutdown
        # ----------------------------------------------------

        if vao is not None:
            vao.release()

        if vbo is not None:
            vbo.release()

        if program is not None:
            program.release()

        if ctx is not None:
            ctx.release()

        if window is not None:
            glfw.destroy_window(window)

        glfw.terminate()


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("ENGINE ERROR:", error)
        sys.exit(1)
