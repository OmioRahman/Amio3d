
import math
import numpy as np


# Amio 3D vertex format:
# position (3), normal (3), UV (2)

def _vertex(position, normal, uv):
    return [*position, *normal, *uv]


def _array(vertices):
    return np.asarray(vertices, dtype="f4")


def _normal(a, b, c):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    c = np.asarray(c, dtype=float)

    n = np.cross(b - a, c - a)
    length = np.linalg.norm(n)

    if length < 1e-8:
        return (0.0, 1.0, 0.0)

    return tuple(n / length)


def _add_face(vertices, corners, normal=None):
    """Add a flat-shaded quad as two triangles."""
    if normal is None:
        normal = _normal(corners[0], corners[1], corners[2])

    uv = [(0, 0), (1, 0), (1, 1), (0, 1)]

    for index in (0, 1, 2, 0, 2, 3):
        vertices.append(_vertex(corners[index], normal, uv[index]))


def _add_triangle(vertices, a, b, c, uv=None, normals=None):
    if uv is None:
        uv = [(0, 0), (1, 0), (0.5, 1)]

    if normals is None:
        n = _normal(a, b, c)
        normals = [n, n, n]

    vertices.extend([
        _vertex(a, normals[0], uv[0]),
        _vertex(b, normals[1], uv[1]),
        _vertex(c, normals[2], uv[2]),
    ])


# ---------------------------------------------------------
# 1. CUBE
# ---------------------------------------------------------

def cube(size=1.0):
    h = size / 2.0
    vertices = []

    faces = [
        ([(-h,-h,h), (h,-h,h), (h,h,h), (-h,h,h)], (0,0,1)),
        ([(h,-h,-h), (-h,-h,-h), (-h,h,-h), (h,h,-h)], (0,0,-1)),
        ([(h,-h,h), (h,-h,-h), (h,h,-h), (h,h,h)], (1,0,0)),
        ([(-h,-h,-h), (-h,-h,h), (-h,h,h), (-h,h,-h)], (-1,0,0)),
        ([(-h,h,h), (h,h,h), (h,h,-h), (-h,h,-h)], (0,1,0)),
        ([(-h,-h,-h), (h,-h,-h), (h,-h,h), (-h,-h,h)], (0,-1,0)),
    ]

    for corners, normal in faces:
        _add_face(vertices, corners, normal)

    return _array(vertices)


# ---------------------------------------------------------
# 2. PLANE
# ---------------------------------------------------------

def plane(size=10.0):
    h = size / 2.0
    vertices = []

    corners = [
        (-h, 0, -h),
        (-h, 0, h),
        (h, 0, h),
        (h, 0, -h),
    ]

    _add_face(vertices, corners, (0, 1, 0))
    return _array(vertices)


# ---------------------------------------------------------
# 3. TRIANGLE
# ---------------------------------------------------------

def triangle(size=1.0):
    h = size / 2.0
    vertices = []

    a = (-h, 0, 0)
    b = (h, 0, 0)
    c = (0, size, 0)

    _add_triangle(vertices, a, b, c)
    return _array(vertices)


# ---------------------------------------------------------
# 4. UV SPHERE
# ---------------------------------------------------------

def sphere(radius=1.0, sectors=24, stacks=16):
    vertices = []

    def point(stack, sector):
        phi = math.pi * stack / stacks
        theta = 2 * math.pi * sector / sectors

        x = math.sin(phi) * math.cos(theta)
        y = math.cos(phi)
        z = math.sin(phi) * math.sin(theta)

        position = (x * radius, y * radius, z * radius)
        normal = (x, y, z)
        uv = (sector / sectors, 1 - stack / stacks)

        return _vertex(position, normal, uv)

    for i in range(stacks):
        for j in range(sectors):
            a = point(i, j)
            b = point(i + 1, j)
            c = point(i + 1, j + 1)
            d = point(i, j + 1)

            vertices.extend([a, b, c, a, c, d])

    return _array(vertices)


# ---------------------------------------------------------
# 5. ICOSPHERE
# ---------------------------------------------------------

