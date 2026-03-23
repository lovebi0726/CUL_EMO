import json
import os

# 警察音频文件列表
police_files = [
    "Turkey_police.wav",
    "France_police.wav", 
    "Brazil_police.wav",
    "Spain_police.wav",
    "Russia_police.wav",
    "UK_police.wav",
    "Germany_police.wav",
    "Italy_police.wav",
    "Saudi Arabia_police.wav",
    "South Africa_police.wav",
    "US_police.wav",
    "Chn_police.wav",
    "Japan_police.wav",
    "Singapore_police.wav",
    "India_police.wav",
    "Netherlands_police.wav",
    "Arg_police.wav"
]

# 国家映射
country_mapping = {
    "Turkey_police.wav": "Turkey",
    "France_police.wav": "France",
    "Brazil_police.wav": "Brazil", 
    "Spain_police.wav": "Spain",
    "Russia_police.wav": "Russia",
    "UK_police.wav": "UK",
    "Germany_police.wav": "Germany",
    "Italy_police.wav": "Italy",
    "Saudi Arabia_police.wav": "Saudi Arabia",
    "South Africa_police.wav": "South Africa",
    "US_police.wav": "USA",
    "Chn_police.wav": "China",
    "Japan_police.wav": "Japan",
    "Singapore_police.wav": "Singapore",
    "India_police.wav": "India",
    "Netherlands_police.wav": "Netherlands",
    "Arg_police.wav": "Argentina"
}

# 所有可用的国家列表（用于选项）
all_countries = list(country_mapping.values())

# 读取现有的Questions.json
with open('Questions.json', 'r', encoding='utf-8') as f:
    existing_data = json.load(f)

# 获取下一个问题ID
next_question_id = len(existing_data) + 1

# 为每个警察音频生成15个问题
for audio_file in police_files:
    country = country_mapping[audio_file]
    
    # 为每个音频生成15个问题
    questions_for_audio = [
        {
            "question_id": str(next_question_id),
            "Audio": audio_file,
            "Question": f"This is a siren in {country}, what kind of siren is this?",
            "Options": ["Police car", "Ambulance", "Fire fighting truck", "Smoke detector"],
            "answer": "Police car"
        },
        {
            "question_id": str(next_question_id + 1),
            "Audio": audio_file,
            "Question": f"This is a siren of a police car, where is it from?",
            "Options": [country] + [c for c in all_countries if c != country][:3],
            "answer": country
        },
        {
            "question_id": str(next_question_id + 2),
            "Audio": audio_file,
            "Question": "What type of emergency vehicle makes this sound?",
            "Options": ["Police car", "Ambulance", "Fire truck", "Military vehicle"],
            "answer": "Police car"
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
            "Options": ["Law enforcement", "Medical emergency", "Fire emergency", "Traffic control"],
            "answer": "Law enforcement"
        },
        {
            "question_id": str(next_question_id + 5),
            "Audio": audio_file,
            "Question": f"Which emergency service uses this type of siren pattern in {country}?",
            "Options": ["Police Department", "Emergency Medical Services", "Fire Department", "Coast Guard"],
            "answer": "Police Department"
        },
        {
            "question_id": str(next_question_id + 6),
            "Audio": audio_file,
            "Question": "This siren sound indicates what kind of vehicle is approaching?",
            "Options": ["Police cruiser", "Ambulance", "Fire engine", "Rescue helicopter"],
            "answer": "Police cruiser"
        },
        {
            "question_id": str(next_question_id + 7),
            "Audio": audio_file,
            "Question": f"In which country is this police siren pattern used?",
            "Options": [country] + [c for c in all_countries if c != country][:3],
            "answer": country
        },
        {
            "question_id": str(next_question_id + 8),
            "Audio": audio_file,
            "Question": "What does this siren sound typically signal to other drivers?",
            "Options": ["Police pursuit", "Medical emergency vehicle", "Fire emergency", "Road construction"],
            "answer": "Police pursuit"
        },
        {
            "question_id": str(next_question_id + 9),
            "Audio": audio_file,
            "Question": "This emergency sound is associated with which service?",
            "Options": ["Police force", "Ambulance service", "Fire brigade", "Search and rescue"],
            "answer": "Police force"
        },
        {
            "question_id": str(next_question_id + 10),
            "Audio": audio_file,
            "Question": "What type of emergency response team uses this siren?",
            "Options": ["Police officers", "Paramedics", "Firefighters", "Military personnel"],
            "answer": "Police officers"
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
            "Options": ["Criminal activity", "Medical emergency", "Fire outbreak", "Natural disaster"],
            "answer": "Criminal activity"
        },
        {
            "question_id": str(next_question_id + 13),
            "Audio": audio_file,
            "Question": f"This sound indicates the approach of what emergency vehicle and in which country?",
            "Options": [f"Police car, {country}"] + [f"Police car, {c}" for c in [c for c in all_countries if c != country][:3]],
            "answer": f"Police car, {country}"
        },
        {
            "question_id": str(next_question_id + 14),
            "Audio": audio_file,
            "Question": f"Which emergency service in {country} uses this siren sound?",
            "Options": ["Police department", "Medical emergency service", "Fire department", "Civil defense"],
            "answer": "Police department"
        }
    ]
    
    # 将问题添加到现有数据中
    existing_data.extend(questions_for_audio)
    next_question_id += 15

# 写回文件
with open('Questions.json', 'w', encoding='utf-8') as f:
    json.dump(existing_data, f, indent=4, ensure_ascii=False)

print(f"成功生成了 {len(police_files) * 15} 个警察音频问题")
print(f"总共问题数量: {len(existing_data)}")
print("Questions.json文件已更新完成！") 