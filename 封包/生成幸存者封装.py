# -*- coding: utf-8 -*-
"""
L4D2「八人包」封装一键脚本（原来 4 个脚本合并重构）

原脚本                     现在这一步做什么
1. 生成八人包目录信息.py  → 建目录 + 写 addoninfo + 放 addonimage
2. vgui移动.py            → materials/vgui 里的界面图片
3. 手模移动.py            → models/weapons/arms 里的第一人称手模
4. 幸存者移动.py          → models/survivors 里的幸存者模型 + 两个 light 包

用法：
    1. 编译完所有模型后，只改下面 model_name 这一行的值；
    2. 在「封包」目录里运行：python 生成幸存者封装.py
    3. 产物：与本脚本同级的 {model_name}_8人包 目录，里面每个子文件夹单独打包成 VPK。

子包命名：
    八个幸存者：{model_name}forBill ... {model_name}forRochelle
    两个 light 包和比尔尸体包：{model_name}_francis_light
                              {model_name}_zoey_light
                              {model_name}_bill_deathpose

本脚本修正的旧脚本问题：
    * zoey_light 少一个文件：源文件名是 survivor_TeenAngst_light.dx90.vtx（大小写混写），
      旧的「4. 幸存者移动.py」区分大小写匹配，导致 zoey_light 只复制到 2 个文件。
      现在统一转小写匹配，3 个文件都会复制。
    * 比尔尸体模型：自动把 ../namvet_deathpose/models 整个复制到 bill_deathpose/models，
      不用再手动拷。
    * addonimage：改为读取本目录下的 addonimage.jpg，没有该 jpg 就自动跳过，
      不再每次手动输入图片路径。
    * 所有源路径都基于脚本自身位置，不依赖运行时的当前工作目录。
    * 结束时打印每个子包的文件数量并检查缺漏（.mdl/.vvd/.dx90.vtx 少哪个会直接点名），
      目录里有旧文件残留也会提示。
    * 两个 light 包和比尔尸体包的目录名加上 model_name 前缀，与幸存者子包区分更清楚。

目录约定（相对本脚本所在的「封包」目录）：
    ../models/survivors/                  幸存者模型（survivor_*.mdl / .vvd / .dx90.vtx）
    ../第一人称/models/weapons/arms/       手模（v_arms_*.mdl / .vvd / .dx90.vtx）
    ../namvet_deathpose/models/           比尔尸体模型（整个 models 目录）
    Small.vtf  Lobby.vtf  Incap.vtf       界面图片（materials/vgui）
    addonimage.jpg                        可选展示图
"""

import os
import shutil
import sys
import time

# ==========================================================================
# ★ 唯一需要手动修改的地方：模型名称 ★
# ==========================================================================
model_name = "XXX"
# ==========================================================================

# ---- 可选开关 ------------------------------------------------------------
IMAGE_FILE = "addonimage.jpg"   # 本脚本所在目录下的展示图；没有这个 jpg 就自动跳过
CLEAN_OUTPUT = False            # 改成 True 时，重建前先删除旧的 {model_name}_8人包 目录
# --------------------------------------------------------------------------

try:                            # 避免某些中文控制台编码打不出特殊字符
    sys.stdout.reconfigure(errors="replace")
except Exception:
    pass

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORK_DIR = os.path.dirname(SCRIPT_DIR)
OUTPUT_DIR = os.path.join(SCRIPT_DIR, f"{model_name}_8人包")

SURVIVOR_SRC_DIR = os.path.join(WORK_DIR, "models", "survivors")
ARMS_SRC_DIR = os.path.join(WORK_DIR, "第一人称", "models", "weapons", "arms")
DEATHPOSE_SRC_DIR = os.path.join(WORK_DIR, "namvet_deathpose", "models")

SURVIVORS = ["Bill", "Francis", "Louis", "Zoey", "Coach", "Ellis", "Nick", "Rochelle"]

