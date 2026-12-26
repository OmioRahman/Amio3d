
from engine.geometry import primitives

tests = {
    "Cube": primitives.cube(),
    "Plane": primitives.plane(),
    "Triangle": primitives.triangle(),
    "Sphere": primitives.sphere(),
    "Icosphere": primitives.icosphere(),
    "Cylinder": primitives.cylinder(),
    "Cone": primitives.cone(),
    "Capsule": primitives.capsule(),
    "Torus": primitives.torus(),
    "Disc": primitives.disc(),
    "Pyramid": primitives.pyramid(),
    "Triangular Prism": primitives.triangular_prism(),
}

print("\nAMIO3D - PRIMITIVE VALIDATION")
print("-" * 50)

all_valid = True

for name, vertices in tests.items():
    valid = (
        vertices.ndim == 2
        and vertices.shape[1] == 8
        and len(vertices) > 0
        and len(vertices) % 3 == 0
    )

    all_valid = all_valid and valid

    print(
        f"{name:20} "
        f"Vertices: {len(vertices):5} "
        f"Valid: {valid}"
    )

print("-" * 50)
print("Overall result:", "PASS" if all_valid else "FAIL")
print("Primitive validation completed.")
