import json
import os

# 音频文件及国家/地区映射
instrument_files = [
    ("笙_China.WAV", "China", "Sheng"),
    ("gusli_Russia.WAV", "Russia", "Gusli"),
    ("Balinese gamelan.wav", "Indonesia", "Gamelan"),
    ("古筝_China.wav", "China", "Guzheng"),
    ("琵琶_China.wav", "China", "Pipa"),
    ("nyckelharpa_Sweden.wav", "Sweden", "Nyckelharpa"),
    ("Tin whistle_Ireland.wav", "Ireland", "Tin whistle"),
    ("Irish bagpipes.wav", "Ireland", "Irish bagpipes"),
    ("Willow flute_Norway.wav", "Norway", "Willow flute"),
    ("古琴_China.wav", "China", "Guqin"),
    ("Scottish smallpipe.wav", "Scotland", "Scottish smallpipe"),
    ("Rubab_Afghanistan.wav", "Afghanistan", "Rubab"),
    ("Kanjira_India.wav", "India", "Kanjira"),
    ("萧_China.wav", "China", "Xiao"),
    ("timbrel_Italy.wav", "Italy", "Timbrel")
]

# 读取现有Question.json
with open('Question.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

next_id = len(data) + 1

for file, country, instrument in instrument_files:
    questions = [
        {
            "question_id": str(next_id),
            "Audio": file,
            "Question": f"This musical piece most likely originates from which country?",
            "Options": [country, "Japan", "India", "France"],
            "answer": country
        },
        {
            "question_id": str(next_id+1),
            "Audio": file,
            "Question": f"Which cultural region does this instrument belong to?",
            "Options": [country, "Middle East", "Africa", "Europe"],
            "answer": country
        },
        {
            "question_id": str(next_id+2),
            "Audio": file,
            "Question": f"What type of traditional instrument is heard in this recording?",
            "Options": [instrument, "Violin", "Piano", "Guitar"],
            "answer": instrument
        },
        {
            "question_id": str(next_id+3),
            "Audio": file,
            "Question": f"Which cultural tradition is most closely associated with this sound?",
            "Options": [country, "Western classical", "Jazz", "Rock"],
            "answer": country
        },
        {
            "question_id": str(next_id+4),
            "Audio": file,
            "Question": f"This type of music is most often performed during which cultural events?",
            "Options": [f"{country} traditional ceremonies", "Modern concerts", "Jazz festivals", "Rock concerts"],
            "answer": f"{country} traditional ceremonies"
        },
        {
            "question_id": str(next_id+5),
            "Audio": file,
            "Question": f"Which materials are traditionally used to make this instrument?",
            "Options": ["Wood and strings", "Metal and plastic", "Stone and bone", "Glass and crystal"],
            "answer": "Wood and strings"
        },
        {
            "question_id": str(next_id+6),
            "Audio": file,
            "Question": f"From an ethnomusicology perspective, this instrument is known for which characteristic?",
            "Options": ["Traditional craftsmanship", "Electronic amplification", "Digital synthesis", "Modern innovation"],
            "answer": "Traditional craftsmanship"
        },
        {
            "question_id": str(next_id+7),
            "Audio": file,
            "Question": f"What is the primary function of this music in {country} culture?",
            "Options": ["Cultural preservation", "Commercial entertainment", "Religious worship", "Political propaganda"],
            "answer": "Cultural preservation"
        },
        {
            "question_id": str(next_id+8),
            "Audio": file,
            "Question": f"Which historical period has influenced the development of this music style?",
            "Options": ["Ancient traditions", "Modern era", "Industrial revolution", "Digital age"],
            "answer": "Ancient traditions"
        },
        {
            "question_id": str(next_id+9),
            "Audio": file,
            "Question": f"This instrument represents which aspect of {country}'s musical heritage?",
            "Options": ["Traditional folk music", "Modern pop music", "Classical western music", "Electronic dance music"],
            "answer": "Traditional folk music"
        }
    ]
    data.extend(questions)
    next_id += 10

with open('Question.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"成功为{len(instrument_files)}个乐器音频生成问题并追加到Question.json！")
print(f"总共生成了{len(instrument_files) * 10}个新问题")


