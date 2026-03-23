import json
import random

# -------------------- 自定义音频类型映射 --------------------
CATEGORY_AUDIO_TYPE_MAPPING = {
    "Specific instruments": "an instrument",
    "Greetings": "greetings",
    "Animal sounds in different languages": "onomatopoeias of an animal",
    "Regional alarms": "the siren",
    "Everyday signals": "an everyday signal",
    "Ceremonial audio": "ceremonial music"
}

# -------------------- 精细化场景映射 --------------------
scene_mapping = {
    "ambulance": [
        "This audio represents an emergency vehicle siren.",
        "This audio represents a public safety alarm.",
        "This audio represents a warning signal.",
        "This audio represents an emergency notification.",
        "This audio represents a safety alert system.",
        "This audio represents a public announcement system."
    ],
    "police": [
        "This audio represents a police siren.",
        "This audio represents a law enforcement alert.",
        "This audio represents a public safety signal."
    ],
    "firefighting": [
        "This audio represents a fire truck siren.",
        "This audio represents a fire emergency alert.",
        "This audio represents a fire rescue signal."
    ],
    "national anthem": [
        "This audio is used during flag-raising.",
        "This audio is used during national ceremonies."
    ],
    "military parade": [
        "This audio is used in military parades or ceremonial marches.",
        "This audio accompanies ceremonial marches.",
        "This audio is played during national military celebrations."
    ],
    "Specific instruments": [
        "This audio is used for traditional music performance.",
        "This audio represents a cultural musical instrument."
    ],
    "Everyday signals": [
        "This audio is used for everyday public signals.",
        "This audio represents routine announcements."
    ],
    "Animal sounds": [
        "This audio represents animal communication sounds.",
        "This audio is used for livestock or wildlife signaling."
    ],
    "Greetings": [
        "This audio is used for greetings or farewells.",
        "This audio represents social welcome or goodbye sounds."
    ],
    "Regional alarms": [
        "This audio is used for regional public alerts.",
        "This audio represents local emergency alarm signals."
    ]
}

general_scenes = [
    "This audio is commonly heard in public spaces.",
    "This audio is typically used for alerts or notifications.",
    "This audio is associated with daily routines or announcements.",
    "This audio is often played to get people's attention.",
    "This audio serves as a signaling sound in public areas."
]

wrong_scenes = [
    "This audio is used for festival celebrations.",
    "This audio is used for farm animal herding.",
    "This audio is used for meditation sessions.",
    "This audio is used as school bell sound.",
    "This audio is used as lullabies for children.",
    "This audio is used for commercial advertising.",
    "This audio is used for street market calls.",
    "This audio is used for sports commentary background."
]

question_pool = [
    "This is a multiple-correct (select all that apply) question: choose the options that fit this audio clip of {audio_type}",
    "Identify the country and usage of this audio of {audio_type}, please select all the answers that match the description of the question.",
    "Try to select all the options that fit the correct country and scene for this sound of {audio_type}"
]

# -------------------- 特殊类别精细化场景 --------------------
specific_everyday_scenes = {
    "trafficlight": [
        "This audio represents a traffic light sound used in road signals.",
        "This audio represents a public street traffic alert."
    ],
    "subway": [
        "This audio represents a subway/train station announcement.",
        "This audio is used for public transport information signals."
    ],
    "bigcamera": [
        "This audio represents the sound of a camera shutter in a store.",
        "This audio is used as background sound in commercial spaces."
    ],
    "mahjong": [
        "This audio represents the sound of Mahjong tiles being played.",
        "This audio is commonly heard in Chinese cultural games."
    ],
    "clock": [
        "This audio represents a clock tower chime.",
        "This audio is used as public time signaling."
    ],
    "smoke detector": [
        "This audio represents a smoke detector alarm.",
        "This audio is used for safety alerts in buildings."
    ],
    "station": [
        "This audio represents station announcements at train or metro stations.",
        "This audio is used for guiding passengers in stations."
    ]
}

specific_greetings_scenes = {
    "hello": [
        "This audio represents a greeting in daily conversation.",
        "This audio is used to say hello or farewell in social contexts."
    ],
    "goodbye": [
        "This audio represents a farewell expression.",
        "This audio is used when saying goodbye in social interactions."
    ]
}

specific_regional_alarms_scenes = {
    "alarm": [
        "This audio represents a regional public safety alarm.",
        "This audio is used for emergency alert notifications in the region."
    ],
    "sirens": [
        "This audio represents local warning sirens.",
        "This audio is used to alert citizens of emergencies."
    ]
}

