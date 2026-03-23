#!/usr/bin/env python3
"""
Script to generate questions for cultural instrument audio files
"""

import json
import os
import random
from pathlib import Path

def generate_cultural_instrument_questions():
    """Generate questions for all cultural instrument audio files"""
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Define all cultural instrument audio files with their categories
    instrument_files = [
        # Chinese instruments
        {"file": "古琴_China.wav", "instrument": "Guqin", "country": "China", "category": "string", "type": "traditional_chinese", "english_name": "Guqin"},
        {"file": "古筝_China.wav", "instrument": "Guzheng", "country": "China", "category": "string", "type": "traditional_chinese", "english_name": "Guzheng"},
        {"file": "琵琶_China.wav", "instrument": "Pipa", "country": "China", "category": "string", "type": "traditional_chinese", "english_name": "Pipa"},
        {"file": "萧_China.wav", "instrument": "Xiao", "country": "China", "category": "wind", "type": "traditional_chinese", "english_name": "Xiao"},
        {"file": "笙_China.WAV", "instrument": "Sheng", "country": "China", "category": "wind", "type": "traditional_chinese", "english_name": "Sheng"},
        
        # European instruments
        {"file": "nyckelharpa_Sweden.wav", "instrument": "Nyckelharpa", "country": "Sweden", "category": "string", "type": "traditional_european", "english_name": "Nyckelharpa"},
        {"file": "Irish bagpipes.wav", "instrument": "Irish Bagpipes", "country": "Ireland", "category": "wind", "type": "traditional_european", "english_name": "Irish Bagpipes"},
        {"file": "Scottish smallpipe.wav", "instrument": "Scottish Smallpipes", "country": "Scotland", "category": "wind", "type": "traditional_european", "english_name": "Scottish Smallpipes"},
        {"file": "Tin whistle_Ireland.wav", "instrument": "Tin Whistle", "country": "Ireland", "category": "wind", "type": "traditional_european", "english_name": "Tin Whistle"},
        {"file": "Willow flute_Norway.wav", "instrument": "Willow Flute", "country": "Norway", "category": "wind", "type": "traditional_european", "english_name": "Willow Flute"},
        {"file": "timbrel_Italy.wav", "instrument": "Timbrel", "country": "Italy", "category": "percussion", "type": "traditional_european", "english_name": "Timbrel"},
        
        # Asian instruments
        {"file": "Balinese gamelan.wav", "instrument": "Balinese Gamelan", "country": "Indonesia", "category": "percussion", "type": "traditional_asian", "english_name": "Balinese Gamelan"},
        {"file": "Kanjira_India.wav", "instrument": "Kanjira", "country": "India", "category": "percussion", "type": "traditional_asian", "english_name": "Kanjira"},
        
        # Middle Eastern instruments
        {"file": "Rubab_Afghanistan.wav", "instrument": "Rubab", "country": "Afghanistan", "category": "string", "type": "traditional_middle_eastern", "english_name": "Rubab"},
        
        # Russian instruments
        {"file": "gusli_Russia.WAV", "instrument": "Gusli", "country": "Russia", "category": "string", "type": "traditional_russian", "english_name": "Gusli"},
    ]
    
    # Map countries to regions for region-based questions
    region_map = {
        # East Asia
        "China": "East Asian",
        "Japan": "East Asian",
        "Korea": "East Asian",
        "Taiwan": "East Asian",
        "Vietnam": "East Asian",
        # Southeast Asia
        "Indonesia": "Southeast Asian",
        "Thailand": "Southeast Asian",
        "Malaysia": "Southeast Asian",
        "Philippines": "Southeast Asian",
        # South Asia
        "India": "South Asian",
        "Pakistan": "South Asian",
        "Bangladesh": "South Asian",
        "Sri Lanka": "South Asian",
        # Europe
        "Sweden": "European",
        "Ireland": "European",
        "Scotland": "European",
        "Norway": "European",
        "Italy": "European",
        "Germany": "European",
        "France": "European",
        "UK": "European",
        "Russia": "European",
        # Middle East
        "Afghanistan": "Middle Eastern",
        "Iran": "Middle Eastern",
        "Turkey": "Middle Eastern",
        "Egypt": "Middle Eastern",
        # Americas
        "USA": "American",
        "Canada": "American",
        "Mexico": "American",
        "Brazil": "American",
    }

    def get_region(country: str) -> str:
        return region_map.get(country, "Global")

    # Map countries to cultural traditions
    cultural_tradition_map = {
        "China": "Chinese",
        "Japan": "Japanese",
        "Korea": "Korean",
        "Indonesia": "Indonesian",
        "India": "Indian",
        "Sweden": "Swedish",
        "Ireland": "Irish",
        "Scotland": "Scottish",
        "Norway": "Norwegian",
        "Italy": "Italian",
        "Germany": "German",
        "France": "French",
        "UK": "British",
        "Russia": "Russian",
        "Afghanistan": "Afghan",
        "USA": "American",
        "Canada": "Canadian",
    }

    def get_cultural_tradition(country: str) -> str:
        return cultural_tradition_map.get(country, "Global")

    # Map instruments to their playing techniques
    playing_technique_map = {
        "Guqin": "plucking",
        "Guzheng": "plucking",
        "Pipa": "plucking",
        "Xiao": "blowing",
        "Sheng": "blowing",
        "Nyckelharpa": "bowing",
        "Irish Bagpipes": "blowing",
        "Scottish Smallpipes": "blowing",
        "Tin Whistle": "blowing",
        "Willow Flute": "blowing",
        "Timbrel": "striking",
        "Balinese Gamelan": "striking",
        "Kanjira": "striking",
        "Rubab": "plucking",
        "Gusli": "plucking",
    }

    def get_playing_technique(instrument: str) -> str:
        return playing_technique_map.get(instrument, "playing")

    # Map instruments to their materials
    material_map = {
        "Guqin": "wood and silk strings",
        "Guzheng": "wood and metal strings",
        "Pipa": "wood and silk strings",
        "Xiao": "bamboo",
        "Sheng": "bamboo and metal",
        "Nyckelharpa": "wood and metal strings",
        "Irish Bagpipes": "wood and leather",
        "Scottish Smallpipes": "wood and leather",
        "Tin Whistle": "metal",
        "Willow Flute": "wood",
        "Timbrel": "wood and animal skin",
        "Balinese Gamelan": "bronze and wood",
        "Kanjira": "wood and animal skin",
        "Rubab": "wood and gut strings",
        "Gusli": "wood and metal strings",
    }

    def get_material(instrument: str) -> str:
        return material_map.get(instrument, "traditional materials")

    # Map instruments to their cultural events
    cultural_event_map = {
        "Guqin": "Chinese classical music performances",
        "Guzheng": "Chinese traditional ceremonies",
        "Pipa": "Chinese opera and folk music",
        "Xiao": "Chinese meditation and poetry recitals",
        "Sheng": "Chinese temple ceremonies",
        "Nyckelharpa": "Swedish folk festivals",
        "Irish Bagpipes": "Irish traditional celebrations",
        "Scottish Smallpipes": "Scottish Highland gatherings",
        "Tin Whistle": "Irish pub sessions",
        "Willow Flute": "Norwegian folk music events",
        "Timbrel": "Italian Renaissance festivals",
        "Balinese Gamelan": "Balinese temple ceremonies",
        "Kanjira": "Indian classical music concerts",
        "Rubab": "Afghan traditional gatherings",
        "Gusli": "Russian folk festivals",
    }

    def get_cultural_event(instrument: str) -> str:
        return cultural_event_map.get(instrument, "traditional cultural events")

    def label_options(options):
        labels = ["A", "B", "C", "D"]
        return [f"{label}. {opt}" for label, opt in zip(labels, options)]

    # Pools for distractors
    countries_pool = sorted({item["country"] for item in instrument_files} | {
        "China", "Japan", "Korea", "India", "Indonesia", "Thailand", "Vietnam",
        "Sweden", "Ireland", "Scotland", "Norway", "Italy", "Germany", "France", "UK", "Russia",
        "Afghanistan", "Iran", "Turkey", "Egypt", "USA", "Canada", "Mexico", "Brazil"
    })
    regions_pool = [
        "European", "East Asian", "Southeast Asian", "South Asian", "Middle Eastern",
        "American", "African", "Oceania", "Latin American"
    ]
    cultural_traditions_pool = [
        "Chinese", "Japanese", "Korean", "Indonesian", "Indian", "Thai", "Vietnamese",
        "Swedish", "Irish", "Scottish", "Norwegian", "Italian", "German", "French", "British", "Russian",
        "Afghan", "Iranian", "Turkish", "Egyptian", "American", "Canadian", "Mexican", "Brazilian"
    ]
    
    # Cultural events pool for distractors
    events_pool = [
        "Chinese classical music performances", "Chinese traditional ceremonies", "Chinese opera and folk music",
        "Chinese meditation and poetry recitals", "Chinese temple ceremonies", "Swedish folk festivals",
        "Irish traditional celebrations", "Scottish Highland gatherings", "Irish pub sessions",
        "Norwegian folk music events", "Italian Renaissance festivals", "Balinese temple ceremonies",
        "Indian classical music concerts", "Afghan traditional gatherings", "Russian folk festivals",
        "Jazz festivals", "American rock concerts", "Electronic music events", "Classical symphony concerts",
        "Wedding ceremonies", "Religious services", "Cultural festivals", "Traditional dance performances"
    ]
    
    # Realistic instrument distractors (English only)
    instrument_distractors = [
        "Erhu (Chinese violin)", "Dizi (Chinese flute)", "Pipa (Chinese lute)", "Guzheng (Chinese zither)",
        "Koto (Japanese zither)", "Shakuhachi (Japanese flute)", "Taiko (Japanese drum)", "Biwa (Japanese lute)",
        "Gayageum (Korean zither)", "Daegeum (Korean flute)", "Janggu (Korean drum)", "Geomungo (Korean zither)",
        "Sitar (Indian string)", "Tabla (Indian drums)", "Bansuri (Indian flute)", "Sarod (Indian lute)",
        "Angklung (Indonesian bamboo)", "Gamelan (Indonesian ensemble)", "Kendang (Indonesian drum)", "Suling (Indonesian flute)",
        "Fiddle (European string)", "Accordion (European keyboard)", "Hurdy-gurdy (European string)", "Dulcimer (European string)",
        "Oud (Middle Eastern lute)", "Qanun (Middle Eastern zither)", "Ney (Middle Eastern flute)", "Darbuka (Middle Eastern drum)",
        "Balalaika (Russian string)", "Domra (Russian string)", "Garmon (Russian accordion)", "Treshchotka (Russian percussion)",
        "Harp (Celtic string)", "Bodhran (Celtic drum)", "Uilleann pipes (Celtic wind)", "Tin whistle (Celtic wind)",
        "Kantele (Finnish zither)", "Jouhikko (Finnish bowed)", "Kantele (Finnish plucked)", "Torvi (Finnish horn)"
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
        if answer_type == "INSTRUMENT":
            pool = instrument_distractors
        elif answer_type == "Region":
            pool = regions_pool
        elif answer_type == "CulturalTradition":
            pool = cultural_traditions_pool
        elif answer_type == "Category":
            pool = categories_pool
        elif answer_type == "Technique":
            pool = techniques_pool
        elif answer_type == "Material":
            pool = materials_pool
        elif answer_type == "EVENT":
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

        # Event-specific constraints: avoid semantically similar options
        if answer_type == "EVENT":
            # Avoid having both "Chinese classical music performances" and "Chinese traditional ceremonies"
            if "Chinese classical music performances" in unique and "Chinese traditional ceremonies" in unique:
                if correct_answer == "Chinese classical music performances":
                    unique = [x for x in unique if x != "Chinese traditional ceremonies"]
                else:
                    unique = [x for x in unique if x != "Chinese classical music performances"]
            
            # Avoid having both "Chinese temple ceremonies" and "Chinese traditional ceremonies"
            if "Chinese temple ceremonies" in unique and "Chinese traditional ceremonies" in unique:
                if correct_answer == "Chinese temple ceremonies":
                    unique = [x for x in unique if x != "Chinese traditional ceremonies"]
                else:
                    unique = [x for x in unique if x != "Chinese temple ceremonies"]
            
            # Avoid having both "Chinese classical music performances" and "Chinese temple ceremonies"
            if "Chinese classical music performances" in unique and "Chinese temple ceremonies" in unique:
                if correct_answer == "Chinese classical music performances":
                    unique = [x for x in unique if x != "Chinese temple ceremonies"]
                else:
                    unique = [x for x in unique if x != "Chinese classical music performances"]
            
            # Avoid having both "Irish traditional celebrations" and "Irish pub sessions"
            if "Irish traditional celebrations" in unique and "Irish pub sessions" in unique:
                if correct_answer == "Irish traditional celebrations":
                    unique = [x for x in unique if x != "Irish pub sessions"]
                else:
                    unique = [x for x in unique if x != "Irish traditional celebrations"]
            
            # Avoid having both "Swedish folk festivals" and "Norwegian folk music events"
            if "Swedish folk festivals" in unique and "Norwegian folk music events" in unique:
                if correct_answer == "Swedish folk festivals":
                    unique = [x for x in unique if x != "Norwegian folk music events"]
                else:
                    unique = [x for x in unique if x != "Swedish folk festivals"]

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
                    final_options.append(cand)
                    break
            if len(final_options) == 4:
                break
        
        return final_options

    # Question templates for different types of instrument questions
    #判断乐器
    instrument_identity_templates = [
        {
            "question": "What type of traditional instrument is heard in this recording?",
            "options": ["INSTRUMENT", " Violin", "Piano", "Guitar"],
            "answer": "INSTRUMENT"
        },
        {
            "question": "Which cultural instrument is being played in this audio?",
            "options": ["INSTRUMENT", "Pipa", "Erhu", "Dizi"],
            "answer": "INSTRUMENT"
        },
        {
            "question": "What traditional musical instrument produces this sound?",
            "options": ["INSTRUMENT", "Jouhikko", "Hardanger fiddle", "Nyckelharpa"],
            "answer": "INSTRUMENT"
        }
    ]
    #判断国家
    cultural_origin_templates = [
        {
            "question": "Which country's cultural tradition does this instrument in this audio represent?",
            "options": ["COUNTRY", "Malaysia", "Philippines", "Thailand"],
            "answer": "COUNTRY"
        },
        {
            "question": "What cultural heritage does this audio of an instrument belong to?",
            "options": ["COUNTRY", "Poland", "Finland","Ukraine"],
            "answer": "COUNTRY"
        },
        {
            "question": "This audio of a musical piece most likely originates from which country?",
            "options": ["COUNTRY", "US", "Germany", "Sweden"],
            "answer": "COUNTRY"
        }
    ]
    #判断地区
    regional_templates = [
        {
            "question": "Which geographical region does this audio of an instrument originate from?",
            "options": ["REGION", "Central Europe", "Western Europe","Middle East"],
            "answer": "REGION"
        },
        {
            "question": "What part of the world is this audio of an instrument native to?",
            "options": ["REGION", "DISTRACTOR1", "DISTRACTOR2", "DISTRACTOR3"],
            "answer": "REGION"
        },
        {
            "question": "Which cultural region does this audio of an instrument represent?",
            "options": ["REGION", "Southeast Asia", "Pacific Islands", "South Asia"],
            "answer": "REGION"
        }
    ]
    #判断场合
    event_templates = [
        {
            "question": "This type of music in the audio is most often performed during which cultural events?",
            "options": ["EVENT", "DISTRACTOR1", "DISTRACTOR2", "DISTRACTOR3"],
            "answer": "EVENT"
        },
        {
            "question": "This type of music heard in the audio is most often performed during which cultural events?",
            "options": ["EVENT", "DISTRACTOR1", "DISTRACTOR2", "DISTRACTOR3"],
            "answer": "EVENT"
        },
        {
            "question": "Which cultural event does this audio of an instrument represent?",
            "options": ["EVENT", "DISTRACTOR1", "DISTRACTOR2", "DISTRACTOR3"],
            "answer": "EVENT"
        }
    ]

    # Generate questions
    questions = []
    question_id = 1
    letters = ["A", "B", "C", "D"]
    answer_letter_counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    
    for instrument_file in instrument_files:
        file_path = instrument_file["file"]
        instrument = instrument_file["instrument"]
        country = instrument_file["country"]
        category = instrument_file["category"]
        instrument_type = instrument_file["type"]
        english_name = instrument_file["english_name"]
        region = get_region(country)
        cultural_tradition = get_cultural_tradition(country)
        playing_technique = get_playing_technique(instrument)
        material = get_material(instrument)
        cultural_event = get_cultural_event(instrument)
        
        # Choose question templates for this instrument
        question_templates = [
            random.choice(instrument_identity_templates),
            random.choice(cultural_origin_templates),
            random.choice(regional_templates),
            random.choice(event_templates)
        ]
        
        # Generate questions for each audio file
        for i, template in enumerate(question_templates):
            # Create options, avoiding similar category countries in the same question
            options = template["options"].copy()
            
            # Replace placeholders
            if "INSTRUMENT" in options:
                options = [instrument if opt == "INSTRUMENT" else opt for opt in options]
            
            if "COUNTRY" in options:
                options = [country if opt == "COUNTRY" else opt for opt in options]
            
            if "REGION" in options:
                options = [region if opt == "REGION" else opt for opt in options]
            
            if "CulturalTradition" in options:
                options = [cultural_tradition if opt == "CulturalTradition" else opt for opt in options]

            if "Category" in options:
                options = [category if opt == "Category" else opt for opt in options]

            if "Technique" in options:
                options = [playing_technique if opt == "Technique" else opt for opt in options]

            if "Material" in options:
                options = [material if opt == "Material" else opt for opt in options]

            if "EVENT" in options:
                options = [cultural_event if opt == "EVENT" else opt for opt in options]

            # Replace DISTRACTOR placeholders with random distractors from appropriate pools
            for i, opt in enumerate(options):
                if opt == "DISTRACTOR1" or opt == "DISTRACTOR2" or opt == "DISTRACTOR3":
                    # Determine which pool to use based on the question type
                    if template["answer"] == "INSTRUMENT":
                        pool = instrument_distractors
                    elif template["answer"] == "CulturalTradition":
                        pool = cultural_traditions_pool
                    elif template["answer"] == "REGION":
                        pool = regions_pool
                    elif template["answer"] == "Category":
                        pool = categories_pool
                    elif template["answer"] == "Technique":
                        pool = techniques_pool
                    elif template["answer"] == "Material":
                        pool = materials_pool
                    elif template["answer"] == "EVENT":
                        pool = events_pool
                    else:
                        pool = countries_pool
                    
                    # Get a random distractor that's not already in options and not the correct answer
                    available_distractors = [d for d in pool if d not in options and d != correct_answer]
                    
                    # Additional filtering for EVENT questions to avoid semantically similar options
                    if template["answer"] == "EVENT":
                        # Remove semantically similar options
                        if "Chinese classical music performances" in options:
                            available_distractors = [d for d in available_distractors if d not in ["Chinese traditional ceremonies", "Chinese temple ceremonies"]]
                        if "Chinese traditional ceremonies" in options:
                            available_distractors = [d for d in available_distractors if d not in ["Chinese classical music performances", "Chinese temple ceremonies"]]
                        if "Chinese temple ceremonies" in options:
                            available_distractors = [d for d in available_distractors if d not in ["Chinese classical music performances", "Chinese traditional ceremonies"]]
                        if "Irish traditional celebrations" in options:
                            available_distractors = [d for d in available_distractors if d not in ["Irish pub sessions"]]
                        if "Irish pub sessions" in options:
                            available_distractors = [d for d in available_distractors if d not in ["Irish traditional celebrations"]]
                        if "Swedish folk festivals" in options:
                            available_distractors = [d for d in available_distractors if d not in ["Norwegian folk music events"]]
                        if "Norwegian folk music events" in options:
                            available_distractors = [d for d in available_distractors if d not in ["Swedish folk festivals"]]
                    
                    if available_distractors:
                        options[i] = random.choice(available_distractors)
                    else:
                        # Fallback to a generic distractor
                        options[i] = f"Option {i+1}"
            
            # Create the question
            # Determine correct answer value based on template definition
            if template["answer"] == "INSTRUMENT":
                correct_answer = instrument
            elif template["answer"] == "COUNTRY":
                correct_answer = country
            elif template["answer"] == "REGION":
                correct_answer = region
            elif template["answer"] == "CulturalTradition":
                correct_answer = cultural_tradition
            elif template["answer"] == "Category":
                correct_answer = category
            elif template["answer"] == "Technique":
                correct_answer = playing_technique
            elif template["answer"] == "Material":
                correct_answer = material
            elif template["answer"] == "EVENT":
                correct_answer = cultural_event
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
                "Question": template["question"],
                "Options": labeled_opts,
                "answer": answer_letter,
                "audio_type": "instrument",
                "question_type": "MCQ"
            }
            
            questions.append(question)
            question_id += 1
    
    # Save to JSON file
    output_file = "Specific instruments_Question.json"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully generated {len(questions)} questions for {len(instrument_files)} cultural instrument audio files.")
    print(f"Questions saved to: {output_file}")
    
    # Print summary
    print(f"\nQuestions generated by instrument type:")
    type_counts = {}
    for q in questions:
        audio_file = q["Audio"].lower()
        if "china" in audio_file:
            audio_type = "Chinese instruments"
        elif "sweden" in audio_file or "ireland" in audio_file or "scotland" in audio_file or "norway" in audio_file or "italy" in audio_file:
            audio_type = "European instruments"
        elif "indonesia" in audio_file or "india" in audio_file:
            audio_type = "Asian instruments"
        elif "afghanistan" in audio_file:
            audio_type = "Middle Eastern instruments"
        elif "russia" in audio_file:
            audio_type = "Russian instruments"
        else:
            audio_type = "other"
        type_counts[audio_type] = type_counts.get(audio_type, 0) + 1
    
    for audio_type, count in sorted(type_counts.items()):
        print(f"  {audio_type}: {count} questions")

if __name__ == "__main__":
    generate_cultural_instrument_questions()
