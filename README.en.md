# Love Dance for Dumpster Gang

This mod replaces the default dance with a raccoon hand dance inspired by the viral clip set to 我真的特别爱你. Press **V** and choose the existing dance. The menu label and icon stay the same. The mod adds no music.

[Download the game mod](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Mod.zip) · [Download the humanoid animation](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Motion.zip) · [中文](README.md)

![Front and side views of the dance on a simplified raccoon](preview/dance.gif)

The preview uses a simplified model. The game keeps the original raccoons.

## Single-player and multiplayer

In single-player, press **V** and choose the dance to make your raccoon perform Love Dance.

In multiplayer, each player's game loads the animation from their own computer. If only you install the mod, you'll see Love Dance whenever you or a friend picks that emote. Your friends will see the original dance in both cases. For everyone to see Love Dance, each player needs to install the mod.

## Install on Windows (Steam)

1. Close Dumpster Gang and extract `LoveDance-Mod.zip`.
2. Right-click the game in your Steam library. Select **Manage** and then **Browse local files**.
3. Open `RaccoonGame/Content/Paks`. Place these files next to `RaccoonGame-Windows.pak`.

```text
RaccoonGame-LoveDance_1_P.pak
RaccoonGame-LoveDance_1_P.ucas
RaccoonGame-LoveDance_1_P.utoc
```

Launch the game and select the dance in the **V** menu. No mod loader is required. To uninstall, close the game and move the three files above out of `Paks`. Leave `global.*` and `RaccoonGame-Windows.*` in place.

If the original dance still plays, check for an extra folder inside `Paks` or another mod replacing the same dance. This package targets Steam build `27465015`. If the game stops launching after an update, remove the mod and try again.

## Use the motion on another character

The portable version uses a separate 22-joint humanoid rig. It works without the game. Its proportions differ from the raccoon in the preview. It has no tail or individual finger joints.

* [LoveDance.glb](motion/LoveDance.glb) contains a skinned preview mannequin and the `LoveDance` animation in meters. Import it into Blender as glTF 2.0.
* [LoveDance.bvh](motion/LoveDance.bvh) contains the skeleton and motion in centimeters, with Y up and +Z forward. Use an import scale of `0.01` for meters.

The loop lasts 154 frames at 30 fps, about 5.13 seconds. For a BVH starting on frame 1, play frames 1 through 154. The GLB adds a copy of the first pose at the end for interpolation. Omit this extra pose when looping a sequence of baked frames.

Align both rigs in a T-pose, map `Hips` to the pelvis and keep its translation. Map the spine, neck, head and limbs. Check the crossed wrists and the planted foot on the one-legged steps, especially if the target character has different proportions.

To rebuild the GLB after editing the BVH, run `python tools/export_glb.py` from the repository root with Python 3.10 or newer. This standard-library script expects the supplied joint names and ZXY rotation order. It overwrites `motion/LoveDance.glb`.

## License

The original motion, preview models and export code are available under the [MIT License](LICENSE). You may adapt them for other games and commercial projects. Include the copyright and permission notice when redistributing them.

This is an unofficial fan mod. The original game assets belong to their respective owners. This repository excludes the original game model and skeleton, the reference video and the song.
