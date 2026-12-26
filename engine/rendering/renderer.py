
from pathlib import Path

import numpy as np
import moderngl


class Renderer:

    def __init__(self, ctx, shader_directory="shaders"):

        self.ctx = ctx

        # Resolve shader directory relative to project root.
        self.shader_directory = Path(shader_directory)

        if not self.shader_directory.is_absolute():
            project_root = Path(__file__).resolve().parents[2]
            self.shader_directory = project_root / self.shader_directory

        vertex_path = self.shader_directory / "3d.vert"
        fragment_path = self.shader_directory / "3d.frag"

        if not vertex_path.is_file():
            raise FileNotFoundError(f"Missing shader: {vertex_path}")

        if not fragment_path.is_file():
            raise FileNotFoundError(f"Missing shader: {fragment_path}")

        vertex_shader = vertex_path.read_text(encoding="utf-8")
        fragment_shader = fragment_path.read_text(encoding="utf-8")

        self.program = ctx.program(
            vertex_shader=vertex_shader,
            fragment_shader=fragment_shader,
        )

        self.ctx.enable(moderngl.DEPTH_TEST)
        self.ctx.disable(moderngl.CULL_FACE)

    # --------------------------------------------------
    # MATRIX HELPERS
    # --------------------------------------------------

    @staticmethod
    def perspective(fov, aspect, near, far):

        f = 1.0 / np.tan(np.radians(fov) / 2.0)

        matrix = np.zeros((4, 4), dtype="f4")

        matrix[0, 0] = f / aspect
        matrix[1, 1] = f
        matrix[2, 2] = (far + near) / (near - far)
        matrix[2, 3] = (2.0 * far * near) / (near - far)
        matrix[3, 2] = -1.0

        return matrix

    @staticmethod
    def look_at(eye, target, up):

        eye = np.asarray(eye, dtype="f4")
        target = np.asarray(target, dtype="f4")
        up = np.asarray(up, dtype="f4")

        forward = target - eye
        forward /= np.linalg.norm(forward)

        right = np.cross(forward, up)
        right /= np.linalg.norm(right)

        corrected_up = np.cross(right, forward)

        matrix = np.identity(4, dtype="f4")

        matrix[0, :3] = right
        matrix[1, :3] = corrected_up
        matrix[2, :3] = -forward

        matrix[0, 3] = -np.dot(right, eye)
        matrix[1, 3] = -np.dot(corrected_up, eye)
        matrix[2, 3] = np.dot(forward, eye)

        return matrix

    @staticmethod
    def identity():

        return np.identity(4, dtype="f4")

    @staticmethod
    def translation(x, y, z):

        matrix = np.identity(4, dtype="f4")

        matrix[0, 3] = x
        matrix[1, 3] = y
        matrix[2, 3] = z

        return matrix

    @staticmethod
    def scale(x, y, z):

        matrix = np.identity(4, dtype="f4")

        matrix[0, 0] = x
        matrix[1, 1] = y
        matrix[2, 2] = z

        return matrix

    @staticmethod
    def rotation_y(angle):

        angle = np.radians(angle)

        c = np.cos(angle)
        s = np.sin(angle)

        matrix = np.identity(4, dtype="f4")

        matrix[0, 0] = c
        matrix[0, 2] = s
        matrix[2, 0] = -s
        matrix[2, 2] = c

        return matrix

    # --------------------------------------------------
    # FRAME MANAGEMENT
    # --------------------------------------------------

    def begin_frame(self, color=(0.08, 0.09, 0.12)):

        self.ctx.clear(
            color[0],
            color[1],
            color[2],
            1.0,
            depth=1.0,
        )

    def end_frame(self):
        pass

    # --------------------------------------------------
    # CAMERA + TRANSFORM RENDERING
    # --------------------------------------------------

    def draw_mesh(
        self,
        mesh,
        transform,
        camera,
        color=(0.7, 0.7, 0.7),
    ):
        """
        Draw a mesh using Amio3D Transform and Camera objects.
        """

        model = transform.get_matrix()
        view = camera.get_view_matrix()
        projection = camera.get_projection_matrix()

        self.draw_mesh_matrices(
            mesh,
            model,
            view,
            projection,
            color,
        )

    # --------------------------------------------------
    # MATRIX-BASED RENDERING
    # --------------------------------------------------

    def draw_mesh_matrices(
        self,
        mesh,
        model,
        view,
        projection,
        color=(0.7, 0.7, 0.7),
    ):

        model = np.asarray(model, dtype="f4")
        view = np.asarray(view, dtype="f4")
        projection = np.asarray(projection, dtype="f4")

        mvp = projection @ view @ model

        self.program["model"].write(
            model.T.tobytes()
        )

        self.program["mvp"].write(
            mvp.T.tobytes()
        )

        self.program["object_color"].value = color

        mesh.render()

    # --------------------------------------------------
    # CLEANUP
    # --------------------------------------------------

    def release(self):

        self.program.release()
