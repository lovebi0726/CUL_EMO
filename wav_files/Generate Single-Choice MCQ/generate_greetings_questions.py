#!/usr/bin/env python3
"""
Script to generate questions for all greetings audio files
"""

import json
import os
import random
from pathlib import Path

def generate_greetings_questions():
    """Generate questions for all greetings audio files"""
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Define all greetings audio files with their categories
    greetings_files = [
        # Hello greetings
        {"file": "Hello_different language/Hello_Arabic.wav", "country": "Arabic", "category": "hello", "type": "hello", "language_group": "Semitic"},
        {"file": "Hello_different language/Hello_CHN.wav", "country": "China", "category": "hello", "type": "hello", "language_group": "Sino-Tibetan"},
        {"file": "Hello_different language/Hello_Denmark.wav", "country": "Denmark", "category": "hello", "type": "hello", "language_group": "Germanic"},
        {"file": "Hello_different language/Hello_France.wav", "country": "France", "category": "hello", "type": "hello", "language_group": "Romance"},
        {"file": "Hello_different language/Hello_Germany.wav", "country": "Germany", "category": "hello", "type": "hello", "language_group": "Germanic"},
        {"file": "Hello_different language/Hello_India.wav", "country": "India", "category": "hello", "type": "hello", "language_group": "Indo-Aryan"},
        {"file": "Hello_different language/Hello_Italy.wav", "country": "Italy", "category": "hello", "type": "hello", "language_group": "Romance"},
        {"file": "Hello_different language/Hello_Japan.wav", "country": "Japan", "category": "hello", "type": "hello", "language_group": "Japonic"},
        {"file": "Hello_different language/Hello_Korea.wav", "country": "Korea", "category": "hello", "type": "hello", "language_group": "Koreanic"},
        {"file": "Hello_different language/Hello_Norway.wav", "country": "Norway", "category": "hello", "type": "hello", "language_group": "Germanic"},
        {"file": "Hello_different language/Hello_Potugal.wav", "country": "Portugal", "category": "hello", "type": "hello", "language_group": "Romance"},
        {"file": "Hello_different language/Hello_Russia.wav", "country": "Russia", "category": "hello", "type": "hello", "language_group": "Slavic"},
        {"file": "Hello_different language/Hello_Spn.wav", "country": "Spain", "category": "hello", "type": "hello", "language_group": "Romance"},
        {"file": "Hello_different language/Hello_Thailand.wav", "country": "Thailand", "category": "hello", "type": "hello", "language_group": "Tai-Kadai"},
        
        # Goodbye greetings
        {"file": "Goodbye in different language/Goodbye_France.WAV", "country": "France", "category": "goodbye", "type": "goodbye", "language_group": "Romance"},
        {"file": "Goodbye in different language/Goodbye_Germany.WAV", "country": "Germany", "category": "goodbye", "type": "goodbye", "language_group": "Germanic"},
        {"file": "Goodbye in different language/Goodbye_Japan.WAV", "country": "Japan", "category": "goodbye", "type": "goodbye", "language_group": "Japonic"},
        {"file": "Goodbye in different language/Goodbye_Korea.WAV", "country": "Korea", "category": "goodbye", "type": "goodbye", "language_group": "Koreanic"},
        {"file": "Goodbye in different language/Goodbye_Russia.WAV", "country": "Russia", "category": "goodbye", "type": "goodbye", "language_group": "Slavic"},
        {"file": "Goodbye in different language/Goodbye _Spain.WAV", "country": "Spain", "category": "goodbye", "type": "goodbye", "language_group": "Romance"},
        {"file": "Goodbye in different language/Goobye_Italy.WAV", "country": "Italy", "category": "goodbye", "type": "goodbye", "language_group": "Romance"},
    ]
    
    # Map countries to regions for region-based questions
    region_map = {
        # East Asia
        "China": "East Asian",
        "Japan": "East Asian",
        "Korea": "East Asian",
        "Thailand": "Southeast Asian",
        # Europe
        "Germany": "European",
        "France": "European",
        "Spain": "European",
        "Italy": "European",
        "Portugal": "European",
        "Russia": "European",
        "Norway": "European",
        "Denmark": "European",
        # Middle East
        "Arabic": "Middle Eastern",
        # South Asia
        "India": "South Asian",
    }

    def get_region(country: str) -> str:
        return region_map.get(country, "Global")

    # Map countries to language families
    language_family_map = {
        "China": "Sino-Tibetan",
        "Japan": "Japonic",
        "Korea": "Koreanic",
        "Thailand": "Tai-Kadai",
        "Germany": "Germanic",
        "France": "Romance",
        "Spain": "Romance",
        "Italy": "Romance",
        "Portugal": "Romance",
        "Russia": "Slavic",
        "Norway": "Germanic",
        "Denmark": "Germanic",
        "Arabic": "Semitic",
        "India": "Indo-Aryan",
    }

    def get_language_family(country: str) -> str:
        return language_family_map.get(country, "Global")

    def label_options(options):
        labels = ["A", "B", "C", "D"]
        return [f"{label}. {opt}" for label, opt in zip(labels, options)]

    # Pools for distractors
    countries_pool = sorted({item["country"] for item in greetings_files} | {
        "China", "Japan", "Korea", "Germany", "France", "UK", "USA", "Russia", "India",
        "Norway", "Denmark", "Finland", "Italy", "Spain", "Netherlands", "Sweden",
        "Canada", "Australia", "Brazil", "Mexico", "Turkey", "Iran", "Egypt", "Thailand",
        "Portugal", "Arabic", "Poland", "Czech Republic", "Hungary", "Romania", "Bulgaria"
    })
    regions_pool = [
        "European", "East Asian", "Southeast Asian", "South Asian", "Middle Eastern",
        "American", "African", "Oceania", "Latin American"
    ]
    language_groups_pool = [
        "Sino-Tibetan", "Japonic", "Koreanic", "Tai-Kadai", "Germanic", "Romance", 
        "Slavic", "Semitic", "Indo-Aryan", "Celtic", "Uralic", "Dravidian",
        "Austronesian", "Niger-Congo", "Afro-Asiatic"
    ]
    greeting_types_pool = [
        "Hello", "Goodbye", "Thank you", "Sorry", "Please", "Excuse me", "Welcome"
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
        elif answer_type == "LanguageGroup":
            pool = language_groups_pool
        elif answer_type == "GreetingType":
            pool = greeting_types_pool
        else:
            pool = countries_pool

        # Remove any duplicates that might still exist
        seen = set()
        final_unique = []
        for opt in unique:
            if opt not in seen:
                final_unique.append(opt)
                seen.add(opt)
        unique = final_unique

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
                    final_options.append(cand)
                    break
            if len(final_options) == 4:
                break
        
        return final_options

    # Question templates for greetings
    #判断类型
    greeting_type_question_templates = [
        {
            "question": "This is an audio in COUNTRY, what kind of greeting is this?",
            "answer": "GreetingType"
        },
        {
            "question": "What type of social interaction does this audio of greeting represent?",
            "answer": "GreetingType"
        },
        {
            "question": "This audio is most commonly used for which type of communication?",
            "answer": "GreetingType"
        }
    ]
    #判断国家
    country_question_templates = [
        {
            "question": "Which country's everyday conversation does this audio most likely reflect?",
            "answer": "COUNTRY"
        },
        {
            "question": "The greeting in this audio is typically used in which country?",
            "answer": "COUNTRY"
        },
        {
            "question": "In which nation would you most likely hear this audio of greeting?",
            "answer": "COUNTRY"
        }
    ]
    #判断语言
    language_group_question_templates = [
        {
            "question": "Based on the pronunciation and tone of this audio of greeting, this greeting likely comes from which language group?",
            "answer": "LanguageGroup"
        },
        {
            "question": "This audio's linguistic characteristics suggest it belongs to which language family?",
            "answer": "LanguageGroup"
        },
        {
            "question": "The phonetic patterns in this audio of greeting indicate which language group?",
            "answer": "LanguageGroup"
        }
    ]
    
    # Generate questions
    questions = []
    question_id = 1
    letters = ["A", "B", "C", "D"]
    answer_letter_counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    
    for greeting_file in greetings_files:
        file_path = greeting_file["file"]
        country = greeting_file["country"]
        category = greeting_file["category"]
        greeting_type = greeting_file["type"]
        language_group = greeting_file["language_group"]
        
        # Determine the correct greeting type based on the file
        correct_greeting_type = "Hello" if greeting_type == "hello" else "Goodbye"
        
        # Choose appropriate question templates
        greeting_type_template = random.choice(greeting_type_question_templates)
        country_template = random.choice(country_question_templates)
        language_group_template = random.choice(language_group_question_templates)
        
        question_templates = [greeting_type_template, country_template, language_group_template]
        
        # Generate questions for each audio file
        for i, template in enumerate(question_templates):
            # Generate options based on question type
            if template["answer"] == "GreetingType":
                # For greeting type questions, randomly select from greeting types pool
                options = [correct_greeting_type]  # Start with correct answer
                available_distractors = [opt for opt in greeting_types_pool if opt != correct_greeting_type]
                random.shuffle(available_distractors)
                for distractor in available_distractors:
                    if len(options) < 4:
                        options.append(distractor)
                    else:
                        break
                        
            elif template["answer"] == "COUNTRY":
                # For country questions, randomly select from countries pool
                options = [country]  # Start with correct answer
                available_distractors = [opt for opt in countries_pool if opt != country]
                random.shuffle(available_distractors)
                for distractor in available_distractors:
                    if len(options) < 4:
                        options.append(distractor)
                    else:
                        break
                    
            elif template["answer"] == "LanguageGroup":
                # For language group questions, randomly select from language groups pool
                options = [language_group]  # Start with correct answer
                available_distractors = [opt for opt in language_groups_pool if opt != language_group]
                random.shuffle(available_distractors)
                for distractor in available_distractors:
                    if len(options) < 4:
                        options.append(distractor)
                    else:
                        break
            
            # Create the question
            # Determine correct answer value based on template definition
            if template["answer"] == "COUNTRY":
                correct_answer = country
            elif template["answer"] == "LanguageGroup":
                correct_answer = language_group
            elif template["answer"] == "GreetingType":
                correct_answer = correct_greeting_type
            else:
                correct_answer = template["answer"]

            # Shuffle the options to randomize their order
            random.shuffle(options)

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
                "audio_type": "greeting",
                "question_type": "MCQ"
            }
            
            questions.append(question)
            question_id += 1
    
    # Save to JSON file
    output_file = "wav_files/Greetings/Greetings_Questions.json"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully generated {len(questions)} questions for {len(greetings_files)} greetings audio files.")
    print(f"Questions saved to: {output_file}")
    
    # Print summary
    print(f"\nQuestions generated by greeting type:")
    type_counts = {}
    for q in questions:
        audio_file = q["Audio"].lower()
        if "hello" in audio_file:
            audio_type = "hello"
        elif "goodbye" in audio_file:
            audio_type = "goodbye"
        else:
            audio_type = "other"
        type_counts[audio_type] = type_counts.get(audio_type, 0) + 1
    
    for audio_type, count in sorted(type_counts.items()):
        print(f"  {audio_type}: {count} questions")

if __name__ == "__main__":
    generate_greetings_questions()
