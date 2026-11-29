# 1. 定义一个模型的名称变量model_name, 初始赋值为xxx
# 2. 定义一个幸存者名称列表survivor_names, 包含八个幸存者的名称, 赋值为:[Bill, Francis, Louis, Zoey, Coach, Ellis, Nick, Rochelle]
# 3. 在指定目录下生成一个文件夹, 文件夹名称为model_name + "_8人包"
# 4. 进入该目录，遍历survivor_names列表，为每个幸存者创建一个子文件夹，名称为model_name + "for" + survivor_names[i]
# 5. 除了第4步生成的文件夹，额外创建三个文件夹，分别为francis_light、zoey_light和bill_deathpose
# 6. 在第4步生成的各个文件夹中，分别都创建一个名为addoninfo的txt文件，文件内容如下：
#     "AddonInfo"
#     {
#         addonSteamAppID          550
#         addontitle               "{model_name} Replace for {survivor_names[i]}"
#         addonversion	          1.0.0

# 	    addonauthor              "糯米饭团"
#         addonauthorSteamID       "yulily"
 
#         addonDescription        "该模组由作者糯米饭团制作，禁止二次倒卖等行为"

#         addonContent_Survivor 1 "{survivor_names[i]}"
#     }
# 7. 在额外创建的三个文件夹中，同样创建一个名为addoninfo的txt文件，文件内容如下：
#     "AddonInfo"
#     {
#         addonSteamAppID          550
#         addontitle               "{model_name} Replace for francis_light" (或zoey_light, 或bill_deathpose)
#         addonversion	          1.0.0

# 	    addonauthor              "糯米饭团"
#         addonauthorSteamID       "yulily"
 
#         addonDescription        "该模组由作者糯米饭团制作，禁止二次倒卖等行为"

#         addonContent_Survivor 0 "Francis" (或"Zoey", 或"Bill")
#     }
# 8. 在第4步生成的各个文件夹中，分别都创建一个名为materials的文件夹，并在materials文件夹中创建一个vgui的子文件夹
# 9. 给第4步和第5步生成的所有文件夹中都创建一个名为models的文件夹
# 10. 用户指定一个格式为jpg的图片路径，将该图片分别复制到第4步和第5步生成的所有文件夹中，命名为addonimage.jpg，如果用户没有提供该路劲，则不操作
# 11. 控制台输出“八人包目录信息生成完毕！”
import os
import shutil

# 1. 定义模型名称
model_name = "XXX"

# 2. 定义幸存者列表
survivor_names = ["Bill", "Francis", "Louis", "Zoey", "Coach", "Ellis", "Nick", "Rochelle"]

# 3. 创建主目录
base_dir = os.getcwd()  # 使用当前工作目录，可以修改为其他路径
# base_dir = "C:\\Users\\yulily\\Desktop\\委托\\贝丝蒂 - 波子汽水\\workplace\\封包"  # 使用当前工作目录，可以修改为其他路径
main_folder = os.path.join(base_dir, f"{model_name}_8人包")
os.makedirs(main_folder, exist_ok=True)

# 4. 创建幸存者专用目录
survivor_folders = []
for name in survivor_names:
    folder_path = os.path.join(main_folder, f"{model_name}for{name}")
    os.makedirs(folder_path, exist_ok=True)
    survivor_folders.append(folder_path)

# 5. 创建额外目录
extra_folders = []
for extra in ["francis_light", "zoey_light", "bill_deathpose"]:
    folder_path = os.path.join(main_folder, extra)
    os.makedirs(folder_path, exist_ok=True)
    extra_folders.append(folder_path)

# 6. 生成幸存者目录的addoninfo文件
survivor_template = '''"AddonInfo"
{{
    addonSteamAppID          550
    addontitle               "{title}"
    addonversion             1.0.0

    addonauthor              "糯米饭团"
    addonauthorSteamID       "yulily"
 
    addonDescription        "该模组由作者糯米饭团制作，禁止二次倒卖等行为"

    addonContent_Survivor 1 "{survivor}"
}}'''

for folder, name in zip(survivor_folders, survivor_names):
    content = survivor_template.format(
        title=f"{model_name} Replace for {name}",
        survivor=name
    )
    with open(os.path.join(folder, "addoninfo.txt"), "w", encoding="utf-8") as f:
        f.write(content)

# 7. 生成额外目录的addoninfo文件
extra_template = '''"AddonInfo"
{{
    addonSteamAppID          550
    addontitle               "{title}"
    addonversion             1.0.0

    addonauthor              "糯米饭团"
    addonauthorSteamID       "yulily"
 
    addonDescription        "该模组由作者糯米饭团制作，禁止二次倒卖等行为"

    addonContent_Survivor 0 "{survivor}"
}}'''

extra_mapping = {
    "francis_light": "Francis",
    "zoey_light": "Zoey",
    "bill_deathpose": "Bill"
}

for folder in extra_folders:
    folder_name = os.path.basename(folder)
    survivor = extra_mapping[folder_name]
    content = extra_template.format(
        title=f"{model_name} Replace for {folder_name}",
        survivor=survivor
    )
    with open(os.path.join(folder, "addoninfo.txt"), "w", encoding="utf-8") as f:
        f.write(content)

# 8. 创建materials/vgui目录
for folder in survivor_folders:
    vgui_path = os.path.join(folder, "materials", "vgui")
    os.makedirs(vgui_path, exist_ok=True)

# 9. 创建models目录
all_folders = survivor_folders + extra_folders
for folder in all_folders:
    models_path = os.path.join(folder, "models")
    os.makedirs(models_path, exist_ok=True)

# 10. 处理图片复制
image_path = input("请输入图片路径（jpg格式，留空跳过）: ").strip()
if image_path:
    if os.path.isfile(image_path) and image_path.lower().endswith(".jpg"):
        for folder in all_folders:
            try:
                shutil.copy(image_path, os.path.join(folder, "addonimage.jpg"))
            except Exception as e:
                print(f"复制图片到{folder}失败: {str(e)}")
    else:
        print("无效的图片路径或非jpg格式")

# 11. 完成提示
print("八人包目录信息生成完毕！")
