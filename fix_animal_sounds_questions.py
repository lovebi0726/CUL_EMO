#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
修复动物声音问题中的具体国家名称
将具体的国家名称替换为更通用的文化区域或语言群体描述
"""

import json
import re

def create_cultural_mapping():
    """创建国家到文化区域的映射"""
    mapping = {
        # 北欧国家
        "Sweden": "Nordic",
        "Norway": "Nordic",
        "Denmark": "Nordic",
        "Finland": "Nordic",
        
        # 东亚国家
        "Japan": "East Asian",
        "China": "East Asian",
        "Korea": "East Asian",
        
        # 南亚国家
        "India": "South Asian",
        
        # 中东国家
        "Turkey": "Middle Eastern",
        "Arabic": "Middle Eastern",
        "Saudi Arabia": "Middle Eastern",
        
        # 南美国家
        "Brazil": "Latin American",
        "Argentina": "Latin American",
        
        # 欧洲国家
        "Germany": "Central European",
        "France": "Western European",
        "Italy": "Southern European",
        "Spain": "Southern European",
        "Portugal": "Southern European",
        "Netherlands": "Western European",
        "Belgium": "Western European",
        "Russia": "Eastern European",
        
        # 英语国家
        "USA": "English-speaking",
        "UK": "English-speaking",
        "English": "English-speaking",
        
        # 其他
        "Singapore": "Southeast Asian",
        "South Africa": "African"
    }
    return mapping

def fix_question_options(options, mapping):
    """修复问题选项中的国家名称"""
    fixed_options = []
    for option in options:
        if option in mapping:
            fixed_options.append(mapping[option])
        else:
            fixed_options.append(option)
    return fixed_options

def fix_answer(answer, mapping):
    """修复答案中的国家名称"""
    if answer in mapping:
        return mapping[answer]
    return answer

def fix_questions_file(input_file, output_file):
    """修复整个问题文件"""
    # 读取原始文件
    with open(input_file, 'r', encoding='utf-8') as f:
        questions = json.load(f)
    
    # 创建文化映射
    cultural_mapping = create_cultural_mapping()
    
    # 修复每个问题
    for question in questions:
        # 修复选项
        if "Options" in question:
            question["Options"] = fix_question_options(question["Options"], cultural_mapping)
        
        # 修复答案
        if "answer" in question:
            question["answer"] = fix_answer(question["answer"], cultural_mapping)
    
    # 保存修复后的文件
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)
    
    print(f"已修复 {len(questions)} 个问题")
    print(f"修复后的文件已保存到: {output_file}")

def main():
    input_file = "wav_files/Animal sounds in different languages/Animal sounds_question.json"
    output_file = "wav_files/Animal sounds in different languages/Animal sounds_question_fixed.json"
    
    try:
        fix_questions_file(input_file, output_file)
        print("问题修复完成！")
        
        # 显示一些修复示例
        print("\n修复示例:")
        cultural_mapping = create_cultural_mapping()
        for country, region in list(cultural_mapping.items())[:10]:
            print(f"  {country} -> {region}")
            
    except Exception as e:
        print(f"修复过程中出现错误: {e}")

if __name__ == "__main__":
    main()
