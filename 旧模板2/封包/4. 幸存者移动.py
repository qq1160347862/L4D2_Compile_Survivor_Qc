# 用python写一个脚本，实现以下功能：
# 1. 定义一个变量model_name，初始赋值为"XXX"
# 2. 定义一个路径A，为当前路径的上一级目录
# 3. 定义一个路径B，为当前路径下的"{model_name}_8人包"文件夹
# 4. 进入路径A下的models/survivors目录，遍历该目录下的文件名称，截取"survivor_"之后，且第一个"."之前的字符
# 5. 进入路径B，遍历名称中带有"for"的文件夹，并截取"for"之后的字符,其他不带"for"的文件夹则直接截取整个文件夹名称
# 6. 步骤4中截取的字符表与步骤5中截取的字符表进行匹配，匹配规则如下(注意不区分大小写)：
#     - namvet:Bill
#     - coach:Coach
#     - biker:Francis
#     - gambler:Nick
#     - manager:Louis
#     - mechanic:Ellis
#     - producer:Rochelle
#     - teenangst:Zoey
#     - teenangst_light:zoey_light
#     - biker_light:francis_light
# 7. 匹配成功后，将步骤4中对应的文件，复制到步骤5中匹配成功的那个文件夹下的models/survivors目录下
#     如：步骤4中的文件survivor_namvet.mdl、survivor_namvet.vvd、survivor_namvet.dx90.vtx，
#     复制到步骤5中名称为"{model_name}forBill"的文件夹下的models/survivors目录下
# 8. 全部操作完成后，控制台打印"幸存者文件复制完成"
import os
import shutil

# 1. 定义模型名称变量
model_name = "XXX"

# 2. 定义路径A（当前路径的上级目录）
path_A = os.path.abspath(os.path.join(os.getcwd(), '..'))

# 3. 定义路径B（当前路径下的模型包目录）
path_B = os.path.join(os.getcwd(), f"{model_name}_8人包")

# 4. 提取幸存者文件特征
survivors_dir = os.path.join(path_A, 'models', 'survivors')
survivor_files = {}

if os.path.isdir(survivors_dir):
    for filename in os.listdir(survivors_dir):
        if filename.startswith('survivor_'):
            # 提取特征标识
            key_part = filename.split('survivor_', 1)[1].split('.', 1)[0]
            survivor_files.setdefault(key_part, []).append(filename)
else:
    raise FileNotFoundError(f"目录不存在：{survivors_dir}")

# 5. 处理目标文件夹特征
folder_entries = []
if os.path.isdir(path_B):
    for folder in os.listdir(path_B):
        folder_path = os.path.join(path_B, folder)
        if os.path.isdir(folder_path):
            # 提取文件夹特征
            lower_folder = folder.lower()
            idx = lower_folder.find('for')
            folder_part = folder[idx+3:] if idx != -1 else folder
            folder_entries.append((folder, folder_part))
else:
    raise FileNotFoundError(f"目录不存在：{path_B}")

# 6. 定义角色映射规则
CHARACTER_MAPPING = {
    'namvet': 'Bill',
    'coach': 'Coach',
    'biker': 'Francis',
    'gambler': 'Nick',
    'manager': 'Louis',
    'mechanic': 'Ellis',
    'producer': 'Rochelle',
    'teenangst': 'Zoey',
    'teenangst_light': 'zoey_light',
    'biker_light': 'francis_light'
}

# 7. 执行文件复制操作
for survivor_key, files in survivor_files.items():
    if survivor_key in CHARACTER_MAPPING:
        target_name = CHARACTER_MAPPING[survivor_key]
        # 寻找匹配的文件夹
        for folder_name, folder_part in folder_entries:
            if folder_part.lower() == target_name.lower():
                dest_dir = os.path.join(path_B, folder_name, 'models', 'survivors')
                os.makedirs(dest_dir, exist_ok=True)
                for file in files:
                    src = os.path.join(survivors_dir, file)
                    dst = os.path.join(dest_dir, file)
                    shutil.copy2(src, dst)

# 8. 完成提示
print("幸存者文件复制完成")
