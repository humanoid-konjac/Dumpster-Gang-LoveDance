"""Convert this project's 30 fps BVH to a skinned, looping glTF file.

Run with Python 3.10+ from any directory. Uses only the standard library.
The reader expects the exact channel layout in motion/LoveDance.bvh.
"""

from __future__ import annotations

import json
import math
import struct
from dataclasses import dataclass
from pathlib import Path

MOTION = Path(__file__).resolve().parents[1] / "motion"
FPS = 30


@dataclass
class Joint:
    name: str
    parent: int | None
    offset: list[float]
    position: list[float]


def read_bvh(path):
    hierarchy, motion = path.read_text(encoding="ascii").split("\nMOTION\n")
    joints, stack = [], []
    for line in hierarchy.splitlines():
        tokens = line.split()
        if tokens[0] in ("ROOT", "JOINT"):
            parent = stack[-1] if stack else None
            stack.append(len(joints))
            joints.append(Joint(tokens[1], parent, [], []))
        elif tokens[0] == "End":
            stack.append(None)
        elif tokens[0] == "}":
            stack.pop()
        elif tokens[0] == "OFFSET" and stack[-1] is not None:
            joint = joints[stack[-1]]
            if joint.parent is None:
                # The BVH root translates in every frame. Set the GLB rest height here.
                joint.offset = [0, 0.88, 0]
                joint.position = joint.offset
            else:
                joint.offset = [float(v) / 100 for v in tokens[1:]]
                parent = joints[joint.parent].position
                joint.position = [a + b for a, b in zip(parent, joint.offset)]
        elif tokens[0] == "CHANNELS":
            xyz = ["Xposition", "Yposition", "Zposition"] if stack[-1] == 0 else []
            if tokens[2:] != xyz + ["Zrotation", "Xrotation", "Yrotation"]:
                raise ValueError("Expected ZXY rotations and one translating root")
    count, interval, *rows = motion.strip().splitlines()
    frames = [list(map(float, line.split())) for line in rows]
    if len(frames) != int(count.split()[-1]) or not math.isclose(
        float(interval.split()[-1]), 1 / FPS, abs_tol=1e-8
    ):
        raise ValueError("Invalid motion length or sample rate")
    if not all(len(row) == 3 + 3 * len(joints) for row in frames):
        raise ValueError("Motion data does not match the hierarchy")
    return joints, frames


def quaternion(angles):
    """BVH intrinsic ZXY to glTF XYZW."""
    z, x, y = [math.radians(v) * 0.5 for v in angles]
    sz, sx, sy = map(math.sin, (z, x, y))
    cz, cx, cy = map(math.cos, (z, x, y))
    return [
        cz * sx * cy - sz * cx * sy,
        cz * cx * sy + sz * sx * cy,
        sz * cx * cy + cz * sx * sy,
        cz * cx * cy - sz * sx * sy,
    ]


def mannequin(joints):
    """A small preview mesh. Each ellipsoid follows one joint."""
    positions, normals, colors, bones, triangles = [], [], [], [], []
    names = {joint.name: i for i, joint in enumerate(joints)}
    blue, navy, gold = (0.06, 0.37, 0.46), (0.03, 0.08, 0.14), (1, 0.48, 0.08)
    ivory = (0.89, 0.84, 0.67)

    def ball(name, offset, radii, color):
        joint = names[name]
        center = [a + b * 0.01 for a, b in zip(joints[joint].position, offset)]
        start = len(positions)
        rings, sides = 10, 16
        for i in range(rings + 1):
            phi = math.pi * i / rings
            for j in range(sides):
                theta = 2 * math.pi * j / sides
                point = (math.sin(phi) * math.cos(theta), math.cos(phi),
                         math.sin(phi) * math.sin(theta))
                normal = [v / r for v, r in zip(point, radii)]
                positions.append([c + 0.01 * v * r for c, v, r in zip(center, point, radii)])
                normals.append([v / math.hypot(*normal) for v in normal])
                colors.append(color)
                bones.append([joint, 0, 0, 0])
                if i < rings:
                    a = start + i * sides + j
                    b = start + i * sides + (j + 1) % sides
                    if i:
                        triangles.extend([a, b, a + sides])
                    if i < rings - 1:
                        triangles.extend([b, b + sides, a + sides])

    ball("Hips", (0, 2, 0), (15, 11, 10), navy)
    ball("Spine", (0, 6, 0), (12, 13, 9), blue)
    ball("Chest", (0, 5, 0), (14, 14, 10), blue)
    ball("UpperChest", (0, 6, 0), (18, 11, 10), blue)
    ball("Neck", (0, 4, 0), (5, 8, 5), navy)
    ball("Head", (0, 8, 0), (10, 12, 10), ivory)
    ball("Head", (0, 8, 6), (9, 4, 5), navy)
    for side, sign in (("Left", 1), ("Right", -1)):
        ball("Head", (sign * 3.5, 8, 10.4), (1.3, 1.5, 0.9), gold)
        ball(side + "Shoulder", (sign * 6, 0, 0), (10, 6, 6), blue)
        ball(side + "UpperArm", (sign * 13, 0, 0), (17, 5, 5), blue)
        ball(side + "LowerArm", (0, 0, 0), (5, 5, 5), gold)
        ball(side + "LowerArm", (sign * 13, 0, 0), (15, 4.7, 4.7), navy)
        ball(side + "Hand", (sign * 5, 0, 0), (8, 3, 4), ivory)
        ball(side + "UpperLeg", (0, -19, 0), (7.8, 25, 7.8), navy)
        ball(side + "LowerLeg", (0, 0, 0), (5.7, 5.7, 5.7), gold)
        ball(side + "LowerLeg", (0, -19, 0), (5.8, 22, 6.3), blue)
        ball(side + "Foot", (0, -3, 4), (5.5, 5, 11), navy)
        ball(side + "Toes", (0, 1, 1), (5.3, 3, 6), navy)
    return positions, normals, colors, bones, triangles