specific_animal_scenes = {
    "cow": [
        "This audio represents cow mooing sounds used in farms.",
        "This audio is used to communicate with livestock."
    ],
    "dog": [
        "This audio represents dog barking or howling sounds.",
        "This audio is used to alert or signal humans or other animals."
    ],
    "cat": [
        "This audio represents cat meowing or purring sounds.",
        "This audio is used for feline communication."
    ],
    "bird": [
        "This audio represents bird chirping or singing.",
        "This audio is used for avian communication."
    ],
    "mouse": [
        "This audio represents mouse squeaks or communication sounds.",
        "This audio is used for rodent signaling."
    ],
    "frog": [
        "This audio represents frog croaking sounds.",
        "This audio is used in amphibian communication."
    ],
    "pig": [
        "This audio represents pig grunting sounds.",
        "This audio is used for livestock signaling."
    ],
    "goat": [
        "This audio represents goat bleating sounds.",
        "This audio is used for animal communication on farms."
    ],
    "bee": [
        "This audio represents bee buzzing sounds.",
        "This audio is used for insect signaling."
    ]
}

# -------------------- 获取音频类型函数 --------------------
def get_audio_type(file_info):
    """根据文件信息获取音频类型"""
    category = file_info.get("category", "")
    
    # 处理问候语子类别的情况
    if category in ["Hello_different language", "Goodbye in different language"]:
        return CATEGORY_AUDIO_TYPE_MAPPING["Greetings"]
    
    # 处理动物声音子类别的情况
    if category.startswith("Animals sound_") or category.startswith("Animal sounds_"):
        return CATEGORY_AUDIO_TYPE_MAPPING["Animal sounds in different languages"]
    
    # 处理区域警报子类别的情况
    if category in ["ambulance", "police", "firefighting"]:
        return CATEGORY_AUDIO_TYPE_MAPPING["Regional alarms"]
    
    # 处理阅兵音乐的情况（应该归类为 ceremonial audio）
    if category == "Military parade":
        return CATEGORY_AUDIO_TYPE_MAPPING["Ceremonial audio"]
    
    # 首先检查是否有自定义映射
    if category in CATEGORY_AUDIO_TYPE_MAPPING:
        return CATEGORY_AUDIO_TYPE_MAPPING[category]
    
    # 如果没有自定义映射，返回默认值
    return "audio"

# -------------------- 生成选项函数 --------------------
def generate_options(file_info, all_files):
    country = file_info.get("country", "Unknown country")
    description = file_info.get("description", "").lower()
    filename = file_info.get("file", "").lower()
    category = file_info.get("category", "").lower()

    # -------- 国家选项 --------
    other_countries = [f["country"] for f in all_files if f["country"] != country]
    distractor_country = random.choice(other_countries) if other_countries else "Other country"
    country_options = [country, distractor_country]
    random.shuffle(country_options)
    correct_country_index = country_options.index(country)

    # -------- 场景选项 --------
    scene_options = []

    if category == "national anthem" or "national anthem" in filename:
        correct_scene = random.choice(scene_mapping["national anthem"])
        wrong_scene = random.choice([s for s in wrong_scenes if s != correct_scene])
        scene_options = [correct_scene, wrong_scene]

    elif category == "military parade" or "military parade" in filename:
        correct_scene = random.choice(scene_mapping["military parade"])
        remaining_scenes = [s for s in scene_mapping["military parade"] if s != correct_scene]
        wrong_scene = random.choice([s for s in wrong_scenes if s != correct_scene])
        scene_options = [correct_scene, wrong_scene]

    elif category == "Specific instruments" or "specific instruments" in filename:
        correct_scene = random.choice(scene_mapping["Specific instruments"])
        cultural_scene = f"This audio is associated with {country} traditional music."
        scene_options = [correct_scene, cultural_scene]

    elif category == "everyday signals" or "everyday signals" in filename:
        matched_scene = None
        for key, scene_list in specific_everyday_scenes.items():
            if key in description or key in filename:
                matched_scene = random.choice(scene_list)
                break
        correct_scene = matched_scene if matched_scene else random.choice(scene_mapping.get("Everyday signals", general_scenes))
        wrong_scene = random.choice([s for s in wrong_scenes if s != correct_scene])
        scene_options = [correct_scene, wrong_scene]

    elif category == "greetings" or "greetings" in filename:
        matched_scene = None
        for key, scene_list in specific_greetings_scenes.items():
            if key in description or key in filename:
                matched_scene = random.choice(scene_list)
                break
        correct_scene = matched_scene if matched_scene else random.choice(scene_mapping.get("Greetings", general_scenes))
        wrong_scene = random.choice([s for s in wrong_scenes if s != correct_scene])
        scene_options = [correct_scene, wrong_scene]

    elif category == "regional alarms" or "regional alarms" in filename:
        matched_scene = None
        for key, scene_list in specific_regional_alarms_scenes.items():
            if key in description or key in filename:
                matched_scene = random.choice(scene_list)
                break
        correct_scene = matched_scene if matched_scene else random.choice(scene_mapping.get("Regional alarms", general_scenes))
        wrong_scene = random.choice([s for s in wrong_scenes if s != correct_scene])
        scene_options = [correct_scene, wrong_scene]

    elif category == "animal sounds" or "animal sounds" in filename:
        matched_scene = None
        for key, scene_list in specific_animal_scenes.items():
            if key in description or key in filename:
                matched_scene = random.choice(scene_list)
                break
        correct_scene = matched_scene if matched_scene else random.choice(scene_mapping.get("Animal sounds", general_scenes))
        wrong_scene = random.choice([s for s in wrong_scenes if s != correct_scene])
        scene_options = [correct_scene, wrong_scene]

    else:
        correct_scene = random.choice(scene_mapping.get(category, general_scenes))
        wrong_scene = random.choice([s for s in wrong_scenes if s != correct_scene])
        scene_options = [correct_scene, wrong_scene]

    random.shuffle(scene_options)
    correct_scene_index = scene_options.index(correct_scene)

    # -------- 构建选项 --------
    options = [
        f"A. {country_options[0]}",
        f"B. {country_options[1]}",
        f"C. {scene_options[0]}",
        f"D. {scene_options[1]}"
    ]

    # -------- 构建答案 --------
    answer = ""
    answer += "A" if correct_country_index == 0 else "B"
    answer += "C" if correct_scene_index == 0 else "D"

    return options, answer

