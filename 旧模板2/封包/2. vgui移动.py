# 用python写一个脚本，实现以下功能：
# 定义路径A，将路径A下的Incap.vtf、Small.vtf和Lobby.vtf通过以下3个映射关系复制文件:
# Small.vtf:
# nick：s_panel_gambler.vtf
# ellis：s_panel_mechanic.vtf
# Rochelle：s_panel_producer.vtf
# coach：s_panel_coach.vtf
# bill：s_panel_namvet.vtf
# zoey：s_panel_teenangst.vtf
# louis：s_panel_manager.vtf
# Francis：s_panel_biker.vtf
# Lobby.vtf:
# nick：s_panel_lobby_gambler.vtf
# ellis：s_panel_lobby_mechanic.vtf
# Rochelle：s_panel_lobby_producer.vtf
# coach：s_panel_lobby_coach.vtf
# bill：select_bill.vtf
# zoey：select_zoey.vtf
# louis：select_louis.vtf
# Francis：select_francis.vtf
# Incap.vtf:
# nick：s_panel_gambler_incap.vtf
# ellis：s_panel_mechanic_incap.vtf
# Rochelle：s_panel_producer_incap.vtf
# coach：s_panel_coach_incap.vtf
# bill：s_panel_namvet_incap.vtf
# zoey：s_panel_teenangst_incap.vtf
# louis：s_panel_manager_incap.vtf
# Francis：s_panel_biker_incap.vtf

# 即Small.vtf复制为s_panel_gambler.vtf等。
# Lobby.vtf复制为s_panel_lobby_gambler.vtf等。
# Incap.vtf复制为s_panel_gambler_incap.vtf等。

# 定义路径B，将之前复制好的文件移动到路径B下，定义分隔符为"for",遍历路径B下中带有分隔符的文件夹，并取分隔符之后的字符与以上3个映射表进行匹配，
# 如XXXforNick文件夹取出Nick，与映射表中的nick进行匹配，匹配成功后将s_panel_gambler.vtf、s_panel_lobby_gambler.vtf和s_panel_gambler_incap.vtf
# 移动到XXXforNick文件夹下的materials/vgui目录下

# 全部操作完成后，控制台打印"文件移动完成"。
import os
import shutil

#定义模型名称
model_name = "XXX"

# 配置路径（使用时请修改为实际路径）
path_a = os.getcwd()  # 原始文件路径
path_b = os.path.join(path_a, f"{model_name}_8人包")  # 目标根路径

# 定义映射关系
mappings = {
    "Small.vtf": {
        "nick": "s_panel_gambler.vtf",
        "ellis": "s_panel_mechanic.vtf",
        "rochelle": "s_panel_producer.vtf",
        "coach": "s_panel_coach.vtf",
        "bill": "s_panel_namvet.vtf",
        "zoey": "s_panel_teenangst.vtf",
        "louis": "s_panel_manager.vtf",
        "francis": "s_panel_biker.vtf"
    },
    "Lobby.vtf": {
        "nick": "s_panel_lobby_gambler.vtf",
        "ellis": "s_panel_lobby_mechanic.vtf",
        "rochelle": "s_panel_lobby_producer.vtf",
        "coach": "s_panel_lobby_coach.vtf",
        "bill": "select_bill.vtf",
        "zoey": "select_zoey.vtf",
        "louis": "select_louis.vtf",
        "francis": "select_francis.vtf"
    },
    "Incap.vtf": {
        "nick": "s_panel_gambler_incap.vtf",
        "ellis": "s_panel_mechanic_incap.vtf",
        "rochelle": "s_panel_producer_incap.vtf",
        "coach": "s_panel_coach_incap.vtf",
        "bill": "s_panel_namvet_incap.vtf",
        "zoey": "s_panel_teenangst_incap.vtf",
        "louis": "s_panel_manager_incap.vtf",
        "francis": "s_panel_biker_incap.vtf"
    }
}

def process_files():
    # 第一步：复制文件到目标根目录
    for filename in ["Small.vtf", "Lobby.vtf", "Incap.vtf"]:
        src_file = os.path.join(path_a, filename)
        for role, new_name in mappings[filename].items():
            dest = os.path.join(path_b, new_name)
            shutil.copy2(src_file, dest)

    # 第二步：处理目标路径中的文件夹
    for root, dirs, _ in os.walk(path_b):
        for dir_name in dirs:
            if "for" in dir_name:
                # 解析角色名称
                parts = [p.strip().lower() for p in dir_name.split("for")]
                if len(parts) < 2:
                    continue
                
                role = parts[-1]
                target_files = [
                    mappings["Small.vtf"].get(role, ""),
                    mappings["Lobby.vtf"].get(role, ""),
                    mappings["Incap.vtf"].get(role, "")
                ]
                
                # 验证所有文件都存在
                if all(f for f in target_files):
                    dest_dir = os.path.join(root, dir_name, "materials", "vgui")
                    os.makedirs(dest_dir, exist_ok=True)
                    
                    # 移动文件到目标目录
                    for filename in target_files:
                        src_path = os.path.join(path_b, filename)
                        if os.path.exists(src_path):
                            shutil.move(
                                src_path,
                                os.path.join(dest_dir, os.path.basename(filename))
                            )

    print("文件移动完成")

if __name__ == "__main__":
    process_files()
