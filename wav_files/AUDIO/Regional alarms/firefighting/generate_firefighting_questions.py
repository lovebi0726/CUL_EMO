import json
import os

# 消防车音频文件列表
firefighting_files = [
    "USA_firefighting.wav",
    "Japan_firefighting.wav",
    "Eng_firefighting.wav",
    "Norway_firefighting.wav",
    "Germany_firefighting.wav",
    "Italy_firefighting.wav"
]

# 国家映射
country_mapping = {
    "USA_firefighting.wav": "USA",
    "Japan_firefighting.wav": "Japan",
    "Eng_firefighting.wav": "UK",
    "Norway_firefighting.wav": "Norway",
    "Germany_firefighting.wav": "Germany",
    "Italy_firefighting.wav": "Italy"
}

# 所有可用的国家列表（用于选项）
all_countries = list(country_mapping.values())

# 读取现有的Questions.json
with open('Questions.json', 'r', encoding='utf-8') as f:
    existing_data = json.load(f)

# 获取下一个问题ID
next_question_id = len(existing_data) + 1

# 为每个消防车音频生成15个问题
for audio_file in firefighting_files:
    country = country_mapping[audio_file]
    
    # 为每个音频生成15个问题
    questions_for_audio = [
        {
            "question_id": str(next_question_id),
            "Audio": audio_file,
            "Question": f"This is a siren in {country}, what kind of siren is this?",
            "Options": ["Fire fighting truck", "Ambulance", "Police car", "Smoke detector"],
            "answer": "Fire fighting truck"
        },
        {
            "question_id": str(next_question_id + 1),
            "Audio": audio_file,
            "Question": f"This is a siren of a fire truck, where is it from?",
            "Options": [country] + [c for c in all_countries if c != country][:3],
            "answer": country
        },
        {
            "question_id": str(next_question_id + 2),
            "Audio": audio_file,
            "Question": "What type of emergency vehicle makes this sound?",
            "Options": ["Fire truck", "Ambulance", "Police car", "Military vehicle"],
            "answer": "Fire truck"
        },
        {
            "question_id": str(next_question_id + 3),
            "Audio": audio_file,
            "Question": f"This emergency siren is commonly used in which country?",
            "Options": [country] + [c for c in all_countries if c != country][:3],
            "answer": country
        },
        {
            "question_id": str(next_question_id + 4),
            "Audio": audio_file,
            "Question": "What is the primary purpose of this siren sound?",
            "Options": ["Fire emergency", "Medical emergency", "Law enforcement", "Traffic control"],
            "answer": "Fire emergency"
        },
        {
            "question_id": str(next_question_id + 5),
            "Audio": audio_file,
            "Question": f"Which emergency service uses this type of siren pattern in {country}?",
            "Options": ["Fire Department", "Emergency Medical Services", "Police Department", "Coast Guard"],
            "answer": "Fire Department"
        },
        {
            "question_id": str(next_question_id + 6),
            "Audio": audio_file,
            "Question": "This siren sound indicates what kind of vehicle is approaching?",
            "Options": ["Fire engine", "Ambulance", "Police cruiser", "Rescue helicopter"],
            "answer": "Fire engine"
        },
        {
            "question_id": str(next_question_id + 7),
            "Audio": audio_file,
            "Question": f"In which country is this fire truck siren pattern used?",
            "Options": [country] + [c for c in all_countries if c != country][:3],
            "answer": country
        },
        {
            "question_id": str(next_question_id + 8),
            "Audio": audio_file,
            "Question": "What does this siren sound typically signal to other drivers?",
            "Options": ["Fire emergency", "Medical emergency vehicle", "Police pursuit", "Road construction"],
            "answer": "Fire emergency"
        },
        {
            "question_id": str(next_question_id + 9),
            "Audio": audio_file,
            "Question": "This emergency sound is associated with which service?",
            "Options": ["Fire brigade", "Ambulance service", "Police force", "Search and rescue"],
            "answer": "Fire brigade"
        },
        {
            "question_id": str(next_question_id + 10),
            "Audio": audio_file,
            "Question": "What type of emergency response team uses this siren?",
            "Options": ["Firefighters", "Paramedics", "Police officers", "Military personnel"],
            "answer": "Firefighters"
        },
        {
            "question_id": str(next_question_id + 11),
            "Audio": audio_file,
            "Question": f"This siren pattern is characteristic of emergency vehicles in which country?",
            "Options": [country] + [c for c in all_countries if c != country][:3],
            "answer": country
        },
        {
            "question_id": str(next_question_id + 12),
            "Audio": audio_file,
            "Question": "What emergency situation would require this type of siren?",
            "Options": ["Fire outbreak", "Medical emergency", "Criminal activity", "Natural disaster"],
            "answer": "Fire outbreak"
        },
        {
            "question_id": str(next_question_id + 13),
            "Audio": audio_file,
            "Question": f"This sound indicates the approach of what emergency vehicle and in which country?",
            "Options": [f"Fire truck, {country}"] + [f"Fire truck, {c}" for c in [c for c in all_countries if c != country][:3]],
            "answer": f"Fire truck, {country}"
        },
        {
            "question_id": str(next_question_id + 14),
            "Audio": audio_file,
            "Question": f"Which emergency service in {country} uses this siren sound?",
            "Options": ["Fire department", "Medical emergency service", "Police department", "Civil defense"],
            "answer": "Fire department"
        }
    ]
    
    # 将问题添加到现有数据中
    existing_data.extend(questions_for_audio)
    next_question_id += 15

# 写回文件
with open('Questions.json', 'w', encoding='utf-8') as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)

print(f"成功生成了 {len(firefighting_files) * 15} 个消防车音频问题")
print(f"总共问题数量: {len(existing_data)}")
print("Questions.json文件已更新完成！") 