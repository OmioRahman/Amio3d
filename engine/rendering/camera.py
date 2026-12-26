
import numpy as np


class Camera:

    def __init__(
        self,
        position=(0.0, 2.0, 5.0),
        target=(0.0, 0.0, 0.0),
        fov=60.0,
        aspect=16 / 9,
        near=0.1,
        far=1000.0,
    ):

        self.position = np.array(position, dtype=np.float32)
        self.target = np.array(target, dtype=np.float32)

        self.world_up = np.array(
            (0.0, 1.0, 0.0),
            dtype=np.float32,
        )

        self.fov = float(fov)
        self.aspect = float(aspect)
        self.near = float(near)
        self.far = float(far)

        self._update_vectors()

    # --------------------------------------------------
    # CAMERA VECTORS
    # --------------------------------------------------

    def _update_vectors(self):

        forward = self.target - self.position
        forward_length = np.linalg.norm(forward)

        if forward_length < 1e-8:
            raise ValueError("Camera position and target cannot be identical.")

        self.forward = forward / forward_length

        right = np.cross(self.forward, self.world_up)
        right_length = np.linalg.norm(right)

        if right_length < 1e-8:
            raise ValueError("Camera forward direction cannot be parallel to world_up.")

        self.right = right / right_length

        self.up = np.cross(self.right, self.forward)
        self.up /= np.linalg.norm(self.up)

    # --------------------------------------------------
    # VIEW MATRIX
    # --------------------------------------------------

    def get_view_matrix(self):

        matrix = np.identity(4, dtype=np.float32)

        matrix[0, :3] = self.right
        matrix[1, :3] = self.up
        matrix[2, :3] = -self.forward

        matrix[0, 3] = -np.dot(self.right, self.position)
        matrix[1, 3] = -np.dot(self.up, self.position)
        matrix[2, 3] = np.dot(self.forward, self.position)

        return matrix

    # --------------------------------------------------
    # PROJECTION MATRIX
    # --------------------------------------------------

    def get_projection_matrix(self):

        if self.aspect <= 0:
            raise ValueError("Camera aspect ratio must be positive.")

        if not (0 < self.near < self.far):
            raise ValueError("Camera clipping planes must satisfy 0 < near < far.")

        f = 1.0 / np.tan(np.radians(self.fov) / 2.0)

        matrix = np.zeros((4, 4), dtype=np.float32)

        matrix[0, 0] = f / self.aspect
        matrix[1, 1] = f
        matrix[2, 2] = (self.far + self.near) / (self.near - self.far)
        matrix[2, 3] = (2.0 * self.far * self.near) / (self.near - self.far)
        matrix[3, 2] = -1.0

        return matrix

    # --------------------------------------------------
    # CAMERA MOVEMENT
    # --------------------------------------------------

    def move(self, x, y, z):

        movement = (
            self.right * x
            + self.up * y
            + self.forward * z
        )

        self.position += movement
        self.target += movement

        self._update_vectors()

    def look_at(self, target):

        self.target = np.asarray(target, dtype=np.float32)
        self._update_vectors()

    def set_position(self, position):

        self.position = np.asarray(position, dtype=np.float32)
        self._update_vectors()

    def set_aspect_ratio(self, width, height):

        if width <= 0 or height <= 0:
            raise ValueError("Viewport dimensions must be positive.")

        self.aspect = width / height
