#!/usr/bin/env python3
"""
Regenerate the military parade section inside the combined JSON file
`Ceremonial audio_Questions_ABCD_randomized.json` with:
- Two questions per audio
- Options prefixed with A./B./C./D.
- Answer as the letter ("A"-"D")
"""

import json
from pathlib import Path

def generate_military_parade_questions():
    """Regenerate the military parade section inside the combined JSON file."""

    # Canonical questions per country, matching the combined JSON
    per_country = {
        "China": [
            {
                "question": "During which ceremony would this audio typically occur in China?",
                "options": [
                    "A. National Day celebration",
                    "B. School graduation",
                    "C. Spring Festival",
                    "D. Wedding ceremony",
                ],
                "answer": "A",
            },
            {
                "question": "This military ceremony audio best represents the cultural identity of which country?",
                "options": ["A. Korea", "B. Japan", "C. Vietnam", "D. China"],
                "answer": "D",
            },
        ],
        "France": [
            {
                "question": "At which ceremonial event would this audio be heard in France?",
                "options": [
                    "A. School graduation",
                    "B. Christmas celebration",
                    "C. Bastille Day parade",
                    "D. Wedding ceremony",
                ],
                "answer": "C",
            },
            {
                "question": "This audio displayed best embodies the cultural spirit of which nation?",
                "options": ["A. France", "B. Switzerland", "C. Belgium", "D. Luxembourg"],
                "answer": "A",
            },
        ],
        "India": [
            {
                "question": "During which event would this audio be played in India?",
                "options": [
                    "A. Birthday party",
                    "B. Republic Day parade",
                    "C. Wedding ceremony",
                    "D. Diwali celebration",
                ],
                "answer": "B",
            },
            {
                "question": "This military ceremony best represents the cultural heritage of which nation?",
                "options": ["A. Bangladesh", "B. Pakistan", "C. Sri Lanka", "D. India"],
                "answer": "D",
            },
        ],
        "Japan": [
            {
                "question": "On which occasion would this audio typically be heard in Japan?",
                "options": [
                    "A. New Year celebration",
                    "B. Cherry blossom festival",
                    "C. Summer festival",
                    "D. Emperor's birthday parade",
                ],
                "answer": "D",
            },
            {
                "question": "This military display best symbolizes the cultural essence of which nation?",
                "options": ["A. China", "B. Japan", "C. Korea", "D. Taiwan"],
                "answer": "B",
            },
        ],
        "Korea": [
            {
                "question": "During which event would this audio most likely be heard in Korea?",
                "options": [
                    "A. Family gathering",
                    "B. School ceremony",
                    "C. Wedding celebration",
                    "D. National Liberation Day parade",
                ],
                "answer": "D",
            },
            {
                "question": "This military ceremony best represents the cultural identity of which country?",
                "options": ["A. Vietnam", "B. China", "C. Korea", "D. Japan"],
                "answer": "C",
            },
        ],
        "Russia": [
            {
                "question": "At which ceremonial event would this military parade be held?",
                "options": [
                    "A. Victory Day parade",
                    "B. Graduation party",
                    "C. Wedding ceremony",
                    "D. Birthday celebration",
                ],
                "answer": "A",
            },
            {
                "question": "This military display best embodies the cultural spirit of which nation?",
                "options": ["A. Ukraine", "B. Russia", "C. Poland", "D. Belarus"],
                "answer": "B",
            },
        ],
        "USA": [
            {
                "question": "During which patriotic event would this military parade be held?",
                "options": [
                    "A. Independence Day parade",
                    "B. Valentine's Day",
                    "C. Thanksgiving celebration",
                    "D. Halloween party",
                ],
                "answer": "A",
            },
            {
                "question": "This military ceremony best represents the cultural heritage of which nation?",
                "options": ["A. Canada", "B. United States", "C. Australia", "D. New Zealand"],
                "answer": "B",
            },
        ],
    }

    file_by_country = {
        "Korea": "military parade_Korea.WAV",
        "Japan": "military parade_Japan.WAV",
        "China": "military parade_China.WAV",
        "Russia": "military parade_Russia.WAV",
        "France": "military parade_France.WAV",
        "India": "military parade_India.WAV",
        "USA": "military parade_USA.WAV",
    }

    # Load existing combined JSON
    output_file = Path("/Users/jennylee/Desktop/Cul_sound/wav_files/Ceremonial audio/Ceremonial audio_Questions_ABCD_randomized.json")
    data = json.loads(output_file.read_text(encoding="utf-8"))

    # Remove existing military parade entries
    def is_military(obj):
        return obj.get("Audio", "").startswith("military parade_")

    data = [obj for obj in data if not is_military(obj)]

    # Append regenerated questions in the same order as the combined JSON shows
    new_items = []
    for country in ["China", "France", "India", "Japan", "Korea", "Russia", "USA"]:
        audio = file_by_country[country]
        for q in per_country[country]:
            new_items.append({
                "question_id": "",  # will be renumbered below
                "Audio": audio,
                "Question": q["question"],
                "Options": q["options"],
                "answer": q["answer"],
            })

    data.extend(new_items)

    # Renumber question_id sequentially
    for idx, obj in enumerate(data, start=1):
        obj["question_id"] = str(idx)

    # Write back
    output_file.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(f"Regenerated {len(new_items)} military parade questions and updated {output_file}")

if __name__ == "__main__":
    generate_military_parade_questions()
