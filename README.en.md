# Love Dance for Dumpster Gang

Press **V** and choose the usual dance emote. Your raccoon will perform the hand dance from the “我真的特别爱你，为什么你会流泪” clip, complete with music. The menu label and icon stay the same.

[Download the mod with music](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Mod.zip) · [Download the humanoid animation](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Motion.zip) · [中文](README.md)

![Front and side views of the dance on a simplified raccoon](preview/dance.gif)

## Install or update

Built for the Windows version on Steam (build `27465015`). No UE4SS required.

1. Close the game and extract `LoveDance-Mod.zip`.
2. Right-click Dumpster Gang in your Steam library and choose **Manage > Browse local files**.
3. Open `RaccoonGame/Content/Paks`. Put these three files next to `RaccoonGame-Windows.pak`. Replace files with the same names when updating.

```text
RaccoonGame-LoveDance_1_P.pak
RaccoonGame-LoveDance_1_P.ucas
RaccoonGame-LoveDance_1_P.utoc
```

To uninstall, close the game and remove those three files. If you still see the original dance, check for an extra folder inside `Paks` or another mod replacing the same emote.

## Optional skin · Rocket Raccoon V12

![Rocket Raccoon V12 performing LoveDance](preview/Atelier-v12-dance.gif)

This offline render pairs the Atelier V12 model with the LoveDance motion. You can skip the skin and still use the dance.

Close the game. Download all three files (`.pak`, `.ucas`, `.utoc`) from the [Atelier V12 folder](skins/Atelier-v12) and place them in `RaccoonGame/Content/Paks` without renaming them. Select Atelier in the skin menu, then press **V** and choose Dance.

The skin replaces the gray raccoon mesh and some game Blueprints. Other mods that change the same assets may conflict. To keep the dance, remove only the three `RaccoonGame-Atelier_Standalone_P` files when uninstalling the skin.

## Single-player and multiplayer

In solo play, the music starts and stops with your dance. The moves repeat every 5.13 seconds. The full 18.86-second clip plays before the music loops.

In multiplayer, anyone can start the music. If a friend joins you halfway through, the track keeps playing. The music stops when the last raccoon stops dancing.

Each computer loads its own animation and audio. If only you install the mod, you’ll see your friends do the hand dance and hear the music. They’ll see the original dance and hear no added music.

## How it works

We marked hand and foot positions in the video, estimated depth and used inverse kinematics to pose the elbows and knees. On the side turn, the shoulders rotate farther than the hips. Moving the head and neck up and forward gives the chin more room.

An Unreal Engine animation montage loops the dance. An `AnimNotifyState` counts active dancers on each computer. The first dancer starts a single audio player, and the last dancer to stop shuts it off.

## Use the motion on another character

The [motion pack](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Motion.zip) includes a standalone 22-joint humanoid rig. You can use it without the game.

* [LoveDance.glb](motion/LoveDance.glb) includes a skinned mannequin. Import it as glTF 2.0 in Blender and play `LoveDance`.
* [LoveDance.bvh](motion/LoveDance.bvh) contains the skeleton and motion in centimeters, with Y up and +Z forward. Set the import scale to `0.01` for meters.

Play 154 frames at 30 fps. The GLB repeats the first pose at the end for interpolation. To retarget the dance, align both rigs in a T-pose and map `Hips` to the pelvis with translation enabled. Check the crossed wrists and the planted foot during the one-legged steps.

After editing the BVH, run `python tools/export_glb.py` from the repository root with Python 3.10 or newer. This overwrites the GLB and expects the original joint names and ZXY rotation order.

## License

The [MIT License](LICENSE) covers the original motion, preview models and export script. You can modify them and use them commercially. Keep the copyright and permission notice when redistributing them. The game assets and music belong to their respective owners and fall outside this license.

The Atelier skin and character design are excluded from the MIT license. Rights remain with their respective owners.
