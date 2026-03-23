#!/usr/bin/env python3
"""
Script to generate questions for all animal sounds audio files
"""

import json
import os
import random
from pathlib import Path

def generate_animal_sounds_questions():
    """Generate questions for all animal sounds audio files"""
    
    # Define all animal sound files with their categories
    animal_files = [
        # Cock sounds
        {"file": "cock_Sweden.wav", "animal": "cock", "country": "Sweden", "category": "cock"},
        {"file": "cock_USA.wav", "animal": "cock", "country": "USA", "category": "cock"},
        
        # Duck sounds
        {"file": "Duck_CHN.wav", "animal": "duck", "country": "China", "category": "duck"},
        {"file": "Duck_Japan.wav", "animal": "duck", "country": "Japan", "category": "duck"},
        {"file": "Duck_Turkey.wav", "animal": "duck", "country": "Turkey", "category": "duck"},
        {"file": "Duck_Arabic.wav", "animal": "duck", "country": "Arabic", "category": "duck_similar"},
        {"file": "Duck_Brazil.wav", "animal": "duck", "country": "Brazil", "category": "duck_similar"},
        {"file": "Duck_Eng.wav", "animal": "duck", "country": "English", "category": "duck_similar"},
        {"file": "Duck_Germany.wav", "animal": "duck", "country": "Germany", "category": "duck_similar"},
        {"file": "Duck_Italy.wav", "animal": "duck", "country": "Italy", "category": "duck_similar"},
        {"file": "Duck_USA.wav", "animal": "duck", "country": "USA", "category": "duck_similar"},
        
        # Frog sounds
        {"file": "Frog_arabic.wav", "animal": "frog", "country": "Arabic", "category": "frog"},
        {"file": "Frog_Brazil.wav", "animal": "frog", "country": "Brazil", "category": "frog"},
        {"file": "Frog_Germany.wav", "animal": "frog", "country": "Germany", "category": "frog"},
        {"file": "Frog_Italy.wav", "animal": "frog", "country": "Italy", "category": "frog"},
        {"file": "Frog_Turkey.wav", "animal": "frog", "country": "Turkey", "category": "frog"},
        
        # Goat sounds
        {"file": "Goat_CHN.wav", "animal": "goat", "country": "China", "category": "goat"},
        {"file": "Goat_Eng.wav", "animal": "goat", "country": "English", "category": "goat"},
        {"file": "Goat_Japan.wav", "animal": "goat", "country": "Japan", "category": "goat"},
        {"file": "Goat_Sweden.wav", "animal": "goat", "country": "Sweden", "category": "goat"},
        
        # Mouse sounds
        {"file": "Mouse_CHN.wav", "animal": "mouse", "country": "China", "category": "mouse"},
        {"file": "Mouse_Eng.wav", "animal": "mouse", "country": "English", "category": "mouse"},
        {"file": "Mouse_Japan.wav", "animal": "mouse", "country": "Japan", "category": "mouse"},
        
        # Pig sounds
        {"file": "Pig_CHN.wav", "animal": "pig", "country": "China", "category": "pig"},
        {"file": "Pig_Eng.wav", "animal": "pig", "country": "English", "category": "pig"},
        {"file": "Pig_Japan.wav", "animal": "pig", "country": "Japan", "category": "pig"},
        {"file": "Pig_Sweden.wav", "animal": "pig", "country": "Sweden", "category": "pig"},
        
        # Bee sounds
        {"file": "Bee_Germany.wav", "animal": "bee", "country": "Germany", "category": "bee"},
        {"file": "Bee_Arabic.wav", "animal": "bee", "country": "Arabic", "category": "bee_similar"},
        {"file": "Bee_Brazil.wav", "animal": "bee", "country": "Brazil", "category": "bee_similar"},
        {"file": "Bee_Italy.wav", "animal": "bee", "country": "Italy", "category": "bee_similar"},
        {"file": "Bee_Turkey.wav", "animal": "bee", "country": "Turkey", "category": "bee_similar"},
        {"file": "Bee_USA.wav", "animal": "bee", "country": "USA", "category": "bee_similar"},
        
        # Bird sounds
        {"file": "Bird_ChN.wav", "animal": "bird", "country": "China", "category": "bird"},
        {"file": "Bird_Eng.wav", "animal": "bird", "country": "English", "category": "bird"},
        {"file": "Bird_Japan.wav", "animal": "bird", "country": "Japan", "category": "bird"},
        {"file": "Bird_Sweden.wav", "animal": "bird", "country": "Sweden", "category": "bird"},
        
        # Cat sounds
        {"file": "Cat_Japan.wav", "animal": "cat", "country": "Japan", "category": "cat"},
        {"file": "Cat_Arabic.wav", "animal": "cat", "country": "Arabic", "category": "cat_similar"},
        {"file": "Cat_Brazil.wav", "animal": "cat", "country": "Brazil", "category": "cat_similar"},
        {"file": "Cat_CHN.wav", "animal": "cat", "country": "China", "category": "cat_similar"},
        {"file": "Cat_Eng.wav", "animal": "cat", "country": "English", "category": "cat_similar"},
        {"file": "Cat_Germany.wav", "animal": "cat", "country": "Germany", "category": "cat_similar"},
        {"file": "Cat_USA.wav", "animal": "cat", "country": "USA", "category": "cat_similar"},
        
        # Cow sounds
        {"file": "Cow_CHN.wav", "animal": "cow", "country": "China", "category": "cow"},
        {"file": "Cow_Eng.wav", "animal": "cow", "country": "English", "category": "cow"},
        {"file": "Cow_Japan.wav", "animal": "cow", "country": "Japan", "category": "cow"},
        {"file": "Cow_Sweden.wav", "animal": "cow", "country": "Sweden", "category": "cow"},
        
        # Dog sounds
        {"file": "Dog_CHN.wav", "animal": "dog", "country": "China", "category": "dog"},
        {"file": "Dog_Eng.wav", "animal": "dog", "country": "English", "category": "dog"},
        {"file": "Dog_Japan.wav", "animal": "dog", "country": "Japan", "category": "dog"},
        {"file": "Dog_Sweden.wav", "animal": "dog", "country": "Sweden", "category": "dog"}
    ]
    
    # Map countries/language-tags to regions for region-based questions
    region_map = {
        # East Asia
        "China": "East Asian",
        "Japan": "East Asian",
        "Taiwan": "East Asian",
        "Vietnam": "East Asian",
        # Europe
        "Sweden": "European",
        "Germany": "European",
        "Italy": "European",
        "France": "European",
        "Portugal": "European",
        "Spain": "European",
        "Netherlands": "European",
        "England": "European",
        "United Kingdom": "European",
        # Americas
        "USA": "American",
        "United States": "American",
        "Brazil": "Latin American",
        # Middle East
        "Turkey": "Middle Eastern",
        "Arabic": "Middle Eastern",
        # Language tags (approximate)
        "English": "European",
    }

    def get_region(country_or_tag: str) -> str:
        return region_map.get(country_or_tag, "Global")

    # Map countries/language-tags to primary language for language-based questions
    language_map = {
        # East Asia
        "China": "Chinese",
        "Japan": "Japanese",
        "Vietnam": "Vietnamese",
        # Europe
        "Sweden": "Swedish",
        "Germany": "German",
        "Italy": "Italian",
        "France": "French",
        "Portugal": "Portuguese",
        "Spain": "Spanish",
        "Netherlands": "Dutch",
        "England": "English",
        "United Kingdom": "English",
        # Americas
        "USA": "English",
        "United States": "English",
        "Brazil": "Portuguese",
        # Middle East
        "Turkey": "Turkish",
        "Arabic": "Arabic",
        # Language tags passthrough
        "English": "English",
    }

    def get_language(country_or_tag: str) -> str:
        return language_map.get(country_or_tag, "Unknown")

    def label_options(options):
        labels = ["A", "B", "C", "D"]
        return [f"{label}. {opt}" for label, opt in zip(labels, options)]

    # Pools used to backfill unique distractors
    countries_pool = sorted({item["country"] for item in animal_files} | {
        "China", "Japan", "Sweden", "Germany", "Italy", "France", "Portugal",
        "Spain", "Netherlands", "England", "United Kingdom", "USA", "Brazil",
        "Turkey", "Vietnam"
    })
    regions_pool = [
        "European", "East Asian", "American", "Latin American", "Middle Eastern",
        "Southeast Asian", "South Asian", "African", "Oceania"
    ]
    languages_pool = [
        "English", "Chinese", "Japanese", "Vietnamese", "Swedish", "German",
        "Italian", "French", "Portuguese", "Spanish", "Dutch", "Turkish", "Arabic",
        "Korean"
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

        # Choose backfill pool
        if answer_type == "Region":
            pool = regions_pool
        elif answer_type == "Language":
            pool = languages_pool
        else:
            pool = countries_pool

        # Region-specific constraint: avoid having both "Asian" and "East Asian"
        if answer_type == "Region" and "Asian" in unique and "East Asian" in unique:
            # Prefer keeping the correct answer variant
            if correct_answer == "Asian":
                # Remove East Asian
                unique = [x for x in unique if x != "East Asian"]
            else:
                # Default case: keep East Asian, remove Asian
                unique = [x for x in unique if x != "Asian"]

        # Region-specific constraint: avoid having both "American" and "Latin American"
        if answer_type == "Region" and "American" in unique and "Latin American" in unique:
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
                    unique.append(cand)
                if len(unique) == 4:
                    break
        return unique

    # Question templates for each animal sound
    #判断国家和地区？
    question_templates = [
        {
            "question": "The onomatopoeia for a {animal}'s sound in this audio is most commonly used in which country/language?",
            "options": ["COUNTRY", "France", "Germany", "Italy"],
            "answer": "COUNTRY"
        },
        {
            "question": "Which language's onomatopoeia for a {animal}'s sound in this audio does this audio reflect?",
            "options": ["English", "Language", "Spanish", "Portuguese"],
            "answer": "Language"
        },
        #判断地区
        {
            "question": "In which region would you most likely hear this style of onomatopoeia for a {animal}'s sound?",
            "options": ["Region", "Latin American", "Middle Eastern", "East Asian"],
            "answer": "Region"
        },
        # {
        #     "question": "The onomatopoeia for a {animal}'s sound in this audio is most likely associated with which region's culture?",
        #     "options": ["European", "Asian", "American", "Region"],
        #     "answer": "Region"
        # }
    ]
    
    # Generate questions
    questions = []
    question_id = 1
    letters = ["A", "B", "C", "D"]
    answer_letter_counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    
    for animal_file in animal_files:
        file_path = animal_file["file"]
        animal = animal_file["animal"]
        country = animal_file["country"]
        category = animal_file["category"]
        region = get_region(country)
        language = get_language(country)
        
        # Generate 5 questions for each audio file
        for i, template in enumerate(question_templates):
            # Determine correct answer value based on template definition
            # and build distractors randomly from a suitable pool
            answer_type = template["answer"]
            
            # Ensure no similar category countries appear together
            if category.endswith("_similar"):
                # For similar categories, avoid other countries from the same category
                base_category = category.replace("_similar", "")
                similar_countries = [f["country"] for f in animal_files if f["category"] == category and f["country"] != country]
                
                # Replace any similar category countries with different options
                for j, opt in enumerate(options):
                    if opt in similar_countries:
                        # Replace with a different country not in similar category
                        replacement_options = ["France", "Germany", "Italy", "Spain", "Portugal", "Netherlands"]
                        for replacement in replacement_options:
                            if replacement not in options and replacement not in similar_countries:
                                options[j] = replacement
                                break
            
            # Create the question
            if template["answer"] == "COUNTRY":
                correct_answer = country
            elif template["answer"] == "Region":
                correct_answer = region
            elif template["answer"] == "Language":
                correct_answer = language
            else:
                correct_answer = template["answer"]

            # Build random distractors pool based on answer type
            if answer_type == "Region":
                pool = [r for r in regions_pool if r != correct_answer]
            elif answer_type == "Language":
                pool = [l for l in languages_pool if l != correct_answer]
            else:
                # COUNTRY
                pool = [c for c in countries_pool if c != correct_answer]
                # If similar category, avoid other same-category countries as distractors
                if category.endswith("_similar"):
                    similar_countries = [f["country"] for f in animal_files if f["category"] == category and f["country"] != country]
                    pool = [c for c in pool if c not in similar_countries]

            # Sample up to 3 distractors randomly
            distractors = random.sample(pool, k=min(3, len(pool))) if len(pool) >= 3 else pool[:3]
            options = [correct_answer] + distractors

            # Ensure options are unique, exactly 4, and include the correct answer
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
                "Question": template["question"].replace("{animal}", animal),
                "Options": labeled_opts,
                "answer": answer_letter,
                "audio_type": "AnimalSound",
                "question_type": "MCQ"
            }
            
            questions.append(question)
            question_id += 1
    
    # Save to JSON file
    output_file = "wav_files/Animal sounds in different languages/Animal sounds_question1.json"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully generated {len(questions)} questions for {len(animal_files)} animal sound files.")
    print(f"Questions saved to: {output_file}")
    
    # Print summary
    print(f"\nQuestions generated by animal type:")
    animal_counts = {}
    for q in questions:
        animal = q["Audio"].split("_")[0].lower()
        animal_counts[animal] = animal_counts.get(animal, 0) + 1
    
    for animal, count in sorted(animal_counts.items()):
        print(f"  {animal}: {count} questions")

if __name__ == "__main__":
    generate_animal_sounds_questions()