# 每个幸存者：survivor_ 之后的模型标识 / v_arms_ 之后的手模标识 / vgui 映射用的键
ROLE_MODELS = {
    "Bill":     {"survivor": "namvet",    "arms": "bill",         "vgui": "bill"},
    "Francis":  {"survivor": "biker",     "arms": "francis",      "vgui": "francis"},
    "Louis":    {"survivor": "manager",   "arms": "louis",        "vgui": "louis"},
    "Zoey":     {"survivor": "teenangst", "arms": "zoey",         "vgui": "zoey"},
    "Coach":    {"survivor": "coach",     "arms": "coach_new",    "vgui": "coach"},
    "Ellis":    {"survivor": "mechanic",  "arms": "mechanic_new", "vgui": "ellis"},
    "Nick":     {"survivor": "gambler",   "arms": "gambler_new",  "vgui": "nick"},
    "Rochelle": {"survivor": "producer",  "arms": "producer_new", "vgui": "rochelle"},
}

# 附加包：短名 → 对应的 survivor_ 模型标识（None 表示尸体姿势模型，模型另从别处复制）
# 实际目录名是 {model_name}_{短名}，例如 kuro_Cocktail_Observer_zoey_light
EXTRA_FOLDERS = {
    "francis_light":  {"survivor": "biker_light",     "content": "Francis"},
    "zoey_light":     {"survivor": "teenangst_light", "content": "Zoey"},
    "bill_deathpose": {"survivor": None,              "content": "Bill"},
}

# 界面图片映射：源文件 → {角色键: 目标文件名}
VGUI_MAP = {
    "Small.vtf": {
        "nick": "s_panel_gambler.vtf",
        "ellis": "s_panel_mechanic.vtf",
        "rochelle": "s_panel_producer.vtf",
        "coach": "s_panel_coach.vtf",
        "bill": "s_panel_namvet.vtf",
        "zoey": "s_panel_teenangst.vtf",
        "louis": "s_panel_manager.vtf",
        "francis": "s_panel_biker.vtf",
    },
    "Lobby.vtf": {
        "nick": "s_panel_lobby_gambler.vtf",
        "ellis": "s_panel_lobby_mechanic.vtf",
        "rochelle": "s_panel_lobby_producer.vtf",
        "coach": "s_panel_lobby_coach.vtf",
        "bill": "select_bill.vtf",
        "zoey": "select_zoey.vtf",
        "louis": "select_louis.vtf",
        "francis": "select_francis.vtf",
    },
    "Incap.vtf": {
        "nick": "s_panel_gambler_incap.vtf",
        "ellis": "s_panel_mechanic_incap.vtf",
        "rochelle": "s_panel_producer_incap.vtf",
        "coach": "s_panel_coach_incap.vtf",
        "bill": "s_panel_namvet_incap.vtf",
        "zoey": "s_panel_teenangst_incap.vtf",
        "louis": "s_panel_manager_incap.vtf",
        "francis": "s_panel_biker_incap.vtf",
    },
}

ADDONINFO_TEMPLATE = '''"AddonInfo"
{{
    addonSteamAppID          550
    addontitle               "{title}"
    addonversion             1.0.0

    addonauthor              "糯米饭团"
    addonauthorSteamID       "yulily"
 
    addonDescription        "该模组由作者糯米饭团制作，禁止二次倒卖等行为"

    addonContent_Survivor {flag} "{survivor}"
}}'''

# 一个完整模型必须有的三个文件后缀
REQUIRED_SUFFIXES = (".mdl", ".vvd", ".dx90.vtx")

WARNINGS = []
ERRORS = []
COPIED = {}      # 子包文件夹名 → {类别: 本次复制的文件数}


# --------------------------------------------------------------------------
# 小工具
# --------------------------------------------------------------------------
def warn(message):
    WARNINGS.append(message)
    print(f"  [警告] {message}")


