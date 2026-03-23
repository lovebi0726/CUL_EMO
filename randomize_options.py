import json
import random

# 读取Questions.json文件
with open('Questions.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 统计修改的问题数量
modified_count = 0

# 遍历所有问题，随机化选项顺序
for question in data:
    if 'Options' in question and 'answer' in question:
        options = question['Options']
        correct_answer = question['answer']
        
        # 确保正确答案在选项中
        if correct_answer in options:
            # 随机化选项顺序
            random.shuffle(options)
            
            # 更新问题中的选项
            question['Options'] = options
            modified_count += 1

# 写回文件
with open('Questions.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=4, ensure_ascii=False)

print(f"成功随机化了 {modified_count} 个问题的选项顺序")
print("所有选项顺序已更新，正确答案不再总是第一个！")
print("Questions.json文件已更新完成！") 