
import numpy as np
import moderngl


class Mesh:
    """
    GPU mesh wrapper for Amio3D.

    Vertex format:
        Position: 3 floats
        Normal:   3 floats
        UV:       2 floats

    Total: 8 floats per vertex.
    """

    def __init__(self, ctx, program, vertices):
        self.ctx = ctx
        self.vbo = None
        self.vao = None
        self.released = False

        vertices = np.asarray(vertices, dtype=np.float32)

        if vertices.ndim != 2 or vertices.shape[1] != 8:
            raise ValueError(
                "Mesh vertices must have shape (N, 8)."
            )

        if len(vertices) == 0:
            raise ValueError("Mesh cannot contain zero vertices.")

        if len(vertices) % 3 != 0:
            raise ValueError(
                "Triangle mesh vertex count must be divisible by 3."
            )

        vertices = np.ascontiguousarray(vertices)

        self.vertex_count = len(vertices)

        try:
            self.vbo = ctx.buffer(vertices.tobytes())

            self.vao = ctx.vertex_array(
                program,
                [
                    (
                        self.vbo,
                        "3f 3f 2f",
                        "in_position",
                        "in_normal",
                        "in_uv",
                    )
                ],
            )

        except Exception:
            self.release()
            raise

    def render(self):
        if self.released:
            raise RuntimeError("Cannot render a released mesh.")

        self.vao.render(
            mode=moderngl.TRIANGLES,
            vertices=self.vertex_count,
        )

    def release(self):
        if self.released:
            return

        if self.vao is not None:
            self.vao.release()
            self.vao = None

        if self.vbo is not None:
            self.vbo.release()
            self.vbo = None

        self.released = True
