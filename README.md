# 《浣熊模拟器》特别爱你舞蹈 Mod

把《浣熊模拟器》（Dumpster Gang）里原来的跳舞动作换成「我真的特别爱你」那段小浣熊手势舞。进游戏按 **V**，选原来的**跳舞**就能看到。菜单里的名字和图标不变，游戏里也不会加音乐。

[下载游戏补丁](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Mod.zip) · [下载人形骨骼动画](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Motion.zip) · [English](README.en.md)

![同一段舞蹈的正面和侧面预览](preview/dance.gif)

预览用的是简化模型，游戏里还是原来的浣熊。

## 单人和联机时能看到什么？

单人玩时，按 **V** 选「跳舞」，你的浣熊就会跳这段手势舞。

联机时，游戏从各自的电脑上读取舞蹈动画。假如只有你装了 Mod，无论谁选「跳舞」，你看到的都是手势舞，朋友看到的都是原版舞蹈。想一起看到手势舞，每个人都要装一份。

## 安装到 Steam Windows 版

1. 退出游戏，解压上面的 `LoveDance-Mod.zip`。只想玩的话，下载这一个压缩包就够了。
2. 在 Steam 库里右键《浣熊模拟器》，选「管理」里的「浏览本地文件」。
3. 依次打开 `RaccoonGame`、`Content`、`Paks`，把解压出来的三个文件都放进去，和 `RaccoonGame-Windows.pak` 放在同一层。

```text
RaccoonGame/Content/Paks/
    RaccoonGame-LoveDance_1_P.pak
    RaccoonGame-LoveDance_1_P.ucas
    RaccoonGame-LoveDance_1_P.utoc
```

启动游戏，按 **V** 选跳舞。无需安装 UE4SS。想换回原来的舞蹈，退出游戏后把上面这三个文件移出 `Paks` 即可。请保留游戏自带的 `RaccoonGame-Windows.*` 和 `global.*` 文件。

## 没看到新舞蹈？

先看三个文件有没有多套一层文件夹。解压到 `Paks/LoveDance-Mod/` 的话，把里面的文件移到 `Paks/`。如果还装了别的跳舞替换包，先把它移出去再试。

制作时用的是 Steam Build `27465015`。游戏更新后如果启动异常，先移出这三个文件再启动。

## 让自己的角色跳这段舞

[人形动画包](https://github.com/humanoid-konjac/Dumpster-Gang-LoveDance/releases/latest/download/LoveDance-Motion.zip)里有一套独立的 22 关节人形骨架，没装游戏也能用。和预览里的浣熊相比，人形版按人的手脚比例调过动作，没有尾巴和单独的手指关节。

| 文件 | 适合怎么用 |
| --- | --- |
| [LoveDance.glb](motion/LoveDance.glb) | 带简易人形模型、蒙皮和动画。用 Blender 的 glTF 2.0 导入器打开，播放 `LoveDance`。单位为米。 |
| [LoveDance.bvh](motion/LoveDance.bvh) | 只含骨架和动作。导入 Blender 时把缩放设为 `0.01`，把厘米换成米。源文件以 Y 轴向上，角色面朝 +Z。 |

一轮有 154 帧，按 30 帧每秒播放，约 5.13 秒。BVH 从第 1 帧开始导入时，循环范围设为 1 到 154。GLB 在第 155 帧补了与首帧相同的姿势，供播放器插值。如果转成逐帧循环的序列，去掉最后这个重复帧。

移植时先对齐两套骨架的 T 姿势，让 `Hips` 对应角色的骨盆，保留它的位移。再匹配躯干、头颈和四肢，尤其留意左右手。动作里有交叉绕手和单脚支撑，角色的臂长或腿长差别较大时，可以在这两处微调手腕和脚底的位置。

改过 BVH 后，在仓库根目录运行 `python tools/export_glb.py` 可以重新生成 GLB。脚本使用 Python 3.10 以上版本的标准库，按本仓库的骨架名称和 ZXY 旋转顺序读取文件，会覆盖 `motion/LoveDance.glb`。

## 使用许可

本项目自制的动画、简易模型和导出脚本采用 [MIT 许可](LICENSE)。可以修改、移植到其他游戏或用于商业项目，分发时请保留版权和许可声明。

这是玩家制作的非官方 Mod。游戏及其原有素材归各自权利人所有。仓库不包含原游戏的角色模型、骨架文件、参考视频或歌曲。