def export(joints, frames, path):
    binary, views, accessors = bytearray(), [], []

    def array(rows, kind, fmt="f", target=None, bounds=False):
        while len(binary) % 4:
            binary.append(0)
        width = {"SCALAR": 1, "VEC3": 3, "VEC4": 4, "MAT4": 16}[kind]
        pack = struct.Struct("<" + fmt * width)
        view = {"buffer": 0, "byteOffset": len(binary), "byteLength": len(rows) * pack.size}
        if target:
            view["target"] = target
        entry = {"bufferView": len(views), "componentType": {"f": 5126, "H": 5123}[fmt],
                 "type": kind, "count": len(rows)}
        for row in rows:
            binary.extend(pack.pack(*row))
        if bounds:
            entry["min"] = [min(col) for col in zip(*rows)]
            entry["max"] = [max(col) for col in zip(*rows)]
        views.append(view)
        accessors.append(entry)
        return len(accessors) - 1

    nodes = []
    matrices = []
    for i, joint in enumerate(joints):
        nodes.append({"name": joint.name, "translation": joint.offset})
        if joint.parent is not None:
            nodes[joint.parent].setdefault("children", []).append(i)
        x, y, z = joint.position
        matrices.append([1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, -x, -y, -z, 1])
    skin = {"joints": list(range(len(joints))), "skeleton": 0,
            "inverseBindMatrices": array(matrices, "MAT4")}
    pos, norm, col, bones, idx = mannequin(joints)
    attrs = {
        "POSITION": array(pos, "VEC3", target=34962, bounds=True),
        "NORMAL": array(norm, "VEC3", target=34962),
        "COLOR_0": array(col, "VEC3", target=34962),
        "JOINTS_0": array(bones, "VEC4", "H", 34962),
        "WEIGHTS_0": array([[1, 0, 0, 0]] * len(pos), "VEC4", target=34962),
    }
    primitive = {"attributes": attrs, "indices": array([[i] for i in idx], "SCALAR", "H", 34963),
                 "material": 0}
    nodes.append({"name": "Preview", "mesh": 0, "skin": 0})

    # Explicitly close the last interval for players that stop at the last key.
    loop = frames + [frames[0]]
    time = array([[i / FPS] for i in range(len(loop))], "SCALAR", bounds=True)
    channels, samplers = [], []

    def animate(node, prop, values, kind):
        channels.append({"sampler": len(samplers), "target": {"node": node, "path": prop}})
        samplers.append({"input": time, "output": array(values, kind), "interpolation": "LINEAR"})

    animate(0, "translation", [[v * 0.01 for v in f[:3]] for f in loop], "VEC3")
    for i in range(len(joints)):
        offset = 3 + 3 * i
        values = []
        for f in loop:
            q = quaternion(f[offset:offset + 3])
            if values and sum(a * b for a, b in zip(q, values[-1])) < 0:
                q = [-v for v in q]
            values.append(q)
        animate(i, "rotation", values, "VEC4")

    doc = {
        "asset": {"version": "2.0", "generator": "LoveDance"},
        "scene": 0, "scenes": [{"nodes": [0, len(joints)]}], "nodes": nodes,
        "skins": [skin], "meshes": [{"primitives": [primitive]}],
        "materials": [{"pbrMetallicRoughness": {"metallicFactor": 0, "roughnessFactor": 0.8}}],
        "animations": [{"name": "LoveDance", "channels": channels, "samplers": samplers}],
        "buffers": [{"byteLength": len(binary)}], "bufferViews": views, "accessors": accessors,
    }
    text = json.dumps(doc, separators=(",", ":"), allow_nan=False).encode("utf-8")
    text += b" " * (-len(text) % 4)
    binary.extend(b"\0" * (-len(binary) % 4))
    with path.open("wb") as output:
        output.write(struct.pack("<4sII", b"glTF", 2, 28 + len(text) + len(binary)))
        output.write(struct.pack("<I4s", len(text), b"JSON") + text)
        output.write(struct.pack("<I4s", len(binary), b"BIN\0") + binary)


if __name__ == "__main__":
    export(*read_bvh(MOTION / "LoveDance.bvh"), MOTION / "LoveDance.glb")
