
#version 330

in vec3 normal;
in vec2 uv;

uniform vec3 object_color;

out vec4 frag_color;

void main()
{
    vec3 light_direction =
        normalize(vec3(-0.5, 1.0, 0.5));

    float diffuse = max(
        dot(normalize(normal), light_direction),
        0.0
    );

    float brightness = 0.25 + diffuse * 0.75;

    frag_color = vec4(object_color * brightness, 1.0);
}