def error(message):
    ERRORS.append(message)
    print(f"  [错误] {message}")


def record(folder, category, count):
    COPIED.setdefault(folder, {})[category] = count


def survivor_folder(role):
    return f"{model_name}for{role}"


def extra_folder(key):
    return f"{model_name}_{key}"


def folder_path(folder):
    return os.path.join(OUTPUT_DIR, folder)


def all_folders():
    return ([survivor_folder(r) for r in SURVIVORS]
            + [extra_folder(k) for k in EXTRA_FOLDERS])


def index_source(directory, prefix):
    """按「prefix 之后、第一个 '.' 之前」的标识（统一小写）给文件分组。

    这样 survivor_TeenAngst_light.dx90.vtx 和 survivor_teenangst_light.mdl
    会归到同一个 teenangst_light 组 —— 旧脚本就是因为大小写不同而漏拷。
    """
    index = {}
    if not os.path.isdir(directory):
        return index
    plen = len(prefix)
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if not os.path.isfile(path):
            continue
        if name[:plen].lower() != prefix:
            continue
        key = name[plen:].split(".")[0].lower()
        index.setdefault(key, []).append(name)
    return index


def missing_suffixes(names):
    """.mdl / .vvd / .dx90.vtx 里缺哪几个（不分大小写）。"""
    lower = [n.lower() for n in names]
    return [suffix for suffix in REQUIRED_SUFFIXES
            if not any(n.endswith(suffix) for n in lower)]


def copy_files(src_dir, names, dst_dir):
    os.makedirs(dst_dir, exist_ok=True)
    for name in names:
        shutil.copy2(os.path.join(src_dir, name), os.path.join(dst_dir, name))


def count_files(directory, prefix=""):
    if not os.path.isdir(directory):
        return 0
    total = 0
    for _, _, files in os.walk(directory):
        total += sum(1 for f in files if f.lower().startswith(prefix))
    return total


def write_addoninfo(folder, title, flag, survivor):
    text = ADDONINFO_TEMPLATE.format(title=title, flag=flag, survivor=survivor)
    with open(os.path.join(folder, "addoninfo.txt"), "w", encoding="utf-8") as fp:
        fp.write(text)


# --------------------------------------------------------------------------
# 各步骤
# --------------------------------------------------------------------------
def check_paths():
    print("路径检查：")
    for label, path in (
        ("脚本目录    ", SCRIPT_DIR),
        ("工程根目录  ", WORK_DIR),
        ("幸存者模型源", SURVIVOR_SRC_DIR),
        ("第一人称手模", ARMS_SRC_DIR),
        ("尸体模型源  ", DEATHPOSE_SRC_DIR),
    ):
        state = "[存在]" if os.path.isdir(path) else "[缺失]"
        print(f"  {label}: {path}  {state}")


def create_structure():
    print(f"\n[1/6] 创建八人包目录结构 + addoninfo：{OUTPUT_DIR}")

    if CLEAN_OUTPUT and os.path.isdir(OUTPUT_DIR):
        shutil.rmtree(OUTPUT_DIR)
        print("      已清空旧的八人包目录")

    for folder in all_folders():
        os.makedirs(folder_path(folder), exist_ok=True)

    for role in SURVIVORS:
        folder = folder_path(survivor_folder(role))
        os.makedirs(os.path.join(folder, "materials", "vgui"), exist_ok=True)
        os.makedirs(os.path.join(folder, "models"), exist_ok=True)
        write_addoninfo(folder, f"{model_name} Replace for {role}", 1, role)

    for key, meta in EXTRA_FOLDERS.items():
        folder = folder_path(extra_folder(key))
        os.makedirs(os.path.join(folder, "models"), exist_ok=True)
        write_addoninfo(folder, f"{model_name} Replace for {key}", 0, meta["content"])

    print(f"      已生成 {len(all_folders())} 个子包目录与 addoninfo.txt")