def icosphere(radius=1.0, subdivisions=1):
    """Subdivided icosahedron with smooth radial normals."""

    t = (1.0 + math.sqrt(5.0)) / 2.0

    points = [
        (-1,t,0), (1,t,0), (-1,-t,0), (1,-t,0),
        (0,-1,t), (0,1,t), (0,-1,-t), (0,1,-t),
        (t,0,-1), (t,0,1), (-t,0,-1), (-t,0,1),
    ]

    points = [
        np.asarray(p, dtype=float) / np.linalg.norm(p)
        for p in points
    ]

    faces = [
        (0,11,5), (0,5,1), (0,1,7), (0,7,10), (0,10,11),
        (1,5,9), (5,11,4), (11,10,2), (10,7,6), (7,1,8),
        (3,9,4), (3,4,2), (3,2,6), (3,6,8), (3,8,9),
        (4,9,5), (2,4,11), (6,2,10), (8,6,7), (9,8,1),
    ]

    for _ in range(max(0, subdivisions)):
        midpoint_cache = {}

        def midpoint(i1, i2):
            key = tuple(sorted((i1, i2)))

            if key not in midpoint_cache:
                p = (points[i1] + points[i2]) / 2.0
                p /= np.linalg.norm(p)
                midpoint_cache[key] = len(points)
                points.append(p)

            return midpoint_cache[key]

        new_faces = []

        for a, b, c in faces:
            ab = midpoint(a, b)
            bc = midpoint(b, c)
            ca = midpoint(c, a)

            new_faces.extend([
                (a, ab, ca),
                (b, bc, ab),
                (c, ca, bc),
                (ab, bc, ca),
            ])

        faces = new_faces

    vertices = []

    for a, b, c in faces:
        for index in (a, b, c):
            n = points[index]
            position = n * radius

            u = 0.5 + math.atan2(n[2], n[0]) / (2 * math.pi)
            v = 0.5 - math.asin(n[1]) / math.pi

            vertices.append(_vertex(position, n, (u, v)))

    return _array(vertices)


# ---------------------------------------------------------
# 6. CYLINDER
# ---------------------------------------------------------

def cylinder(radius=1.0, height=2.0, sectors=24):
    vertices = []
    half = height / 2.0

    for i in range(sectors):
        a0 = 2 * math.pi * i / sectors
        a1 = 2 * math.pi * (i + 1) / sectors

        x0, z0 = math.cos(a0) * radius, math.sin(a0) * radius
        x1, z1 = math.cos(a1) * radius, math.sin(a1) * radius

        p0 = (x0, -half, z0)
        p1 = (x1, -half, z1)
        p2 = (x1, half, z1)
        p3 = (x0, half, z0)

        n0 = (math.cos(a0), 0, math.sin(a0))
        n1 = (math.cos(a1), 0, math.sin(a1))

        _add_triangle(
            vertices, p0, p1, p2,
            [(i/sectors,0), ((i+1)/sectors,0), ((i+1)/sectors,1)],
            [n0,n1,n1]
        )
        _add_triangle(
            vertices, p0, p2, p3,
            [(i/sectors,0), ((i+1)/sectors,1), (i/sectors,1)],
            [n0,n1,n0]
        )

        # Bottom cap
        center_bottom = (0, -half, 0)
        _add_triangle(
            vertices, center_bottom, p1, p0,
            [(0.5,0.5), (0.5,0), (0,0.5)],
            [(0,-1,0)] * 3
        )

        # Top cap
        center_top = (0, half, 0)
        _add_triangle(
            vertices, center_top, p3, p2,
            [(0.5,0.5), (0,1), (1,0.5)],
            [(0,1,0)] * 3
        )

    return _array(vertices)


# ---------------------------------------------------------
# 7. CONE
# ---------------------------------------------------------

def cone(radius=1.0, height=2.0, sectors=24):
    vertices = []
    half = height / 2.0
    tip = (0, half, 0)
    center = (0, -half, 0)

    for i in range(sectors):
        a0 = 2 * math.pi * i / sectors
        a1 = 2 * math.pi * (i + 1) / sectors

        p0 = (radius * math.cos(a0), -half, radius * math.sin(a0))
        p1 = (radius * math.cos(a1), -half, radius * math.sin(a1))

        n0 = np.array((math.cos(a0), radius / height, math.sin(a0)))
        n1 = np.array((math.cos(a1), radius / height, math.sin(a1)))
        n0 /= np.linalg.norm(n0)
        n1 /= np.linalg.norm(n1)

        _add_triangle(
            vertices, p0, p1, tip,
            [(i/sectors,0), ((i+1)/sectors,0), ((i+0.5)/sectors,1)],
            [n0,n1,tuple((n0+n1)/2)]
        )

        _add_triangle(
            vertices, center, p1, p0,
            [(0.5,0.5), (1,0.5), (0,0.5)],
            [(0,-1,0)] * 3
        )

    return _array(vertices)


# ---------------------------------------------------------
# 8. CAPSULE
# ---------------------------------------------------------

