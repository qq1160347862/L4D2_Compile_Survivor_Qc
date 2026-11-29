# L4D2 幸存者模型编译模板（Survivor QC Template）

求生之路 2（Left 4 Dead 2）幸存者模型的 QC 编译模板。核心只有一份 `Survivor.qci` 主模板，每个幸存者再配一个几行的 `.qc`，改几个变量就能把一套自定义模型编译成**八位幸存者 + 两个 light 模型 + 比尔尸体姿势模型 + 八套第一人称手模**。

模板基于 Starfelll 的 [ultimate_survivor_qc](https://github.com/Starfelll/L4D2_Utils/tree/master/ultimate_survivor_qc)，编译依赖 [**nekomdl**](https://steamcommunity.com/sharedfiles/filedetails/?id=3142607978) —— 模板用了 `$NekoModel`、`$DefineBone`、`$WeightList`、`$IF/$DefineMacro` 等命令，Valve 原版 `studiomdl.exe` 编不了。

> ⚠️ 本仓库是**模板骨架**：`smd/`、`dmx/`、`gltf/`、`pdgg/` 是空占位目录，模型文件与材质需要你自己放进去。直接编译会报"找不到 smd"。

---

## 内容索引

- [特性](#特性)
- [环境要求](#环境要求)
- [仓库结构](#仓库结构)
- [快速开始](#快速开始)
- [模型对照表](#模型对照表)
- [核心变量说明](#核心变量说明)
- [占位目录与默认值（重要）](#占位目录与默认值重要)
- [编译产物与打包](#编译产物与打包)
- [第一人称手模](#第一人称手模)
- [比尔尸体模型](#比尔尸体模型)
- [常见问题](#常见问题)
- [参考与致谢](#参考与致谢)

---

## 特性

- **一份模板，十个模型**：`Survivor.qci` 329 行主逻辑，各角色 `.qc` 全部只有 39 行（改 3 个 `$DefineVariable` 即可）。
- **全量动画序列声明**：`animation/teenangst_to_*.qci` 里每个角色声明 945~1196 条 `$DeclareSequence`，通过 `$IncludeModel` 直接引用游戏内的 `anim_*.mdl` / `gestures_*.mdl`，不需要手动摆放动画文件。
- **pps（泡泡鲨）骨骼适配**：`reference_pos_*` 宏用 `forceboneposrot` 强制参考骨骼位置 + `scale_fix` 缩放，把任意 ref 角色的动画套到你的骨架上（默认以 Zoey 为动画基底）。
- **IK 修正变量化**：小腿外翻 `calf_ik_fix`、脚垂直位置 `foot_ik_fix`、根骨垂直偏移 `pps_z_delta`，蹲姿陷地不用再手改骨骼。
- **两个 light 模型**：`survivor_biker_light` / `survivor_TeenAngst_light` 走单独的分支（`biker_light.qci` / `teenangst_light.qci`），序列大幅精简。
- **L4N 紫皮信息内置**：`$KeyValues` 里的 `purple_mood` 块（`name` / `name_suffix` / `scale` / `player_foot`）已写好，配 L4N 可直接显示自定义名。
- **一键封装脚本**：`封包/生成幸存者封装.py` 自动生成 11 个子包目录（8 幸存者 + 2 light + 尸体），连 `addoninfo`、`vgui` 界面图、手模、尸体模型一起摆好。

---

## 环境要求

| 依赖 | 说明 |
| --- | --- |
| **nekomdl 2.3.0** | 编译器本体（支持 `$NekoModel` / `$WeightList` / `$DefineBone`），放到 `PATH` 里或与批处理同目录。 |
| 游戏原版动画 | 模板用 `$IncludeModel survivors/anim_TeenAngst.mdl` 之类引用原版动画模型，编译时需能从游戏 `models/survivors/` 找到。 |
| 你的模型文件 | `smd/body.smd`（身体）、`smd/face.smd`（脸）、可选的 `dmx/`、`gltf/`、`pdgg/`。 |
| 材质 | 路径由 `materials.qci` 的 `$cdmaterials` 决定（`models\survivors\`、`models\survivors\TeenAngst\`），VTF / VMT 放对应位置即可。 |
| L4N（可选） | 自定义角色支持插件，会读模板 `$KeyValues` 里的 `purple_mood` 块（显示名 / 脚部陷地 / 模型缩放）。想用这些功能时需要。 |
| Python 3（可选） | 只在用 `封包/生成幸存者封装.py` 时需要，纯标准库，无需装包。 |

---

## 仓库结构

```text
L4D2_Compile_Survivor_Qc/
├─ Survivor.qci                 # ★ 主模板，所有角色共用（变量、NekoModel、bodygroup、序列、KeyValues）
├─ bodygroup.qci                # 身体组 / 可动附件（脸、头发…）定义
├─ materials.qci                # $cdmaterials 材质搜索路径
├─ flexbone.qci                 # 飘骨（jigglebone）入口 → include pdgg/flexbone.qci
├─ survivor.vrd                 # 程序化骨骼（VRD）定义，当前 0 字节占位
├─ Zoey_teenangst.qc            # ★ 每个角色一个 QC，只改 3 个变量 + 附件宏
├─ Bill_namvet.qc
├─ Coach.qc  Ellis_mechanic.qc  Louis_manager.qc  Nick_gambler.qc  Rochelle_producer.qc
├─ Francis_biker.qc  Francis_biker_light.qc  Zoey_teenangst_light.qc
├─ 批量编译幸存者.bat             # ★ 一键编译全部 10 个模型
│
├─ qci/                         # 骨骼 / 碰撞盒 / IK / 附件坐标 等基础定义
│  ├─ DefineBones.qci           # 285 行 $DefineBone 骨骼定义（含 release 分支）
│  ├─ attachment.qci            # att_* 附件坐标宏（eyes/mouth/pistol/primary…）
│  ├─ box.qci                   # HBoxSet "L4D" 命中盒
│  ├─ animation.qci             # ikchain / IKAutoPlayLock / body_pitch 姿态参数
│  ├─ collision.qci             # 备用：$collisionjoints 布娃娃物理（默认未 include）
│  ├─ attachment_old.qci        # 备用：旧版附件坐标
│  └─ flex_rules.qci(_simple)   # 表情 eyeball / eyelid 规则示例（默认注释）
│
├─ animation/                   # 动画声明
│  ├─ pps.qci                   # ★ 泡泡鲨适配：scale_fix、reference_pos_*、usqc idle 宏
│  ├─ teenangst_to_biker.qci    # ★ ref=Zoey → 目标角色，每个目标一份（945~1196 条序列）
│  ├─ teenangst_to_coach.qci  … 共 8 份
│  ├─ biker_light.qci           # light 模型专用（7 条序列）
│  ├─ teenangst_light.qci
│  └─ kesp/                     # 与上一级同名，但多一行 $includemodel "survivors/KSEP.mdl"
│
├─ anims/                       # 自带动画素材
│  ├─ ref.smd                   # 参考姿势
│  ├─ sexyIdle.smd              # use_other_idle_anim=1 时的待机
│  ├─ ragdoll.smd               # ACT_DIERAGDOLL 死亡布娃娃
│  ├─ usqc_idle.fbx             # usqc_idle_anim 01~03
│  ├─ light_model_amims.dmx     # light 模型的动画源
│  └─ TeenAngst.smd
├─ gltf/emotion.glb             # 表情集合（16.6 MB，$NekoModel faceeffect 可用）
├─ dmx/  smd/  pdgg/            # ← 空占位，放你自己的文件
│
├─ namvet_deathpose/            # 比尔尸体姿势模型（$staticprop）
│  ├─ namvet_deathpose.qc
│  ├─ namvet_deathpose_animation.qci / _bone.qci / _box.qci
│  ├─ namvet_deathpose.smd
│  └─ namvet_deathpose_anims/Bill_Death_Pose.smd
│
├─ 第一人称/                     # 第一人称手模
│  ├─ v_arms.qc                 # ★ 一份 QC，靠 -Darms_name 编译八套
│  ├─ qci/bone.qci              # $bonemerge 骨骼合并表
│  ├─ materials.qci  survivorarm.vrd
│  ├─ 批量编译手模.bat
│  └─ 旧模板/                    # 旧的八份独立 v_arms_*.qc
│
├─ 封包/                         # 打包
│  └─ 生成幸存者封装.py           # ★ 生成 11 个子包目录 + addoninfo
│
├─ 旧模板/                       # 历史备份：旧 gestures 模板（.mdl/.ani 二进制，24.7 MB）
└─ 旧模板2/                      # 历史备份：更早的整套模板（31.2 MB）
```

`旧模板/` 与 `旧模板2/` 是历史版本，**不参与编译**，只作参考；确认用不上可以整目录删掉，仓库体积能瘦掉 56 MB。

---

## 快速开始

### 0. 取到模板

```bash
git clone https://github.com/qq1160347862/L4D2_Compile_Survivor_Qc
```

### 1. 准备模型

把模型放进对应目录（路径在 `Survivor.qci` 第 18 行 `$DefineVariable custom_model "smd/body.smd"`）：

```text
smd/body.smd      ← 身体（必须，BodyGroup "body" 引用它）
smd/face.smd      ← 脸（$NekoModel "faceeffect" 引用）
dmx/other.dmx     ← 可选：Blender 形态键
gltf/others.glb   ← 可选：集合导入
pdgg/flexbone.qci ← 可选：飘骨定义
```

### 2. 改角色变量

打开任一角色的 `.qc`，只改三行：

```qc
$ModelName "survivors/survivor_teenangst.mdl"   // 输出路径
$DefineVariable survivor teenangst              // 该角色对应的原版标识
$DefineVariable survivor_name Zoey              // 显示名
```

再按需增删 `$att_*` 附件行（这些宏在 `qci/attachment.qci` 里定义，共 28 个，默认十个 QC 全带上）。

### 3. 编译

```bat
:: 编译全部 10 个模型
双击 批量编译幸存者.bat
```

或单独编一个：

```bat
nekomdl -quiet -outdir "%~dp0" -parsecompletion -Drelease 1 Zoey_teenangst.qc
```

参数含义：

| 参数 | 作用 |
| --- | --- |
| `-quiet` | 减少输出 |
| `-outdir "%~dp0"` | 输出到模板根目录（会在根目录生成 `models/`） |
| `-parsecompletion` | 解析补全动画 |
| `-Drelease 1` | 定义 `release`，影响 `DefineBones.qci` 的骨骼分支（保持开启） |

> `批量编译幸存者.bat` 第 4 行是 `cd ./survivor`。如果你的 `.qc` 放在模板根目录，这一行会提示找不到路径但**不会中断**（脚本没检查它的返回值），后面的编译照样在根目录执行；如果你习惯把 QC 统一放进 `survivor/` 子目录，就保持原样。

---

## 模型对照表

| QC 文件 | `survivor` | `survivor_name` | `$ModelName` | 动画基底 |
| --- | --- | --- | --- | --- |
| `Bill_namvet.qc` | `namvet` | Bill | `survivors/survivor_namvet.mdl` | `teenangst_to_namvet.qci` |
| `Francis_biker.qc` | `biker` | Francis | `survivors/survivor_biker.mdl` | `teenangst_to_biker.qci` |
| `Francis_biker_light.qc` | `biker_light` | Francis_light | `survivors/survivor_biker_light.mdl` | `biker_light.qci` |
| `Louis_manager.qc` | `manager` | Louis | `survivors/survivor_manager.mdl` | `teenangst_to_manager.qci` |
| `Zoey_teenangst.qc` | `teenangst` | Zoey | `survivors/survivor_teenangst.mdl` | `teenangst_to_teenangst.qci` |
| `Zoey_teenangst_light.qc` | `teenangst_light` | Zoey_light | `survivors/survivor_TeenAngst_light.mdl` | `teenangst_light.qci` |
| `Coach.qc` | `coach` | Coach | `survivors/survivor_coach.mdl` | `teenangst_to_coach.qci` |
| `Ellis_mechanic.qc` | `mechanic` | Ellis | `survivors/survivor_mechanic.mdl` | `teenangst_to_mechanic.qci` |
| `Nick_gambler.qc` | `gambler` | Nick | `survivors/survivor_gambler.mdl` | `teenangst_to_gambler.qci` |
| `Rochelle_producer.qc` | `producer` | Rochelle | `survivors/survivor_producer.mdl` | `teenangst_to_producer.qci` |

> 注意 `Zoey_teenangst_light.qc` 的 `$ModelName` 是 `survivor_TeenAngst_light.mdl`（大小写混写），其余 light 是 `survivor_biker_light.mdl`。这不是笔误，原版文件名就这样；`封包/生成幸存者封装.py` 用全小写匹配来兼容这个差异。

各角色序列数量（`$DeclareSequence` 条数）：

| 声明文件 | 序列数 | `$IncludeModel` |
| --- | --- | --- |
| `teenangst_to_teenangst.qci` | 945 | 2 |
| `teenangst_to_producer.qci` | 967 | 5 |
| `teenangst_to_coach.qci` | 1056 | 5 |
| `teenangst_to_gambler.qci` | 1104 | 5 |
| `teenangst_to_mechanic.qci` | 1108 | 5 |
| `teenangst_to_namvet.qci` | 1117 | 4 |
| `teenangst_to_manager.qci` | 1190 | 4 |
| `teenangst_to_biker.qci` | 1196 | 4 |

---

## 核心变量说明

全部集中在 `Survivor.qci` 开头（第 3~22 行）：

```qc
$FileBufferSize 32
$DefineVariable custom_model_name "XXX"
$DefineVariable pps_z_delta 0
$DefineVariable foot_ik_fix 0
$DefineVariable calf_ik_fix 0
$DefineVariable custom_weapon_attachment 0
$DefineVariable custom_model "smd/body.smd"
$DefineVariable ref_survivor teenangst
$DefineVariable usqc_idle_anim 01
$DefineVariable use_other_idle_anim 1
// $DefineVariable spb_scale
```

| 变量 | 默认 | 作用 |
| --- | --- | --- |
| `$FileBufferSize` | `32` | 编译缓冲。模型特别复杂（顶点多）时往大调 `8/16/32/64…`，配合 `$MaxVerts` 调小可解栈溢出。 |
| `custom_model_name` | `"XXX"` | L4N 紫皮显示名，同时写进 `purple_mood.name`。 |
| `pps_z_delta` | `0` | 根骨（Pelvis）垂直位置微调，**正数向下、负数向上**。人物悬空/陷地时用。 |
| `foot_ik_fix` | `0` | 脚 IK 修正（1、2、3…），修蹲姿脚尖陷地。 |
| `calf_ik_fix` | `0` | 小腿外翻修正，从 `0.5` 起试。 |
| `custom_model` | `"smd/body.smd"` | 模型基底路径。一般不切，切换请改 `bodygroup.qci`。 |
| `ref_survivor` | `teenangst` | 借用谁的动作。可选 `auto`、`namvet`、`coach`、`mechanic`、`biker`、`manager`、`gambler`、`producer`、`teenangst`（男角色可写 `bill` 等其他名字）。`auto` = 跟着 `survivor` 自动选。 |
| `usqc_idle_anim` | `01` | usqc 待机动画编号，`01`~`03`。 |
| `use_other_idle_anim` | `1` | `1` = 用 `anims/sexyIdle.smd`（自定义待机）；`0` = 用 `usqc_idle_anim` 对应的 `usqc_idle.fbx`。 |
| `spb_scale` | 注释 | 小人比例。**建议用 L4N 自带的缩放**，无特殊需求保持注释。开启后会 `$IncludeModel spb/<N>x` 并重算 `scale_fix`。 |
| `scale_fix`（`pps.qci`） | `1.0` | 实际生效的缩放系数，注释说明 `scale_fix = 1.0 / $Scale`。 |

另外 `Survivor.qci` 第 161 行有 `$DefineVariable dance 0`，改成 `1` 会额外声明 `****dance` 舞蹈序列（需要对应动画资源）。

---

## 占位目录与默认值（重要）

这几处是模板里**默认开着、但指向不存在的文件**的引用。第一次编译报"找不到文件"时按顺序检查：

1. **`bodygroup.qci` 里有三段同名 `other` 示例同时生效**，分别在 `dmx/other.dmx`、`smd/other.smd`、`gltf/others.glb` 里：
   - 第 13~23 行：`$NekoModel "other"` + `dmx`（Blender 形态键写法，文件注释说"dmx 格式 5-18 版容易编译不过"，推荐用下面两种）
   - 第 25~41 行：`$Model "other"` + `smd` + `.vta`（**作者推荐**）
   - 第 43~53 行：`$NekoModel "other"` + `gltf` 集合导入

   **实际使用时只保留你需要的一种，其余整段注释掉**，并把路径换成你自己的文件。

2. **`Survivor.qci` 第 24~48 行 `$NekoModel "faceeffect"`** 默认引用 `smd/face.smd`；下面的 dmx / gltf 表情写法都是注释状态，按需启用。

3. **`flexbone.qci` → `pdgg/flexbone.qci`**：本仓库的 `pdgg/` 是空目录（`.gitkeep` 占位），**没有 `flexbone.qci`**。如果你的模型需要飘骨，请自行补这个文件；不需要飘骨时也要保证该 include 能找到文件（或把 `flexbone.qci` 里的 include 注释掉）。

4. **`survivor.vrd` 是 0 字节**：`$proceduralbones "survivor.vrd"` 引用它。需要程序化骨骼时替换成真实 VRD 文件。

5. **`qci/collision.qci` 与 `qci/attachment_old.qci` 没有被任何文件 include**，属于备用参考。因此模板默认**不生成 `.phy`**（打包脚本也只要求 `.mdl` / `.vvd` / `.dx90.vtx`）。需要布娃娃物理时，自己 `$include "qci/collision.qci"` 并补上它引用的 `survivor_teenangst_physics.smd`。

---

## 编译产物与打包

编译（`-outdir` 指向模板根）后会在根目录生成：

```text
models/survivors/
├─ survivor_teenangst.mdl
├─ survivor_teenangst.vvd
├─ survivor_teenangst.dx90.vtx
├─ survivor_teenangst_light.ani      # light 模型的 .ani
└─ … 共 10 套
```

`Survivor.qci` 结尾有一段被注释掉的**原版模型 CRC32 清单**（`survivor_*.mdl/.vvd/.dx90.vtx`、`anim_*.mdl`、`gestures_*.mdl`），校对用；注释里还有各角色缩放参考值：

```text
Nick  gambler 1.0     Ellis mechanic 0.955    Rochelle producer 0.888    Coach coach 1.05
Bill  namvet          Louis manager 1.05      Francis biker 1.05         Zoey teenangst
```

### 一键封装

改 `封包/生成幸存者封装.py` 第 51 行的 `model_name`，然后在该目录运行：

```bash
python 生成幸存者封装.py
```

产物 `{model_name}_8人包/`，包含 11 个子目录，每个单独打成 VPK：

| 子包 | 内容 |
| --- | --- |
| `{model_name}forBill` … `forRochelle` | 八个幸存者模型 |
| `{model_name}_francis_light` | Francis light 模型 |
| `{model_name}_zoey_light` | Zoey light 模型 |
| `{model_name}_bill_deathpose` | 比尔尸体模型 |

脚本会自动写 `addoninfo`、拷 `materials/vgui` 界面图（需要 `Small.vtf` / `Lobby.vtf` / `Incap.vtf` 放在 `封包/` 目录）、拷手模与尸体模型，并在结束时报每个子包的文件数、点名缺漏（少 `.mdl` / `.vvd` / `.dx90.vtx` 会直接说）。`封包/addonimage.jpg` 存在时自动作为展示图。

---

## 第一人称手模

`第一人称/v_arms.qc` 是**一份 QC 编八套手模**，靠 `-Darms_name` 区分：

```bat
:: 批量
双击 第一人称/批量编译手模.bat

:: 单个
nekomdl -quiet -outdir "%~dp0" -parsecompletion -Drelease 1 -Darms_name zoey v_arms.qc
```

`arms_name` 取值 → 输出名字后缀：

| `arms_name` | 输出 | 对应角色 |
| --- | --- | --- |
| `bill` | `v_arms_bill.mdl` | Bill |
| `coach_new` | `v_arms_coach_new.mdl` | Coach |
| `mechanic_new` | `v_arms_mechanic_new.mdl` | Ellis |
| `francis` | `v_arms_francis.mdl` | Francis |
| `louis` | `v_arms_louis.mdl` | Louis |
| `gambler_new` | `v_arms_gambler_new.mdl` | Nick |
| `producer_new` | `v_arms_producer_new.mdl` | Rochelle |
| `zoey` | `v_arms_zoey.mdl` | Zoey |

手模的骨骼不是在 QC 里写的，而是 `qci/bone.qci` 里 56 行 `$bonemerge` 直接合并原版手模骨架；`survivorarm.vrd` 提供程序化骨骼。`第一人称/旧模板/` 里是更早的八份独立 `.qc`（各自写死模型名），现在已被 `-Darms_name` 方案取代。

---

## 比尔尸体模型

`namvet_deathpose/` 是 `$staticprop` 尸体姿势模型，输出到 `survivors/NamVet/namvet_deathpose.mdl`：

```bat
cd namvet_deathpose
nekomdl -quiet -outdir "%~dp0" -parsecompletion -Drelease 1 namvet_deathpose.qc
```

- 姿势来自 `namvet_deathpose_anims/Bill_Death_Pose.smd`
- 材质路径 `$cdmaterials "yulily\XXX"`（按需改）
- 带 `purple_mood` 信息，`name_suffix` 固定为 `bill_deathpose`
- 打包脚本会把整个 `namvet_deathpose/models` 拷进 `{model_name}_bill_deathpose`

---

## 常见问题

**Q：编译报 `unable to open file "smd/body.smd"` / `dmx/other.dmx`？**
本仓库是模板骨架，`smd/`、`dmx/`、`gltf/` 都是空的。要么放入自己的文件，要么把 `bodygroup.qci` 里用不到的 `other` 段和 `Survivor.qci` 的 `faceeffect` 段注释掉。

**Q：报 `could not find include file "pdgg/flexbone.qci"`？**
见[占位目录](#占位目录与默认值重要)第 3 条：补文件或注释掉 `flexbone.qci` 里的 include。

**Q：人物悬空 / 陷进地面？**
先调 `pps_z_delta`（正数向下），再考虑 `foot_ik_fix`（蹲姿脚尖陷地）和 `calf_ik_fix`（小腿外翻）。

**Q：动作错位 / 肢体乱飞？**
说明 `ref_survivor` 选的动画基底和骨架不匹配。默认 `teenangst`；换 `auto` 让模板跟着 `survivor` 自动选，或显式指定 `namvet`/`coach` 等。同时确认 `animation/teenangst_to_<你的角色>.qci` 存在。

**Q：为什么 light 模型序列那么少？**
`biker_light.qci` / `teenangst_light.qci` 只声明 7 条序列（`corrective_animation`、`animHack`、`dlc1_intro_*` 等），light 模型是给低配/远景用的，不需要全量。

**Q：`animation/kesp/` 和上一级的同名文件差在哪？**
`kesp/` 版本多一行 `$includemodel "survivors/KSEP.mdl"`，用于额外引用 KSEP 模型的动画。

**Q：`.qc` 里 `$att_*` 少了几个会有问题？**
附件数量取决于你的模型，但原版靠这些附件挂枪、手电、弹药包；漏掉 `$att_primary` / `$att_pistol` 会让武器错位。附件坐标定义在 `qci/attachment.qci`。

**Q：想要 `.phy` 物理文件？**
模板默认不生成（`qci/collision.qci` 未启用）。见[占位目录](#占位目录与默认值重要)第 5 条。

---

## 参考与致谢

- 主模板来自 **Starfelll** 的 [ultimate_survivor_qc](https://github.com/Starfelll/L4D2_Utils/tree/master/ultimate_survivor_qc)（`Survivor.qci` 第 1 行保留了出处）。
- 编译器 [nekomdl](https://steamcommunity.com/sharedfiles/filedetails/?id=3142607978) © starfelll，支持 `$NekoModel` / `$WeightList` / `$DefineBone` 等扩展命令。
- 动画序列声明、pps 适配、light 分支、封装脚本与本文档为本仓库整理补充的部分。
- 本仓库整理与打包脚本：糯米饭团（yulily）。

> 模板与脚本仅用于模型编译流程参考；`旧模板/`、`旧模板2/` 内的二进制模型为历史备份，请勿二次倒卖或商用分发。