def copy_addon_image():
    print(f"\n[2/6] 复制展示图 {IMAGE_FILE}")
    image = os.path.join(SCRIPT_DIR, IMAGE_FILE)
    if not os.path.isfile(image):
        print(f"      本目录下没有 {IMAGE_FILE}，跳过")
        return
    for folder in all_folders():
        shutil.copy2(image, os.path.join(folder_path(folder), "addonimage.jpg"))
    print(f"      已复制到 {len(all_folders())} 个子包")


def copy_vgui():
    print("\n[3/6] 复制界面图片 → materials/vgui")
    for name in VGUI_MAP:
        if not os.path.isfile(os.path.join(SCRIPT_DIR, name)):
            warn(f"缺少界面图片源文件：{name}（应在 {SCRIPT_DIR}）")

    total = 0
    for role in SURVIVORS:
        folder = survivor_folder(role)
        dst_dir = os.path.join(folder_path(folder), "materials", "vgui")
        os.makedirs(dst_dir, exist_ok=True)
        copied = 0
        for src_name, table in VGUI_MAP.items():
            dst_name = table.get(role.lower())
            if not dst_name:
                continue
            src = os.path.join(SCRIPT_DIR, src_name)
            if os.path.isfile(src):
                shutil.copy2(src, os.path.join(dst_dir, dst_name))
                copied += 1
        record(folder, "vgui", copied)
        total += copied
    print(f"      已复制 {total} 个界面图片文件")


def copy_arms():
    print("\n[4/6] 复制第一人称手模 → models/weapons/arms")
    index = index_source(ARMS_SRC_DIR, "v_arms_")
    if not index:
        error(f"手模源目录不存在或为空：{ARMS_SRC_DIR}")
        return

    total = 0
    for role in SURVIVORS:
        folder = survivor_folder(role)
        key = ROLE_MODELS[role]["arms"]
        names = sorted(index.get(key, []))
        if not names:
            error(f"{folder} 的手模缺失：应存在 v_arms_{key}.mdl/.vvd/.dx90.vtx")
            record(folder, "arms", 0)
            continue
        missing = missing_suffixes(names)
        if missing:
            error(f"{folder}：手模 {key} 缺少 {', '.join(missing)}（现有：{', '.join(names)}）")
        dst = os.path.join(folder_path(folder), "models", "weapons", "arms")
        copy_files(ARMS_SRC_DIR, names, dst)
        record(folder, "arms", len(names))
        total += len(names)
    print(f"      已复制 {total} 个手模文件")


def copy_survivors():
    print("\n[5/6] 复制幸存者模型 → models/survivors（含 francis_light / zoey_light）")
    index = index_source(SURVIVOR_SRC_DIR, "survivor_")
    if not index:
        error(f"幸存者模型源目录不存在或为空：{SURVIVOR_SRC_DIR}")
        return

    targets = [(survivor_folder(role), ROLE_MODELS[role]["survivor"]) for role in SURVIVORS]
    for key, meta in EXTRA_FOLDERS.items():
        if meta["survivor"]:
            targets.append((extra_folder(key), meta["survivor"]))

    total = 0
    for folder, key in targets:
        names = sorted(index.get(key, []))
        if not names:
            error(f"{folder} 的模型缺失：应存在 survivor_{key}.mdl/.vvd/.dx90.vtx")
            record(folder, "survivor", 0)
            continue
        missing = missing_suffixes(names)
        if missing:
            error(f"{folder}：模型 {key} 缺少 {', '.join(missing)}（现有：{', '.join(names)}）")
        dst = os.path.join(folder_path(folder), "models", "survivors")
        copy_files(SURVIVOR_SRC_DIR, names, dst)
        record(folder, "survivor", len(names))
        total += len(names)
    print(f"      已复制 {total} 个幸存者模型文件")


