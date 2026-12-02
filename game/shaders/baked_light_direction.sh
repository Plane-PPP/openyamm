#ifndef BAKED_LIGHT_DIRECTION_SH
#define BAKED_LIGHT_DIRECTION_SH

// World-space unit vector toward the light, and the share arriving from that direction.
vec4 decodeBakedDirection(vec4 encoded)
{
    vec3 toward = encoded.rgb * 2.0 - 1.0;
    return vec4(toward * inversesqrt(max(dot(toward, toward), 0.0001)), encoded.a);
}

#endif
