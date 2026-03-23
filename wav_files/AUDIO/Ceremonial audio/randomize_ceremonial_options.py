import json
import random

def randomize_options(file_path):
    """
    随机化JSON文件中所有问题的选项位置，并添加ABCD标签
    """
    # 读取JSON文件
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # 为每个问题随机化选项
    for question in data:
        if 'Options' in question and 'answer' in question:
            # 保存正确答案
            correct_answer = question['answer']
            
            # 获取所有选项
            options = question['Options'].copy()
            
            # 随机打乱选项顺序
            random.shuffle(options)
            
            # 添加ABCD标签到选项前面
            labeled_options = []
            correct_letter = None
            
            for i, option in enumerate(options):
                letter = chr(65 + i)  # A, B, C, D
                labeled_option = f"{letter}. {option}"
                labeled_options.append(labeled_option)
                
                # 如果这个选项是正确答案，记录对应的字母
                if option == correct_answer:
                    correct_letter = letter
            
            # 更新选项
            question['Options'] = labeled_options
            
            # 更新答案为对应的ABCD选项
            if correct_letter:
                question['answer'] = correct_letter
            else:
                print(f"警告: 问题 {question['question_id']} 的答案不在选项中")
    
    # 保存随机化后的文件
    output_path = file_path.replace('.json', '_ABCD_randomized.json')
    with open(output_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"选项随机化并添加ABCD标签完成！")
    print(f"原文件: {file_path}")
    print(f"新文件: {output_path}")
    print(f"总共处理了 {len(data)} 个问题")

if __name__ == "__main__":
    # 设置随机种子以确保可重复性（可选）
    random.seed(42)
    
    # 文件路径
    file_path = "Ceremonial audio_Questions.json"
    
    # 执行随机化
    randomize_options(file_path)
