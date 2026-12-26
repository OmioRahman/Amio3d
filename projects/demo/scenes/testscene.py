from geometry.primitives import (
    cube, plane, sphere, icosphere,
    cylinder, cone, capsule, torus,
    disc, pyramid, triangular_prism
)

from engine.mesh import Mesh

meshes = {
    "Ground": Mesh(ctx, program, plane(12.0)),
    "Cube": Mesh(ctx, program, cube(1.0)),
    "Sphere": Mesh(ctx, program, sphere(1.0, 32, 24)),
    "Icosphere": Mesh(ctx, program, icosphere(1.0, 2)),
    "Cylinder": Mesh(ctx, program, cylinder(0.5, 2.0, 32)),
    "Cone": Mesh(ctx, program, cone(0.5, 1.5, 32)),
    "Capsule": Mesh(ctx, program, capsule()),
    "Torus": Mesh(ctx, program, torus()),
    "Disc": Mesh(ctx, program, disc()),
    "Pyramid": Mesh(ctx, program, pyramid()),
    "Prism": Mesh(ctx, program, triangular_prism()),
}

#create primitve scene


#render loop

program["model"].write(model_matrix.astype("f4").T.tobytes())
program["mvp"].write(mvp_matrix.astype("f4").T.tobytes())

program["object_color"].value = (0.2, 0.6, 1.0)

meshes["Cube"].render()
