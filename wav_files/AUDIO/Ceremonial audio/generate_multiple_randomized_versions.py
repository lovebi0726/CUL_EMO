import json
import random
import os

def randomize_options(data, seed=None):
    """
    随机化问题选项位置，并添加ABCD标签
    """
    if seed is not None:
        random.seed(seed)
    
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
    
    return data

def generate_randomized_versions(input_file, num_versions=5):
    """
    生成多个随机化版本，包含ABCD标签
    """
    # 读取原始JSON文件
    with open(input_file, 'r', encoding='utf-8') as f:
        original_data = json.load(f)
    
    # 生成多个随机化版本
    for i in range(num_versions):
        # 复制原始数据
        randomized_data = json.loads(json.dumps(original_data))
        
        # 使用不同的种子进行随机化
        seed = 42 + i * 100  # 不同的种子确保不同的随机化结果
        randomized_data = randomize_options(randomized_data, seed)
        
        # 生成输出文件名
        base_name = input_file.replace('.json', '')
        output_file = f"{base_name}_ABCD_randomized_v{i+1}.json"
        
        # 保存随机化后的文件
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(randomized_data, f, indent=2, ensure_ascii=False)
        
        print(f"版本 {i+1} 生成完成: {output_file}")
    
    print(f"\n总共生成了 {num_versions} 个带ABCD标签的随机化版本")

def verify_randomization(original_file, randomized_file):
    """
    验证随机化是否成功
    """
    with open(original_file, 'r', encoding='utf-8') as f:
        original_data = json.load(f)
    
    with open(randomized_file, 'r', encoding='utf-8') as f:
        randomized_data = json.load(f)
    
    print(f"\n验证随机化结果:")
    print(f"原文件: {original_file}")
    print(f"随机化文件: {randomized_file}")
    
    # 检查前几个问题的选项顺序
    for i in range(min(3, len(original_data))):
        print(f"\n问题 {i+1}:")
        print(f"  原选项: {original_data[i]['Options']}")
        print(f"  随机化后: {randomized_data[i]['Options']}")
        print(f"  原答案: {original_data[i]['answer']}")
        print(f"  新答案: {randomized_data[i]['answer']}")

if __name__ == "__main__":
    # 文件路径
    input_file = "Ceremonial audio_Questions.json"
    
    # 生成5个随机化版本
    generate_randomized_versions(input_file, 5)
    
    # 验证第一个随机化版本
    first_randomized = "Ceremonial audio_Questions_ABCD_randomized_v1.json"
    if os.path.exists(first_randomized):
        verify_randomization(input_file, first_randomized)