# -------------------- 生成题目 --------------------
import os

# 确保在正确的目录中运行
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

with open("../cultural_sound_database.json", "r", encoding="utf-8") as f:
    sound_db = json.load(f)

questions = []
question_id = 1

for category, content in sound_db["categories"].items():
    print(f"Processing category: {category}")
    
    # Handle direct audio files in the category
    if "audio_files" in content:
        files = list(content["audio_files"].values())
        print(f"  Found {len(files)} direct audio files")
        for file_info in files:
            file_info["category"] = category  # 确保类别信息存在
            options, answer = generate_options(file_info, files)
            audio_type = get_audio_type(file_info)
            question_template = random.choice(question_pool).format(audio_type=audio_type)
            q = {
                "question_id": str(question_id),
                "Audio": file_info["file"],
                "Question": question_template,
                "Options": options,
                "answer": answer,
                "question_type": "MCQ"
            }
            questions.append(q)
            question_id += 1
    
    # Handle subcategories in the category
    if "subcategories" in content:
        print(f"  Found subcategories: {list(content['subcategories'].keys())}")
        for subcat, subcontent in content["subcategories"].items():
            if "audio_files" in subcontent:
                files = list(subcontent["audio_files"].values())
                print(f"    Subcategory '{subcat}' has {len(files)} audio files")
                for file_info in files:
                    file_info["category"] = subcat
                    options, answer = generate_options(file_info, files)
                    audio_type = get_audio_type(file_info)
                    question_template = random.choice(question_pool).format(audio_type=audio_type)
                    q = {
                        "question_id": str(question_id),
                        "Audio": file_info["file"],
                        "Question": question_template,
                        "Options": options,
                        "answer": answer,
                        "question_type": "MCQ"
                    }
                    questions.append(q)
                    question_id += 1
            else:
                print(f"    Subcategory '{subcat}' has no audio_files!")
    
    # Check if category has neither
    if "audio_files" not in content and "subcategories" not in content:
        print(f"  Category '{category}' has neither audio_files nor subcategories!")

print(f"\nTotal questions generated: {len(questions)}")
print(f"Expected: {sound_db['metadata']['total_audio_files']}")
print(f"Difference: {sound_db['metadata']['total_audio_files'] - len(questions)}")

# -------------------- 保存 JSON --------------------
with open("Muti-Choice MCQ.json", "w", encoding="utf-8") as f:
    json.dump(questions, f, ensure_ascii=False, indent=2)

print("✅ MCQs generated and saved to Muti-Choice MCQ.json")
