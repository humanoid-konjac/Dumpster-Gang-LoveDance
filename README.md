# 《浣熊模拟器》特别爱你舞蹈 Mod

按 **V** 选「跳舞」，浣熊就会跟着「我真的特别爱你，为什么你会流泪」跳手势舞。Mod 替换了原来的舞蹈，菜单名称和图标不变。

[下载带音乐的 Mod](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Mod.zip) · [下载人形骨骼动画](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Motion.zip) · [English](README.en.md)

![简化模型演示手势舞的正面和侧面](preview/dance.gif)

## 安装和更新

适用于 Steam Windows 版（制作时的 Build 为 `27465015`），无需 UE4SS。

1. 退出游戏，解压 `LoveDance-Mod.zip`。
2. 在 Steam 库里右键《浣熊模拟器》，选择「管理」里的「浏览本地文件」。
3. 打开 `RaccoonGame/Content/Paks`，把下面三个文件放在 `RaccoonGame-Windows.pak` 旁边。更新时覆盖同名文件。

```text
RaccoonGame-LoveDance_1_P.pak
RaccoonGame-LoveDance_1_P.ucas
RaccoonGame-LoveDance_1_P.utoc
```

卸载时退出游戏，移走这三个文件。如果进游戏后仍是原来的舞蹈，检查文件是否多套了一层文件夹，或有其他 Mod 替换了同一个动作。

## 可选皮肤 · 火箭浣熊 V12

![火箭浣熊 V12 跳特别爱你](preview/Atelier-v12-dance.gif)

上图用 Atelier V12 模型和 LoveDance 动作离线渲染。只想跳舞的话，可以跳过皮肤安装。

退出游戏，打开 [Atelier V12 目录](skins/Atelier-v12)，分别下载三个文件（`.pak`、`.ucas`、`.utoc`），保留原名放入 `RaccoonGame/Content/Paks`。启动游戏后在皮肤菜单选择 Atelier，再按 **V** 选「跳舞」。

皮肤会替换灰色浣熊网格和部分游戏蓝图，可能与修改相同资源的 Mod 冲突。卸载皮肤时只移走三个 `RaccoonGame-Atelier_Standalone_P` 文件，保留 LoveDance 文件即可继续跳舞。

## 单人和联机

单人玩时，开始跳舞就会响起音乐，停跳时音乐也停。动作每 5.13 秒重复一次，视频里的 18.86 秒配乐播完才从头循环。

联机时，谁先跳都能放音乐。队友中途加入，音乐照常往下播，不会从头放或叠音。最后一只浣熊停下时，音乐才停。

每台电脑各自加载动作和音乐。如果只有你装了 Mod，你也能看到队友跳手势舞。队友看到的仍是原版舞蹈，也听不到这段配乐。

## 动作和音乐是怎么做的

先对照视频标出手脚的位置和前后距离，再用反向运动学（IK）算出肘膝的弯曲角度。侧转时让肩膀比胯转得更多，头颈也往上、往前移了一点，给下巴留出空间。

游戏用 Unreal Engine 的动画蒙太奇（Anim Montage）循环播放动作。动画通知状态（AnimNotifyState）在本机记录有多少只浣熊正在跳舞。第一只起舞时启动播放器，人数归零时关闭。所有浣熊共用这一份音乐。

## 把舞蹈用到其他角色上

[人形动画包](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Motion.zip)含独立的 22 关节骨架和动作，无需安装游戏。

* [LoveDance.glb](motion/LoveDance.glb) 带蒙皮和简易人形模型。用 Blender 的 glTF 2.0 导入器打开，播放 `LoveDance`。
* [LoveDance.bvh](motion/LoveDance.bvh) 只含骨架和动作，Y 轴向上，朝向 +Z。导入 Blender 时把缩放设为 `0.01`，将厘米换成米。

按 30 fps 播放 154 帧。GLB 末尾多一帧首帧姿势，供循环插值。移植时先对齐两套骨架的 T 姿势，把 `Hips` 映射到骨盆并保留位移，再检查绕手和单脚站立时的位置。

修改 BVH 后，在仓库根目录用 Python 3.10 或更高版本运行 `python tools/export_glb.py`，即可重新生成并覆盖 GLB。脚本沿用原有的关节名称和 ZXY 旋转顺序。

## 许可

自制动画、预览模型和导出脚本采用 [MIT 许可](LICENSE)，可修改和商用，分发时请保留版权及许可声明。游戏素材和配乐的权利归各自权利人所有，不在 MIT 许可范围内。

Atelier 皮肤及其角色设计不在上述 MIT 许可范围内，相关权利归各自权利人所有。
