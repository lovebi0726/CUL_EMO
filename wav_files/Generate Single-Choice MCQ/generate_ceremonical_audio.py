#!/usr/bin/env python3
"""
Script to generate questions for all ceremonial audio files
"""

import json
import os
import random
from pathlib import Path

def generate_ceremonial_audio_questions():
    """Generate questions for all ceremonial audio files"""
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Define all ceremonial audio files with their categories
    ceremonial_files = [
        # National anthems
        {"file": "natinal anthem_German.wav", "country": "Germany", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_China.wav", "country": "China", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_France.wav", "country": "France", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_UK.wav", "country": "UK", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_USA.wav", "country": "USA", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_Russia.wav", "country": "Russia", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_Japan.wav", "country": "Japan", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_Korea.wav", "country": "Korea", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_India.wav", "country": "India", "category": "anthem", "type": "national_anthem"},
        {"file": "natinal anthem_Norway.WAV", "country": "Norway", "category": "anthem", "type": "national_anthem"},
        {"file": "national anthem_Denmark.WAV", "country": "Denmark", "category": "anthem", "type": "national_anthem"},
        {"file": "nationa anthem_Finland.WAV", "country": "Finland", "category": "anthem", "type": "national_anthem"},
        
        # Military parades
        {"file": "military parade_China.WAV", "country": "China", "category": "parade", "type": "military_parade"},
        {"file": "military parade_USA.WAV", "country": "USA", "category": "parade", "type": "military_parade"},
        {"file": "military parade_Russia.WAV", "country": "Russia", "category": "parade", "type": "military_parade"},
        {"file": "military parade_France.WAV", "country": "France", "category": "parade", "type": "military_parade"},
        {"file": "military parade_Japan.WAV", "country": "Japan", "category": "parade", "type": "military_parade"},
        {"file": "military parade_Korea.WAV", "country": "Korea", "category": "parade", "type": "military_parade"},
        {"file": "military parade_India.WAV", "country": "India", "category": "parade", "type": "military_parade"}
    ]
    
    # Map countries to regions for region-based questions
    region_map = {
        # East Asia
        "China": "East Asian",
        "Japan": "East Asian",
        "Korea": "East Asian",
        "Taiwan": "East Asian",
        "Vietnam": "East Asian",
        # Europe
        "Germany": "European",
        "France": "European",
        "UK": "European",
        "Russia": "European",
        "Norway": "European",
        "Denmark": "European",
        "Finland": "European",
        "Italy": "European",
        "Spain": "European",
        "Netherlands": "European",
        "Sweden": "European",
        # Americas
        "USA": "American",
        "United States": "American",
        "Canada": "American",
        # South Asia
        "India": "South Asian",
        "Pakistan": "South Asian",
        "Bangladesh": "South Asian",
    }

    def get_region(country: str) -> str:
        return region_map.get(country, "Global")

    # Map countries to cultural traditions
    cultural_tradition_map = {
        "China": "Chinese",
        "Japan": "Japanese",
        "Korea": "Korean",
        "Germany": "German",
        "France": "French",
        "UK": "British",
        "USA": "American",
        "Russia": "Russian",
        "India": "Indian",
        "Norway": "Norwegian",
        "Denmark": "Danish",
        "Finland": "Finnish",
    }

    def get_cultural_tradition(country: str) -> str:
        return cultural_tradition_map.get(country, "Global")

    # Map countries to official events
    official_events_map = {
        "China": "National Day parade",
        "Japan": "Emperor's Birthday",
        "Korea": "Independence Day",
        "Germany": "Flag-raising ceremony",
        "France": "Bastille Day celebration",
        "UK": "Royal ceremonies",
        "USA": "Independence Day",
        "Russia": "Victory Day parade",
        "India": "Republic Day parade",
        "Norway": "Constitution Day",
        "Denmark": "Queen's Birthday",
        "Finland": "Independence Day",
    }

    def get_official_event(country: str) -> str:
        return official_events_map.get(country, "National celebration")

    def label_options(options):
        labels = ["A", "B", "C", "D"]
        return [f"{label}. {opt}" for label, opt in zip(labels, options)]

    # Pools for distractors
    countries_pool = sorted({item["country"] for item in ceremonial_files} | {
        "China", "Japan", "Korea", "Germany", "France", "UK", "USA", "Russia", "India",
        "Norway", "Denmark", "Finland", "Italy", "Spain", "Netherlands", "Sweden",
        "Canada", "Australia", "Brazil", "Mexico", "Turkey", "Iran", "Egypt"
    })
    regions_pool = [
        "European", "East Asian", "American", "South Asian", "Middle Eastern",
        "Southeast Asian", "African", "Oceania", "Latin American"
    ]
    cultural_traditions_pool = [
        "Chinese", "Japanese", "Korean", "German", "French", "British", "American",
        "Russian", "Indian", "Norwegian", "Danish", "Finnish", "Italian", "Spanish",
        "Dutch", "Swedish", "Canadian", "Australian", "Brazilian", "Mexican"
    ]
    events_pool = [
        "National Day parade", "Independence Day", "Flag-raising ceremony",
        "Bastille Day celebration", "Royal ceremonies", "Victory Day parade",
        "Republic Day parade", "Constitution Day", "Emperor's Birthday",
        "Queen's Birthday", "Presidential inauguration", "Military parade"
    ]

    def finalize_options(raw_options, correct_answer, answer_type):
        # Deduplicate while preserving order
        unique = []
        for opt in raw_options:
            if opt not in unique:
                unique.append(opt)
        # Ensure correct answer present
        if correct_answer not in unique:
            unique.append(correct_answer)

        # Choose backfill pool based on answer type
        if answer_type == "Region":
            pool = regions_pool
        elif answer_type == "CulturalTradition":
            pool = cultural_traditions_pool
        elif answer_type == "OfficialEvent":
            pool = events_pool
        elif answer_type == "REGION":
            pool = regions_pool
        else:
            pool = countries_pool

        # For CulturalTradition questions, replace template distractors with random ones
        if answer_type == "CulturalTradition":
            # Keep only the correct answer and replace other options with random distractors
            filtered_options = [opt for opt in unique if opt == correct_answer]
            # Add random distractors from the pool
            available_distractors = [opt for opt in cultural_traditions_pool if opt != correct_answer]
            random.shuffle(available_distractors)
            for distractor in available_distractors:
                if len(filtered_options) < 4:
                    filtered_options.append(distractor)
                else:
                    break
            unique = filtered_options

        # Remove any duplicates that might still exist
        seen = set()
        final_unique = []
        for opt in unique:
            if opt not in seen:
                final_unique.append(opt)
                seen.add(opt)
        unique = final_unique

        # Region-specific constraint: avoid having both "Asian" and "East Asian"
        if answer_type in ["Region", "REGION"] and "Asian" in unique and "East Asian" in unique:
            # Prefer keeping the correct answer variant
            if correct_answer == "Asian":
                # Remove East Asian
                unique = [x for x in unique if x != "East Asian"]
            else:
                # Default case: keep East Asian, remove Asian
                unique = [x for x in unique if x != "Asian"]

        # Region-specific constraint: avoid having both "American" and "Latin American"
        if answer_type in ["Region", "REGION"] and "American" in unique and "Latin American" in unique:
            if correct_answer == "American":
                unique = [x for x in unique if x != "Latin American"]
            else:
                # Default: keep more specific "Latin American"
                unique = [x for x in unique if x != "American"]

        # Trim or backfill to exactly 4 unique options, keeping the correct answer
        if len(unique) > 4:
            if correct_answer in unique[:4]:
                unique = unique[:4]
            else:
                # Keep first 3 unique distractors, then the correct
                unique = [x for x in unique if x != correct_answer]
                unique = unique[:3] + [correct_answer]
        elif len(unique) < 4:
            for cand in pool:
                if cand != correct_answer and cand not in unique:
                    # Additional check for region constraints when backfilling
                    if answer_type in ["Region", "REGION"]:
                        # Avoid adding conflicting region terms
                        if cand == "Asian" and "East Asian" in unique:
                            continue
                        if cand == "East Asian" and "Asian" in unique:
                            continue
                        if cand == "American" and "Latin American" in unique:
                            continue
                        if cand == "Latin American" and "American" in unique:
                            continue
                    unique.append(cand)
                if len(unique) == 4:
                    break
        
        # Final check to ensure no duplicates and exactly 4 options
        final_options = []
        seen_final = set()
        for opt in unique:
            if opt not in seen_final:
                final_options.append(opt)
                seen_final.add(opt)
            if len(final_options) == 4:
                break
        
        # If we still don't have 4 options, add more from pool
        while len(final_options) < 4:
            for cand in pool:
                if cand != correct_answer and cand not in final_options:
                    # Additional check for region constraints when backfilling
                    if answer_type in ["Region", "REGION"]:
                        # Avoid adding conflicting region terms
                        if cand == "Asian" and "East Asian" in final_options:
                            continue
                        if cand == "East Asian" and "Asian" in final_options:
                            continue
                        if cand == "American" and "Latin American" in final_options:
                            continue
                        if cand == "Latin American" and "American" in final_options:
                            continue
                    final_options.append(cand)
                    break
            if len(final_options) == 4:
                break
        
        return final_options

    # Three different templates for each anthem question type
    #判断文化传统？（我觉得没必要）
    # anthem_first_question_templates = [
        # {
        #     "question": "What national identity does the anthem in this audio reflect?",
        #     "options": ["Latin", "CulturalTradition", "Nordic", "Slavic"],
        #     "answer": "CulturalTradition"
        # },
        # {
        #     "question": "What cultural tradition does the anthem in this audio represent?",
        #     "options": ["Celtic", "CulturalTradition", "Gallic", "Mediterranean"],
        #     "answer": "CulturalTradition"
        # },
        # {
        #     "question": "What national character does this audio express?",
        #     "options": ["Caribbean", "CulturalTradition", "Mexican", "Canadian"],
        #     "answer": "CulturalTradition"
        # }
    #     {
    #         "question": "The national anthem in this audio belongs to which country?",
    #         "options": ["Latin", "CulturalTradition", "Nordic", "Slavic"],
    #         "answer": "CulturalTradition"
    #     },
    # ]
    #判断场合
    anthem_second_question_templates = [
        {
            "question": "Which event will the music in this audio be featured in COUNTRY?",
            "options": ["New Year's Day Party", "Christmas", "Birthday party", "OfficialEvent"],
            "answer": "OfficialEvent"
        },
        {
            "question": "At which event would this audio most likely be performed?",
            "options": ["Family gathering", "Business meeting", "OfficialEvent", "School assembly"],
            "answer": "OfficialEvent"
        }
        # {
        #     "question": "During which patriotic event would this audio be performed?",
        #     "options": ["Halloween party", "Valentine's Day", "Thanksgiving dinner", "OfficialEvent"],
        #     "answer": "OfficialEvent"
        # }
    ]

    #判断国家？
    anthem_third_question_templates = [
        # {
        #     "question": "From a cultural standpoint, this audio's melody best represents which country?",
        #     "options": ["France", "Netherlands", "Sweden", "COUNTRY"],
        #     "answer": "COUNTRY"
        # },
        # {
        #     "question": "This audio best represents the cultural identity of which nation?",
        #     "options": ["Japan", "Korea", "COUNTRY", "Taiwan"],
        #     "answer": "COUNTRY"
        # },
        # {
        #     "question": "This audio best represents the cultural heritage of which nation?",
        #     "options": ["Canada", "COUNTRY", "New Zealand", "Australia"],
        #     "answer": "COUNTRY"
        # },
        {
            "question": "The national anthem in this audio belongs to which country?",
            "options": ["Canada", "COUNTRY", "New Zealand", "Australia"],
            "answer": "COUNTRY"
        }
    ]

    # Three different templates for each parade question type
    parade_first_question_templates = [
        {
            "question": "Which country's military tradition does this audio usually associate with?",
            "options": ["France", "Germany", "REGION", "Italy"],
            "answer": "REGION"
        },
        {
            "question": "What military heritage does this audio represent?",
            "options": ["European", "Asian", "REGION", "American"],
            "answer": "REGION"
        },
        {
            "question": "Which nation's military culture does this audio reflect?",
            "options": ["Russia", "UK", "REGION", "Spain"],
            "answer": "REGION"
        }
    ]

    parade_second_question_templates = [
        {
            "question": "During which event would this audio typically occur in COUNTRY?",
            "options": ["Wedding celebration", "OfficialEvent", "Spring Festival", "Graduation ceremony"],
            "answer": "OfficialEvent"
        },
        {
            "question": "At which activity would this audio be played?",
            "options": ["Birthday celebration", "Graduation party", "Wedding ceremony", "OfficialEvent"],
            "answer": "OfficialEvent"
        },
        {
            "question": "On which occasion would this audio typically be heard?",
            "options": ["Sports event", "Birthday party", "Wedding ceremony", "OfficialEvent"],
            "answer": "OfficialEvent"
        }
    ]
    
    # Generate questions
    questions = []
    question_id = 1
    letters = ["A", "B", "C", "D"]
    answer_letter_counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    
    for ceremonial_file in ceremonial_files:
        file_path = ceremonial_file["file"]
        country = ceremonial_file["country"]
        category = ceremonial_file["category"]
        audio_type = ceremonial_file["type"]
        region = get_region(country)
        cultural_tradition = get_cultural_tradition(country)
        official_event = get_official_event(country)
        
        # Choose appropriate question templates based on audio type
        if audio_type == "national_anthem":
            # Randomly select one of the three first question templates
            # first_question_template = random.choice(anthem_first_question_templates)
            second_question_template = random.choice(anthem_second_question_templates)
            third_question_template = random.choice(anthem_third_question_templates)
            question_templates = [second_question_template, third_question_template]
        else:  # military_parade
            first_question_template = random.choice(parade_first_question_templates)
            second_question_template = random.choice(parade_second_question_templates)
            question_templates = [first_question_template, second_question_template]
        
        # Generate questions for each audio file
        for i, template in enumerate(question_templates):
            # Create options, avoiding similar category countries in the same question
            options = template["options"].copy()
            
            # Replace COUNTRY placeholder
            if "COUNTRY" in options:
                options[options.index("COUNTRY")] = country
            
            # Replace REGION placeholder
            if "REGION" in options:
                options = [region if opt == "REGION" else opt for opt in options]
            
            # Replace CulturalTradition placeholder
            if "CulturalTradition" in options:
                options = [cultural_tradition if opt == "CulturalTradition" else opt for opt in options]

            # Replace OfficialEvent placeholder
            if "OfficialEvent" in options:
                options = [official_event if opt == "OfficialEvent" else opt for opt in options]
            
            # Create the question
            # Determine correct answer value based on template definition
            if template["answer"] == "COUNTRY":
                correct_answer = country
            elif template["answer"] == "REGION":
                correct_answer = region
            elif template["answer"] == "CulturalTradition":
                correct_answer = cultural_tradition
            elif template["answer"] == "OfficialEvent":
                correct_answer = official_event
            else:
                correct_answer = template["answer"]

            # Ensure options are unique, exactly 4, and include the correct answer
            answer_type = template["answer"]
            options = finalize_options(options, correct_answer, answer_type)

            # Compute balanced answer letter by moving correct answer to least-used slot
            answer_index = options.index(correct_answer)
            # Pick target letter with minimal count
            min_count = min(answer_letter_counts.values())
            target_letter = next(l for l in letters if answer_letter_counts[l] == min_count)
            target_index = letters.index(target_letter)
            if answer_index != target_index:
                # Move correct answer to target index, preserve order of others
                new_options = options[:] 
                correct_val = new_options.pop(answer_index)
                new_options.insert(target_index, correct_val)
                options = new_options
                answer_index = target_index
            answer_letter = letters[answer_index]
            answer_letter_counts[answer_letter] += 1

            labeled_opts = label_options(options)

            question = {
                "question_id": str(question_id),
                "Audio": file_path,
                "Question": template["question"].replace("COUNTRY", country),
                "Options": labeled_opts,
                "answer": answer_letter,
                "audio_type": "CeremonialAudio",
                "question_type": "MCQ"
            }
            
            questions.append(question)
            question_id += 1
    
    # Save to JSON file
    output_file = "wav_files/Ceremonial audio/Ceremonial audio_Questions.json"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully generated {len(questions)} questions for {len(ceremonial_files)} ceremonial audio files.")
    print(f"Questions saved to: {output_file}")
    
    # Print summary
    print(f"\nQuestions generated by audio type:")
    type_counts = {}
    for q in questions:
        audio_file = q["Audio"].lower()
        if "anthem" in audio_file:
            audio_type = "national_anthem"
        elif "parade" in audio_file:
            audio_type = "military_parade"
        else:
            audio_type = "other"
        type_counts[audio_type] = type_counts.get(audio_type, 0) + 1
    
    for audio_type, count in sorted(type_counts.items()):
        print(f"  {audio_type}: {count} questions")

if __name__ == "__main__":
    generate_ceremonial_audio_questions()
