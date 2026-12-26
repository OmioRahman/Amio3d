
import numpy as np


class Transform:
    """
    Represents an object's position, rotation and scale.

    Uses degrees for rotation.
    Uses 4x4 transformation matrices.
    """

    def __init__(
        self,
        position=None,
        rotation=None,
        scale=None,
    ):
        self.position = np.array(
            position if position is not None else (0.0, 0.0, 0.0),
            dtype=np.float32,
        )

        self.rotation = np.array(
            rotation if rotation is not None else (0.0, 0.0, 0.0),
            dtype=np.float32,
        )

        self.scale = np.array(
            scale if scale is not None else (1.0, 1.0, 1.0),
            dtype=np.float32,
        )

    def get_translation_matrix(self):
        matrix = np.identity(4, dtype=np.float32)

        matrix[:3, 3] = self.position

        return matrix

    def get_rotation_matrix(self):
        x, y, z = np.radians(self.rotation)

        cx, sx = np.cos(x), np.sin(x)
        cy, sy = np.cos(y), np.sin(y)
        cz, sz = np.cos(z), np.sin(z)

        rotation_x = np.array([
            [1, 0, 0, 0],
            [0, cx, -sx, 0],
            [0, sx, cx, 0],
            [0, 0, 0, 1],
        ], dtype=np.float32)

        rotation_y = np.array([
            [cy, 0, sy, 0],
            [0, 1, 0, 0],
            [-sy, 0, cy, 0],
            [0, 0, 0, 1],
        ], dtype=np.float32)

        rotation_z = np.array([
            [cz, -sz, 0, 0],
            [sz, cz, 0, 0],
            [0, 0, 1, 0],
            [0, 0, 0, 1],
        ], dtype=np.float32)

        return rotation_z @ rotation_y @ rotation_x

    def get_scale_matrix(self):
        matrix = np.identity(4, dtype=np.float32)

        matrix[0, 0] = self.scale[0]
        matrix[1, 1] = self.scale[1]
        matrix[2, 2] = self.scale[2]

        return matrix

    def get_matrix(self):
        """
        Returns the final model matrix.

        Transformation order:
        Scale -> Rotation -> Translation.
        """

        return (
            self.get_translation_matrix()
            @ self.get_rotation_matrix()
            @ self.get_scale_matrix()
        )

    def translate(self, x, y, z):
        self.position += np.array(
            [x, y, z],
            dtype=np.float32,
        )

    def rotate(self, x, y, z):
        self.rotation += np.array(
            [x, y, z],
            dtype=np.float32,
        )

    def set_position(self, x, y, z):
        self.position[:] = [x, y, z]

    def set_rotation(self, x, y, z):
        self.rotation[:] = [x, y, z]

    def set_scale(self, x, y, z):
        self.scale[:] = [x, y, z]