def copy_deathpose():
    folder = extra_folder("bill_deathpose")
    print(f"\n[6/6] 复制比尔尸体姿势模型 → {folder}/models")
    if not os.path.isdir(DEATHPOSE_SRC_DIR):
        error(f"尸体模型目录不存在：{DEATHPOSE_SRC_DIR}")
        record(folder, "deathpose", 0)
        return
    dst = os.path.join(folder_path(folder), "models")
    shutil.copytree(DEATHPOSE_SRC_DIR, dst, dirs_exist_ok=True)
    count = count_files(dst)
    record(folder, "deathpose", count)
    print(f"      已复制 {count} 个文件")


def summary_columns():
    """子包文件夹 → [(表头, 类别键, 相对子目录, 文件名前缀), ...]"""
    columns = {}
    for role in SURVIVORS:
        columns[survivor_folder(role)] = [
            ("模型", "survivor", os.path.join("models", "survivors"), "survivor_"),
            ("手模", "arms", os.path.join("models", "weapons", "arms"), "v_arms_"),
            ("界面", "vgui", os.path.join("materials", "vgui"), ""),
        ]
    for key, meta in EXTRA_FOLDERS.items():
        folder = extra_folder(key)
        if meta["survivor"]:
            columns[folder] = [("模型", "survivor", os.path.join("models", "survivors"), "survivor_")]
        else:
            columns[folder] = [("尸体", "deathpose", "models", "")]
    return columns


def print_summary(elapsed):
    print("\n" + "=" * 72)
    print(f"生成结果：{OUTPUT_DIR}")
    print("-" * 72)

    stale_notes = []
    for folder, columns in summary_columns().items():
        base = folder_path(folder)
        line = f"  {folder:<38}"
        for label, category, subdir, prefix in columns:
            expected = COPIED.get(folder, {}).get(category, 0)
            actual = count_files(os.path.join(base, subdir), prefix)
            line += f"{label} {expected:<3}"
            if actual != expected:
                line += "! "
                stale_notes.append(
                    f"{folder} 的 {subdir} 现有 {actual} 个文件，"
                    f"本次只复制了 {expected} 个（可能有旧文件残留，"
                    f"把 CLEAN_OUTPUT 改成 True 可以清干净再生成）")
        print(line.rstrip())

    total = count_files(OUTPUT_DIR)
    print("-" * 72)
    print(f"  共 {len(all_folders())} 个子包，{total} 个文件，用时 {elapsed:.1f} 秒")
    for note in stale_notes:
        warn(note)

    if os.path.isdir(OUTPUT_DIR):
        expected = set(all_folders())
        for name in sorted(os.listdir(OUTPUT_DIR)):
            full = os.path.join(OUTPUT_DIR, name)
            if os.path.isdir(full) and name not in expected:
                warn(f"八人包里有多余的目录：{name}（不是本次生成的名字，"
                     f"如果是旧命名的残留可以自行删除）")

    if ERRORS:
        print(f"\n  有 {len(ERRORS)} 处错误：")
        for item in ERRORS:
            print(f"    - {item}")
    if WARNINGS:
        print(f"\n  有 {len(WARNINGS)} 处警告（见上面的 [警告] 行）。")
    print("=" * 72)


# --------------------------------------------------------------------------
def main():
    start = time.time()
    print("=" * 72)
    print(f"L4D2 八人包封装    模型：{model_name}")
    print("=" * 72)

    check_paths()
    create_structure()
    copy_addon_image()
    copy_vgui()
    copy_arms()
    copy_survivors()
    copy_deathpose()
    print_summary(time.time() - start)

    if ERRORS:
        print("\n封装未完成，请先处理上面的 [错误] 项。")
        return 1
    print("\n封装完成：把八人包里的每个子文件夹分别拖进 VPK 打包工具即可。")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except OSError as exc:
        print(f"\n[错误] 文件操作失败：{exc}")
        raise SystemExit(1)
