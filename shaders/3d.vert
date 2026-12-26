
#version 330

in vec3 in_position;
in vec3 in_normal;
in vec2 in_uv;

uniform mat4 mvp;
uniform mat4 model;

out vec3 normal;
out vec2 uv;

void main()
{
    gl_Position = mvp * vec4(in_position, 1.0);

    normal = normalize(
        mat3(transpose(inverse(model))) * in_normal
    );

    uv = in_uv;
}
