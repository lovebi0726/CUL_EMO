import json
from pathlib import Path

"""
根据 `Ceremonial audio_Questions_ABCD_randomized.json` 的当前结构，
重新生成国歌（anthem）相关问题：
- 每个国歌音频保留 3 个问题；
- 选项使用 "A./B./C./D." 前缀；
- 答案为字母（"A"-"D"）；
- 仅替换合并 JSON 中属于 anthem 的条目（包含 'anthem' 关键词，考虑拼写变体）。
"""


def regenerate_anthem_questions():
    combined_path = Path(
        "/Users/jennylee/Desktop/Cul_sound/wav_files/Ceremonial audio/Ceremonial audio_Questions_ABCD_randomized.json"
    )
    data = json.loads(combined_path.read_text(encoding="utf-8"))

    def is_anthem(obj: dict) -> bool:
        audio = obj.get("Audio", "").lower()
        return "anthem" in audio

    # 移除现有的 anthem 条目
    data = [obj for obj in data if not is_anthem(obj)]

    # 使用文件中的命名（包含大小写与拼写）和固定顺序
    per_file = {
        # Germany
        "natinal anthem_German.wav": [
            {
                "q": "What national identity does this anthem reflect?",
                "opts": ["A. Latin", "B. German", "C. Nordic", "D. Slavic"],
                "ans": "B",
            },
            {
                "q": "When will this audio be featured in any event in Germany?",
                "opts": [
                    "A. New Year's Day Party",
                    "B. Christmas",
                    "C. Birthday party",
                    "D. Flag-raising ceremony",
                ],
                "ans": "D",
            },
            {
                "q": "From a cultural standpoint, this melody best represents which country?",
                "opts": ["A. Netherlands", "B. Germany", "C. Sweden", "D. France"],
                "ans": "B",
            },
        ],
        # China
        "national anthem_China.wav": [
            {
                "q": "During which official ceremony would this anthem typically be played?",
                "opts": [
                    "A. National Day parade",
                    "B. Spring Festival",
                    "C. Graduation ceremony",
                    "D. Wedding celebration",
                ],
                "ans": "A",
            },
            {
                "q": "This musical composition best represents the cultural identity of which nation?",
                "opts": ["A. Korea", "B. Taiwan", "C. China", "D. Japan"],
                "ans": "C",
            },
        ],
        # France
        "national anthem_France.wav": [
            {
                "q": "What cultural tradition does this audio represent?",
                "opts": ["A. Celtic", "B. French", "C. Gallic", "D. Mediterranean"],
                "ans": "B",
            },
            {
                "q": "At which formal event would this anthem most likely be performed?",
                "opts": [
                    "A. Family gathering",
                    "B. Business meeting",
                    "C. Bastille Day celebration",
                    "D. School assembly",
                ],
                "ans": "C",
            },
            {
                "q": "From a historical perspective, this melody symbolizes which country's spirit?",
                "opts": ["A. Belgium", "B. France", "C. Switzerland", "D. Luxembourg"],
                "ans": "B",
            },
        ],
        # UK
        "national anthem_UK.wav": [
            {
                "q": "Which cultural legacy does this anthem preserve?",
                "opts": ["A. Celtic", "B. Norman", "C. Anglo-Saxon", "D. British"],
                "ans": "D",
            },
            {
                "q": "On which ceremonial occasion would this anthem typically be heard?",
                "opts": [
                    "A. Sports event",
                    "B. Birthday party",
                    "C. Wedding ceremony",
                    "D. Royal coronation",
                ],
                "ans": "D",
            },
            {
                "q": "This musical piece best embodies the cultural essence of which kingdom?",
                "opts": ["A. Sweden", "B. United Kingdom", "C. Denmark", "D. Netherlands"],
                "ans": "B",
            },
        ],
        # USA
        "national anthem_USA.wav": [
            {
                "q": "What national character does this anthem express?",
                "opts": ["A. Caribbean", "B. Canadian", "C. American", "D. Mexican"],
                "ans": "C",
            },
            {
                "q": "During which patriotic event would this anthem be performed?",
                "opts": [
                    "A. Halloween party",
                    "B. Valentine's Day",
                    "C. Thanksgiving dinner",
                    "D. Independence Day celebration",
                ],
                "ans": "D",
            },
            {
                "q": "This composition best represents the cultural heritage of which nation?",
                "opts": ["A. Canada", "B. United States", "C. New Zealand", "D. Australia"],
                "ans": "B",
            },
        ],
        # Russia (注意大小写为 .wav)
        "national anthem_Russia.wav": [
            {
                "q": "Which cultural identity does this anthem reflect?",
                "opts": ["A. Caucasian", "B. Slavic", "C. Baltic", "D. Russian"],
                "ans": "D",
            },
            {
                "q": "At which official ceremony would this anthem be played?",
                "opts": [
                    "A. Birthday celebration",
                    "B. Graduation party",
                    "C. Wedding ceremony",
                    "D. Victory Day parade",
                ],
                "ans": "D",
            },
            {
                "q": "This melody best symbolizes the cultural spirit of which country?",
                "opts": ["A. Belarus", "B. Poland", "C. Ukraine", "D. Russia"],
                "ans": "D",
            },
        ],
        # Japan
        "national anthem_Japan.wav": [
            {
                "q": "What cultural tradition does this anthem embody?",
                "opts": ["A. Zen", "B. Buddhist", "C. Japanese", "D. Shinto"],
                "ans": "C",
            },
            {
                "q": "During which formal event would this anthem most likely be performed?",
                "opts": [
                    "A. Emperor's birthday ceremony",
                    "B. Cherry blossom festival",
                    "C. Summer festival",
                    "D. New Year celebration",
                ],
                "ans": "A",
            },
            {
                "q": "This musical piece best represents the cultural essence of which nation?",
                "opts": ["A. Korea", "B. Japan", "C. Taiwan", "D. China"],
                "ans": "B",
            },
        ],
        # Korea
        "national anthem_Korea.wav": [
            {
                "q": "Which cultural heritage does this anthem preserve?",
                "opts": ["A. Confucian", "B. Shamanic", "C. Buddhist", "D. Korean"],
                "ans": "D",
            },
            {
                "q": "On which ceremonial occasion would this anthem typically be heard?",
                "opts": [
                    "A. Family gathering",
                    "B. Wedding celebration",
                    "C. School ceremony",
                    "D. National Liberation Day",
                ],
                "ans": "D",
            },
            {
                "q": "This composition best embodies the cultural identity of which country?",
                "opts": ["A. Korea", "B. Vietnam", "C. Japan", "D. China"],
                "ans": "A",
            },
        ],
        # India
        "national anthem_India.wav": [
            {
                "q": "What cultural tradition does this anthem represent?",
                "opts": ["A. Buddhist", "B. Hindu", "C. Indian", "D. Sikh"],
                "ans": "C",
            },
            {
                "q": "During which official event would this anthem be performed?",
                "opts": [
                    "A. Diwali celebration",
                    "B. Birthday party",
                    "C. Republic Day parade",
                    "D. Wedding ceremony",
                ],
                "ans": "C",
            },
            {
                "q": "This melody best represents the cultural heritage of which nation?",
                "opts": ["A. Sri Lanka", "B. India", "C. Bangladesh", "D. Pakistan"],
                "ans": "B",
            },
        ],
        # Norway (拼写 natinal)
        "natinal anthem_Norway.WAV": [
            {
                "q": "Which cultural identity does this anthem reflect?",
                "opts": ["A. Norwegian", "B. Viking", "C. Nordic", "D. Scandinavian"],
                "ans": "A",
            },
            {
                "q": "At which ceremonial event would this anthem be played?",
                "opts": [
                    "A. Graduation celebration",
                    "B. Christmas party",
                    "C. Constitution Day celebration",
                    "D. Wedding ceremony",
                ],
                "ans": "C",
            },
            {
                "q": "This musical piece best symbolizes the cultural spirit of which country?",
                "opts": ["A. Sweden", "B. Denmark", "C. Norway", "D. Finland"],
                "ans": "C",
            },
        ],
        # Denmark
        "national anthem_Denmark.WAV": [
            {
                "q": "What cultural legacy does this anthem preserve?",
                "opts": ["A. Nordic", "B. Viking", "C. Baltic", "D. Danish"],
                "ans": "D",
            },
            {
                "q": "During which formal ceremony would this anthem most likely be performed?",
                "opts": [
                    "A. Queen's birthday celebration",
                    "B. School assembly",
                    "C. Wedding ceremony",
                    "D. Summer festival",
                ],
                "ans": "A",
            },
            {
                "q": "This composition best represents the cultural essence of which kingdom?",
                "opts": ["A. Sweden", "B. Norway", "C. Denmark", "D. Finland"],
                "ans": "C",
            },
        ],
        # Finland (拼写 nationa)
        "nationa anthem_Finland.WAV": [
            {
                "q": "Which cultural tradition does this anthem embody?",
                "opts": ["A. Baltic", "B. Sami", "C. Finnish", "D. Nordic"],
                "ans": "C",
            },
            {
                "q": "On which official occasion would this anthem typically be heard?",
                "opts": [
                    "A. Midsummer festival",
                    "B. Wedding ceremony",
                    "C. Independence Day celebration",
                    "D. Birthday party",
                ],
                "ans": "C",
            },
            {
                "q": "This melody best represents the cultural heritage of which nation?",
                "opts": ["A. Norway", "B. Finland", "C. Estonia", "D. Sweden"],
                "ans": "B",
            },
        ],
    }

    insertion_order = [
        "natinal anthem_German.wav",
        "national anthem_China.wav",
        "national anthem_France.wav",
        "national anthem_UK.wav",
        "national anthem_USA.wav",
        "national anthem_Russia.wav",
        "national anthem_Japan.wav",
        "national anthem_Korea.wav",
        "national anthem_India.wav",
        "natinal anthem_Norway.WAV",
        "national anthem_Denmark.WAV",
        "nationa anthem_Finland.WAV",
    ]

    new_items = []
    for audio_name in insertion_order:
        for q in per_file[audio_name]:
            new_items.append({
                "question_id": "",  # 稍后统一编号
                "Audio": audio_name,
                "Question": q["q"],
                "Options": q["opts"],
                "answer": q["ans"],
            })

    data.extend(new_items)

    # 统一重新编号
    for i, obj in enumerate(data, start=1):
        obj["question_id"] = str(i)

    combined_path.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"Regenerated {len(new_items)} anthem questions and updated {combined_path}")


if __name__ == "__main__":
    regenerate_anthem_questions()
