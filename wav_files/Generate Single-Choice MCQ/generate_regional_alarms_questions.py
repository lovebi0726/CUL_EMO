#!/usr/bin/env python3
"""
Script to generate questions for all regional alarms audio files
"""

import json
import os
import random
from pathlib import Path

def generate_regional_alarms_questions():
    """Generate questions for all regional alarms audio files"""
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Define all regional alarms audio files with their categories
    regional_alarms_files = [
        # Firefighting sounds
        {"file": "firefighting/USA_firefighting.wav", "country": "USA", "category": "firefighting", "type": "emergency_alarm"},
        {"file": "firefighting/Japan_firefighting.wav", "country": "Japan", "category": "firefighting", "type": "emergency_alarm"},
        {"file": "firefighting/Eng_firefighting.wav", "country": "UK", "category": "firefighting", "type": "emergency_alarm"},
        {"file": "firefighting/Norway_firefighting.wav", "country": "Norway", "category": "firefighting", "type": "emergency_alarm"},
        {"file": "firefighting/Germany_firefighting.wav", "country": "Germany", "category": "firefighting", "type": "emergency_alarm"},
        {"file": "firefighting/Italy_firefighting.wav", "country": "Italy", "category": "firefighting", "type": "emergency_alarm"},
        
        # Police sounds
        {"file": "police/Turkey_police.wav", "country": "Turkey", "category": "police", "type": "emergency_alarm"},
        {"file": "police/France_police.wav", "country": "France", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Brazil_police.wav", "country": "Brazil", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Spain_police.wav", "country": "Spain", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Russia_police.wav", "country": "Russia", "category": "police", "type": "emergency_alarm"},
        {"file": "police/UK_police.wav", "country": "UK", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Germany_police.wav", "country": "Germany", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Italy_police.wav", "country": "Italy", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Saudi Arabia_police.wav", "country": "Saudi Arabia", "category": "police", "type": "emergency_alarm"},
        {"file": "police/South Africa_police.wav", "country": "South Africa", "category": "police", "type": "emergency_alarm"},
        {"file": "police/US_police.wav", "country": "USA", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Chn_police.wav", "country": "China", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Japan_police.wav", "country": "Japan", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Singapore_police.wav", "country": "Singapore", "category": "police", "type": "emergency_alarm"},
        {"file": "police/India_police.wav", "country": "India", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Netherlands_police.wav", "country": "Netherlands", "category": "police", "type": "emergency_alarm"},
        {"file": "police/Arg_police.wav", "country": "Argentina", "category": "police", "type": "emergency_alarm"},
        
        # Ambulance sounds
        {"file": "ambulance/Belgium_ambulance.wav", "country": "Belgium", "category": "ambulance", "type": "emergency_alarm"},
        {"file": "ambulance/Netherlands_ambulance.wav", "country": "Netherlands", "category": "ambulance", "type": "emergency_alarm"},
        {"file": "ambulance/Japan_ambulance.wav", "country": "Japan", "category": "ambulance", "type": "emergency_alarm"},
        {"file": "ambulance/Korea_ambulance.wav", "country": "Korea", "category": "ambulance", "type": "emergency_alarm"},
        {"file": "ambulance/USA_ambulance.wav", "country": "USA", "category": "ambulance", "type": "emergency_alarm"}
    ]
    
    # Map countries to regions for region-based questions
    region_map = {
        # East Asia
        "China": "East Asian",
        "Japan": "East Asian",
        "Korea": "East Asian",
        "Singapore": "East Asian",
        "Taiwan": "East Asian",
        "Vietnam": "East Asian",
        # Europe
        "Germany": "European",
        "France": "European",
        "UK": "European",
        "Russia": "European",
        "Norway": "European",
        "Italy": "European",
        "Spain": "European",
        "Netherlands": "European",
        "Belgium": "European",
        "Turkey": "European",
        # Americas
        "USA": "American",
        "United States": "American",
        "Canada": "American",
        "Brazil": "Latin American",
        "Argentina": "Latin American",
        # South Asia
        "India": "South Asian",
        "Pakistan": "South Asian",
        "Bangladesh": "South Asian",
        # Middle East
        "Saudi Arabia": "Middle Eastern",
        # Africa
        "South Africa": "African",
    }

    def get_region(country: str) -> str:
        return region_map.get(country, "Global")

    # Map countries to emergency service traditions
    emergency_tradition_map = {
        "China": "Chinese",
        "Japan": "Japanese",
        "Korea": "Korean",
        "Singapore": "Singaporean",
        "Germany": "German",
        "France": "French",
        "UK": "British",
        "USA": "American",
        "Russia": "Russian",
        "Norway": "Norwegian",
        "Italy": "Italian",
        "Spain": "Spanish",
        "Netherlands": "Dutch",
        "Belgium": "Belgian",
        "Turkey": "Turkish",
        "Brazil": "Brazilian",
        "Argentina": "Argentine",
        "India": "Indian",
        "Saudi Arabia": "Saudi",
        "South Africa": "South African",
    }

    def get_emergency_tradition(country: str) -> str:
        return emergency_tradition_map.get(country, "Global")

    # Map categories to emergency contexts
    emergency_context_map = {
        "firefighting": "Fire emergency",
        "police": "Law enforcement",
        "ambulance": "Medical emergency"
    }

    def get_emergency_context(category: str) -> str:
        return emergency_context_map.get(category, "emergency situation")

    def label_options(options):
        labels = ["A", "B", "C", "D"]
        return [f"{label}. {opt}" for label, opt in zip(labels, options)]

    # Pools for distractors
    countries_pool = sorted({item["country"] for item in regional_alarms_files} | {
        "China", "Japan", "Korea", "Germany", "France", "UK", "USA", "Russia", "India",
        "Norway", "Italy", "Spain", "Netherlands", "Belgium", "Turkey", "Brazil", 
        "Argentina", "Singapore", "Saudi Arabia", "South Africa", "Canada", "Australia", 
        "Mexico", "Iran", "Egypt", "Thailand", "Malaysia", "Indonesia", "Philippines"
    })
    regions_pool = [
        "European", "East Asian", "American", "South Asian", "Middle Eastern",
        "Southeast Asian", "African", "Oceania", "Latin American"
    ]
    emergency_traditions_pool = [
        "Chinese", "Japanese", "Korean", "Singaporean", "German", "French", "British", 
        "American", "Russian", "Norwegian", "Italian", "Spanish", "Dutch", "Belgian", 
        "Turkish", "Brazilian", "Argentine", "Indian", "Saudi", "South African", 
        "Canadian", "Australian", "Mexican", "Iranian", "Egyptian", "Thai", "Malaysian"
    ]
    emergency_contexts_pool = [
        "Fire emergency", "Law enforcement", "Medical emergency", "Natural disaster",
        "Security alert"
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
        elif answer_type == "EmergencyTradition":
            pool = emergency_traditions_pool
        elif answer_type == "EmergencyContext":
            pool = emergency_contexts_pool
        elif answer_type == "REGION":
            pool = regions_pool
        else:
            pool = countries_pool

        # For EmergencyTradition questions, replace template distractors with random ones
        if answer_type == "EmergencyTradition":
            # Keep only the correct answer and replace other options with random distractors
            filtered_options = [opt for opt in unique if opt == correct_answer]
            # Add random distractors from the pool
            available_distractors = [opt for opt in emergency_traditions_pool if opt != correct_answer]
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

        # Region-specific constraint: avoid having "Asian", "South Asian", "East Asian", and "Southeast Asian" in the same question
        if answer_type in ["Region", "REGION"]:
            asian_terms = ["Asian", "South Asian", "East Asian", "Southeast Asian"]
            asian_terms_in_options = [term for term in asian_terms if term in unique]
            
            if len(asian_terms_in_options) > 1:
                # Keep only the correct answer if it's one of the Asian terms
                if correct_answer in asian_terms:
                    unique = [x for x in unique if x == correct_answer or x not in asian_terms]
                else:
                    # If correct answer is not Asian, remove all Asian terms except one
                    # Prefer more specific terms over generic "Asian"
                    if "East Asian" in unique:
                        unique = [x for x in unique if x not in ["Asian", "South Asian", "Southeast Asian"]]
                    elif "South Asian" in unique:
                        unique = [x for x in unique if x not in ["Asian", "East Asian", "Southeast Asian"]]
                    elif "Southeast Asian" in unique:
                        unique = [x for x in unique if x not in ["Asian", "East Asian", "South Asian"]]
                    else:
                        # Keep "Asian" and remove others
                        unique = [x for x in unique if x not in ["East Asian", "South Asian", "Southeast Asian"]]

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
                        asian_terms = ["Asian", "South Asian", "East Asian", "Southeast Asian"]
                        if cand in asian_terms and any(term in unique for term in asian_terms):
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
                        asian_terms = ["Asian", "South Asian", "East Asian", "Southeast Asian"]
                        if cand in asian_terms and any(term in final_options for term in asian_terms):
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

    # Three different templates for each emergency alarm question type

    #判断国家
    emergency_first_question_templates = [
        {
            "question": "Which country's emergency service does this audio of siren represent?",
            "options": ["France", "Germany", "COUNTRY", "Italy"],
            "answer": "COUNTRY"
        },
        {
            "question": "This audio of siren is typically used in which country?",
            "options": ["Spain", "COUNTRY", "Netherlands", "Belgium"],
            "answer": "COUNTRY"
        },
        {
            "question": "Which nation's emergency response system does this audio of siren belong to?",
            "options": ["Brazil", "Argentina", "COUNTRY", "Mexico"],
            "answer": "COUNTRY"
        }
    ]
    #判断紧急情况类型
    emergency_second_question_templates = [
        {
            "question": "What type of emergency does this audio of siren signal?",
            "options": ["Natural disaster", "Medical emergency", "EmergencyContext", "Fire emergency"],
            "answer": "EmergencyContext"
        },
        {
            "question": "During which situation would this audio of siren be activated?",
            "options": ["Law enforcement", "EmergencyContext", "Fire emergency", "Medical emergency"],
            "answer": "EmergencyContext"
        },
        {
            "question": "This audio of siren is used to alert people about what type of incident?",
            "options": ["Equipment malfunction", "EmergencyContext", "Fire emergency", "Medical emergency"],
            "answer": "EmergencyContext"
        }
    ]
    #判断地区
    emergency_third_question_templates = [
        {
            "question": "Which region's emergency service tradition does this audio of siren reflect?",
            "options": ["European", "Asian", "REGION", "American"],
            "answer": "REGION"
        },
        {
            "question": "What regional emergency response culture does this audio of siren represent?",
            "options": ["REGION", "Middle Eastern", "African", "Oceania"],
            "answer": "REGION"
        },
        {
            "question": "The emergency alarm in this audio of siren reflects the emergency service tradition of which region?",
            "options": ["Latin American", "REGION", "Southeast Asian", "Caribbean"],
            "answer": "REGION"
        }
    ]
    
    # Generate questions
    questions = []
    question_id = 1
    letters = ["A", "B", "C", "D"]
    answer_letter_counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    
    for alarm_file in regional_alarms_files:
        file_path = alarm_file["file"]
        country = alarm_file["country"]
        category = alarm_file["category"]
        audio_type = alarm_file["type"]
        region = get_region(country)
        emergency_tradition = get_emergency_tradition(country)
        emergency_context = get_emergency_context(category)
        
        # Choose appropriate question templates for emergency alarms
        first_question_template = random.choice(emergency_first_question_templates)
        second_question_template = random.choice(emergency_second_question_templates)
        third_question_template = random.choice(emergency_third_question_templates)
        question_templates = [first_question_template, second_question_template, third_question_template]
        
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
            
            # Replace EmergencyTradition placeholder
            if "EmergencyTradition" in options:
                options = [emergency_tradition if opt == "EmergencyTradition" else opt for opt in options]

            # Replace EmergencyContext placeholder
            if "EmergencyContext" in options:
                options = [emergency_context if opt == "EmergencyContext" else opt for opt in options]
            
            # Create the question
            # Determine correct answer value based on template definition
            if template["answer"] == "COUNTRY":
                correct_answer = country
            elif template["answer"] == "REGION":
                correct_answer = region
            elif template["answer"] == "EmergencyTradition":
                correct_answer = emergency_tradition
            elif template["answer"] == "EmergencyContext":
                correct_answer = emergency_context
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
                "audio_type": "RegionalAlarm",
                "question_type": "MCQ"
            }
            
            questions.append(question)
            question_id += 1
    
    # Save to JSON file
    output_file = "Regional_alarms_Questions.json"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully generated {len(questions)} questions for {len(regional_alarms_files)} regional alarms audio files.")
    print(f"Questions saved to: {output_file}")
    
    # Print summary
    print(f"\nQuestions generated by audio category:")
    category_counts = {}
    for q in questions:
        audio_file = q["Audio"].lower()
        if "firefighting" in audio_file:
            category = "firefighting"
        elif "police" in audio_file:
            category = "police"
        elif "ambulance" in audio_file:
            category = "ambulance"
        else:
            category = "other"
        category_counts[category] = category_counts.get(category, 0) + 1
    
    for category, count in sorted(category_counts.items()):
        print(f"  {category}: {count} questions")
    
    # Print answer distribution
    print(f"\nAnswer distribution:")
    for letter, count in sorted(answer_letter_counts.items()):
        print(f"  {letter}: {count} answers")

if __name__ == "__main__":
    generate_regional_alarms_questions()
