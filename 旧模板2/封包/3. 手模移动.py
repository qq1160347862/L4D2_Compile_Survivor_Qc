# 用python写一个脚本，实现以下功能：
# 1. 定义一个变量model_name，初始赋值为"XXX"
# 2. 定义一个路径A，为当前路径的上一级路径下的"第一人称"文件夹
# 3. 定义一个路径B，为当前路径下的"{model_name}_8人包"文件夹
# 4. 进入路径A下的models/weapons/arms目录，遍历该目录下的文件名称，截取"v_arms_"之后，且第一个"."之前的字符
# 5. 进入路径B，遍历名称中带有"for"的文件夹，并截取"for"之后的字符
# 6. 步骤4中截取的字符表与步骤5中截取的字符表进行匹配，匹配规则如下：
#     - bill:Bill
#     - coach_new:Coach
#     - francis:Francis
#     - gambler:Nick
#     - louis:Louis
#     - mechanic:Ellis
#     - producer:Rochelle
#     - zoey:Zoey
# 7. 匹配成功后，将步骤4中对应的文件，复制到步骤5中匹配成功的那个文件夹下的models/weapons/arms目录下
#     如：步骤4中的文件v_arms_bill.mdl、v_arms_bill.vvd、v_arms_bill.dx90.vtx，
#     复制到步骤5中名称为"{model_name}forBill"的文件夹下的models/weapons/arms目录下
# 8. 全部操作完成后，控制台打印"手模文件复制完成"
import os
import shutil

# 定义模型名称变量
model_name = "XXX"

# 获取脚本所在目录路径
script_dir = os.path.dirname(os.path.abspath(__file__))

# 构建路径A（上级目录/第一人称）
path_A = os.path.abspath(os.path.join(script_dir, '..', '第一人称'))

# 构建路径B（当前目录/模型8人包）
path_B = os.path.join(script_dir, f"{model_name}_8人包")

# 处理源目录文件
arms_files = []
arms_dir = os.path.join(path_A, 'models', 'weapons', 'arms')

if os.path.exists(arms_dir):
    for filename in os.listdir(arms_dir):
        file_path = os.path.join(arms_dir, filename)
        if filename.startswith("v_arms_") and os.path.isfile(file_path):
            identifier = filename[7:].split('.', 1)[0]
            arms_files.append((identifier, file_path))

# 处理目标文件夹
target_folders = {}
if os.path.exists(path_B):
    for folder in os.listdir(path_B):
        folder_path = os.path.join(path_B, folder)
        if "for" in folder and os.path.isdir(folder_path):
            role_name = folder.split("for", 1)[-1]
            target_folders[role_name] = folder_path

# 角色映射规则
CHARACTER_MAP = {
    'bill': 'Bill',
    'coach_new': 'Coach',
    'francis': 'Francis',
    'gambler_new': 'Nick',
    'louis': 'Louis',
    'mechanic_new': 'Ellis',
    'producer_new': 'Rochelle',
    'zoey': 'Zoey'
}

# 执行文件复制
for identifier, src_path in arms_files:
    if identifier in CHARACTER_MAP:
        role = CHARACTER_MAP[identifier]
        if role in target_folders:
            dest_dir = os.path.join(target_folders[role], 
                                  'models', 
                                  'weapons', 
                                  'arms')
            os.makedirs(dest_dir, exist_ok=True)
            try:
                shutil.copy(src_path, dest_dir)
            except Exception as e:
                print(f"文件复制失败 {os.path.basename(src_path)}: {str(e)}")

print("手模文件复制完成")