def capsule(radius=0.5, height=2.0, sectors=24, hemisphere_stacks=8):
    """Capsule with a cylindrical middle and rounded ends."""

    vertices = []
    cylinder_half = max(0.0, height / 2.0 - radius)
    rings = []

    # Upper hemisphere, from top to equator
    for i in range(hemisphere_stacks + 1):
        angle = (math.pi / 2) * i / hemisphere_stacks
        y = cylinder_half + radius * math.cos(angle)
        ring_radius = radius * math.sin(angle)
        rings.append((y, ring_radius, 1))
    # Bottom of the cylindrical middle section
    rings.append((-cylinder_half, radius, -1))

    # Lower hemisphere, from equator to bottom
    for i in range(1, hemisphere_stacks + 1):
        angle = (math.pi / 2) * i / hemisphere_stacks
        y = -cylinder_half - radius * math.sin(angle)
        ring_radius = radius * math.cos(angle)
        rings.append((y, ring_radius, -1))

    def make_point(y, ring_radius, sector, hemisphere):
        angle = 2 * math.pi * sector / sectors
        x = ring_radius * math.cos(angle)
        z = ring_radius * math.sin(angle)

        center_y = cylinder_half if hemisphere == 1 else -cylinder_half

        n = np.array((x, y - center_y, z), dtype=float)
        length = np.linalg.norm(n)

        if length > 1e-8:
            n /= length
        else:
            n = np.array((0, hemisphere, 0), dtype=float)

        return _vertex((x, y, z), n, (sector / sectors, 0))

    for ring_index in range(len(rings) - 1):
        y0, r0, h0 = rings[ring_index]
        y1, r1, h1 = rings[ring_index + 1]

        for j in range(sectors):
            a = make_point(y0, r0, j, h0)
            b = make_point(y1, r1, j, h1)
            c = make_point(y1, r1, j + 1, h1)
            d = make_point(y0, r0, j + 1, h0)

            vertices.extend([a, b, c, a, c, d])

    return _array(vertices)


# ---------------------------------------------------------
# 9. TORUS
# ---------------------------------------------------------

def torus(major_radius=1.0, minor_radius=0.25,
          major_segments=32, minor_segments=12):

    vertices = []

    def point(i, j):
        u = 2 * math.pi * i / major_segments
        v = 2 * math.pi * j / minor_segments

        x = (major_radius + minor_radius * math.cos(v)) * math.cos(u)
        y = minor_radius * math.sin(v)
        z = (major_radius + minor_radius * math.cos(v)) * math.sin(u)

        nx = math.cos(v) * math.cos(u)
        ny = math.sin(v)
        nz = math.cos(v) * math.sin(u)

        uv = (i / major_segments, j / minor_segments)

        return _vertex(
            (x, y, z),
            (nx, ny, nz),
            uv
        )

    for i in range(major_segments):
        for j in range(minor_segments):
            a = point(i, j)
            b = point(i + 1, j)
            c = point(i + 1, j + 1)
            d = point(i, j + 1)

            vertices.extend([a, b, c, a, c, d])

    return _array(vertices)


# ---------------------------------------------------------
# 10. DISC
# ---------------------------------------------------------

def disc(radius=1.0, sectors=32):
    vertices = []
    center = (0, 0, 0)

    for i in range(sectors):
        a0 = 2 * math.pi * i / sectors
        a1 = 2 * math.pi * (i + 1) / sectors

        p0 = (radius * math.cos(a0), 0, radius * math.sin(a0))
        p1 = (radius * math.cos(a1), 0, radius * math.sin(a1))

        _add_triangle(
            vertices, center, p0, p1,
            [(0.5,0.5), (0,0), (1,1)],
            [(0,1,0)] * 3
        )

    return _array(vertices)


# ---------------------------------------------------------
# 11. PYRAMID
# ---------------------------------------------------------

def pyramid(size=1.0, height=1.0):
    h = size / 2.0
    bottom_y = -height / 2.0
    top_y = height / 2.0

    a = (-h, bottom_y, -h)
    b = (h, bottom_y, -h)
    c = (h, bottom_y, h)
    d = (-h, bottom_y, h)
    tip = (0, top_y, 0)

    vertices = []

    # Four triangular sides
    _add_triangle(vertices, a, b, tip)
    _add_triangle(vertices, b, c, tip)
    _add_triangle(vertices, c, d, tip)
    _add_triangle(vertices, d, a, tip)

    # Bottom
    _add_face(vertices, [d, c, b, a], (0, -1, 0))

    return _array(vertices)


# ---------------------------------------------------------
# 12. TRIANGULAR PRISM
# ---------------------------------------------------------

def triangular_prism(width=1.0, height=1.0, depth=1.0):
    w = width / 2.0
    d = depth / 2.0
    y0 = -height / 2.0
    y1 = height / 2.0

    front = [
        (-w, y0, -d),
        (w, y0, -d),
        (0, y1, -d),
    ]

    back = [
        (-w, y0, d),
        (w, y0, d),
        (0, y1, d),
    ]

    vertices = []

    _add_triangle(vertices, *front)
    _add_triangle(vertices, *reversed(back))

    for i in range(3):
        j = (i + 1) % 3
        _add_face(vertices, [
            front[i], front[j], back[j], back[i]
        ])

    return _array(vertices)


# ---------------------------------------------------------
# 13. CIRCLE OUTLINE DATA
# ---------------------------------------------------------

def circle_points(radius=1.0, segments=32):
    """Returns 3D points for a circle outline.
    Render these using a line-strip renderer, not Mesh.
    """

    points = []

    for i in range(segments + 1):
        angle = 2 * math.pi * i / segments
        points.append((
            radius * math.cos(angle),
            0.0,
            radius * math.sin(angle)
        ))

    return np.asarray(points, dtype="f4")
