import json
import os

# 读取现有的JSON文件
with open('wav_files/cultural_sound_database.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 移除旧的 "Hello different language" 分类
if "Hello different language" in data["categories"]:
    del data["categories"]["Hello different language"]
    print("已移除重复的 'Hello different language' 分类")

# 确保 Greetings 分类存在且正确
if "Greetings" not in data["categories"]:
    print("错误：Greetings 分类不存在")
    exit(1)

# 重新计算总音频文件数量
total_files = 0
for category_name, category_data in data["categories"].items():
    if "audio_files" in category_data:
        total_files += len(category_data["audio_files"])
    elif "subcategories" in category_data:
        for subcategory_name, subcategory_data in category_data["subcategories"].items():
            if "audio_files" in subcategory_data:
                total_files += len(subcategory_data["audio_files"])

data["metadata"]["total_audio_files"] = total_files
data["metadata"]["total_categories"] = len(data["categories"])

# 写入更新后的JSON文件
with open('wav_files/cultural_sound_database.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"成功修复文化音频数据库！")
print(f"总共包含 {total_files} 个音频文件")
print(f"总共包含 {data['metadata']['total_categories']} 个分类")
print("cultural_sound_database.json 文件已修复完成！")

# 验证Greetings分类
greetings_count = 0
if "Greetings" in data["categories"]:
    for subcategory_name, subcategory_data in data["categories"]["Greetings"]["subcategories"].items():
        if "audio_files" in subcategory_data:
            count = len(subcategory_data["audio_files"])
            greetings_count += count
            print(f"  - {subcategory_name}: {count} 个音频文件")
    print(f"Greetings 分类总共包含 {greetings_count} 个音频文件")

