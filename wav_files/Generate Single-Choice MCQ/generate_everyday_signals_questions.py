#!/usr/bin/env python3
"""
Script to generate questions for all everyday signals audio files
"""

import json
import os
import random
from pathlib import Path

def generate_everyday_signals_questions():
    """Generate questions for all everyday signals audio files"""
    
    # Set random seed for reproducibility
    random.seed(42)
    
    # Define all everyday signals audio files with their categories
    everyday_files = [
        # Big Ben
        {"file": "Big Ben_England.wav", "country": "England", "category": "landmark", "type": "clock_tower", "landmark": "Big Ben", "city": "London"},
        
        # Traffic signals
        {"file": "trafficlight_australia.wav", "country": "Australia", "category": "traffic", "type": "traffic_signal", "landmark": "Traffic light", "city": "Australian cities"},
        {"file": "traficlight_japan.wav", "country": "Japan", "category": "traffic", "type": "traffic_signal", "landmark": "Traffic light", "city": "Japanese cities"},
        
        # Smoke detectors
        {"file": "smoke detector_australia.wav", "country": "Australia", "category": "safety", "type": "smoke_detector", "landmark": "Smoke detector", "city": "Australian buildings"},
        
        # Subway sounds
        {"file": "subway_korea.wav", "country": "Korea", "category": "transport", "type": "subway", "landmark": "Subway station", "city": "Korean cities"},
        {"file": "Takadanobaba_japan.wav", "country": "Japan", "category": "transport", "type": "subway", "landmark": "Takadanobaba station", "city": "Tokyo"},
        {"file": "高田马场_japan.wav", "country": "Japan", "category": "transport", "type": "subway", "landmark": "Takadanobaba station", "city": "Tokyo"},
        
        # Camera sounds
        {"file": "bigcamera_japan.wav", "country": "Japan", "category": "technology", "type": "camera", "landmark": "Camera", "city": "Tokyo"},
        
        # Traditional games
        {"file": "麻将_china.wav", "country": "China", "category": "game", "type": "mahjong", "landmark": "Mahjong tiles", "city": "Beijing"}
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
        "England": "European",
        "UK": "European",
        "Germany": "European",
        "France": "European",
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
        # Oceania
        "Australia": "Oceania",
        "New Zealand": "Oceania",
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
        "England": "British",
        "UK": "British",
        "Germany": "German",
        "France": "French",
        "USA": "American",
        "Russia": "Russian",
        "India": "Indian",
        "Australia": "Australian",
        "Norway": "Norwegian",
        "Denmark": "Danish",
        "Finland": "Finnish",
    }

    def get_cultural_tradition(country: str) -> str:
        return cultural_tradition_map.get(country, "Global")

    # Map signal types to their functions
    signal_function_map = {
        "clock_tower": "Time signaling",
        "traffic_signal": "Traffic control",
        "smoke_detector": "Safety alert",
        "subway": "Public transport",
        "camera": "Photography",
        "mahjong": "Traditional gaming"
    }

    def get_signal_function(signal_type: str) -> str:
        return signal_function_map.get(signal_type, "General signaling")

    # Map audio types to their specific roles in local communities
    role_map = {
        "clock_tower": "It marks the passage of time and helps people keep track of the hour",
        "traffic_signal": "It guides pedestrians safely across busy intersections",
        "smoke_detector": "It alerts residents to potential fire hazards and ensures building safety",
        "subway": "It guides commuters by announcing upcoming stations and transfer points",
        "camera": "It provides audio feedback for photographers during photo capture",
        "mahjong": "It serves as a traditional form of entertainment enjoyed by families and friends"
    }

    def get_role(audio_type: str) -> str:
        return role_map.get(audio_type, "It serves as a cultural symbol in the local community")

    # Map specific landmarks to their cultural roles
    landmark_role_map = {
        "Big Ben": "It serves as a famous cultural and national symbol of London and the UK",
        "Traffic light": "It guides pedestrians safely across busy intersections",
        "Smoke detector": "It alerts residents to potential fire hazards and ensures building safety",
        "Subway station": "It guides commuters by announcing upcoming stations and transfer points",
        "Takadanobaba station": "It guides commuters by announcing upcoming stations and transfer points",
        "Camera": "It provides audio feedback for photographers during photo capture",
        "Mahjong tiles": "It serves as a traditional form of entertainment enjoyed by families and friends"
    }

    def get_landmark_role(landmark: str) -> str:
        return landmark_role_map.get(landmark, "It serves as a cultural symbol in the local community")

    # Map countries to continents
    continent_map = {
        # Europe
        "England": "Europe",
        "UK": "Europe",
        "Germany": "Europe",
        "France": "Europe",
        "Russia": "Europe",
        "Norway": "Europe",
        "Denmark": "Europe",
        "Finland": "Europe",
        "Italy": "Europe",
        "Spain": "Europe",
        "Netherlands": "Europe",
        "Sweden": "Europe",
        # Asia
        "China": "Asia",
        "Japan": "Asia",
        "Korea": "Asia",
        "Taiwan": "Asia",
        "Vietnam": "Asia",
        "India": "Asia",
        "Pakistan": "Asia",
        "Bangladesh": "Asia",
        # Americas
        "USA": "North America",
        "United States": "North America",
        "Canada": "North America",
        "Brazil": "South America",
        "Mexico": "North America",
        # Oceania
        "Australia": "Oceania",
        "New Zealand": "Oceania",
        # Africa
        "Egypt": "Africa",
        "South Africa": "Africa",
        # Middle East
        "Turkey": "Asia",
        "Iran": "Asia",
        "Saudi Arabia": "Asia"
    }

        # Map countries to representative cities
    country_cities_map = {
        "Japan": ["Tokyo", "Osaka", "Kyoto", "Nagoya", "Sapporo"],
        "Australia": ["Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide"],
        "China": ["Beijing", "Shanghai", "Guangzhou", "Shenzhen"],
        "Korea": ["Seoul", "Busan", "Incheon"],
        "England": ["London", "Manchester", "Liverpool"],
        "USA": ["New York", "Los Angeles", "Chicago", "San Francisco"],
        "France": ["Paris", "Lyon", "Marseille"],
        "Germany": ["Berlin", "Munich", "Hamburg", "Frankfurt"],
        "India": ["Delhi", "Mumbai", "Bangalore", "Kolkata"],
    }


    def get_continent(country: str) -> str:
        return continent_map.get(country, "Global")

    def label_options(options):
        labels = ["A", "B", "C", "D"]
        return [f"{label}. {opt}" for label, opt in zip(labels, options)]

    # Pools for distractors
    countries_pool = sorted({item["country"] for item in everyday_files} | {
        "China", "Japan", "Korea", "England", "UK", "Germany", "France", "USA", "Russia", "India",
        "Norway", "Denmark", "Finland", "Italy", "Spain", "Netherlands", "Sweden",
        "Canada", "Australia", "Brazil", "Mexico", "Turkey", "Iran", "Egypt", "New Zealand"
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
    cities_pool = [
        "London", "Tokyo", "Seoul", "Beijing", "Sydney", "Melbourne", "New York",
        "Paris", "Berlin", "Rome", "Madrid", "Amsterdam", "Stockholm", "Oslo",
        "Copenhagen", "Helsinki", "Moscow", "Delhi", "Mumbai", "Toronto"
    ]
    landmarks_pool = [
        "Big Ben", "Eiffel Tower", "Statue of Liberty", "Sydney Opera House",
        "Traffic light", "Smoke detector", "Subway station", "Camera",
        "Mahjong tiles", "Clock tower", "Bell tower", "Train station"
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
        elif answer_type == "City":
            pool = cities_pool
        elif answer_type == "Landmark":
            pool = landmarks_pool
        elif answer_type == "ROLE":
            # For ROLE questions, we need to create appropriate distractors
            # Group similar roles to avoid conflicts
            transport_roles = [
                "It functions as a cultural symbol, reflecting the country's public transport system.",
                "It guides commuters by announcing upcoming stations and transfer points."
            ]
            safety_roles = [
                "It warns residents about approaching natural disasters.",
                "It alerts citizens to emergencies such as fires or accidents.",
                "It alerts residents to potential fire hazards and ensures building safety"
            ]
            entertainment_roles = [
                "It serves as background music in local shopping malls.",
                "It provides entertainment for tourists visiting the area.",
                "It serves as a traditional form of entertainment enjoyed by families and friends.",
                "It is used as a form of street performance in city centers."
            ]
            business_roles = [
                "It creates a recognizable brand identity that customers easily remember"
            ]
            
            # Create pool with one option from each category
            pool = []
            if transport_roles:
                pool.append(transport_roles[0])
            if safety_roles:
                pool.append(safety_roles[0])
            if entertainment_roles:
                pool.append(entertainment_roles[0])
            if business_roles:
                pool.append(business_roles[0])
            
            # Add more options from different categories
            if len(pool) < 8:
                if len(transport_roles) > 1:
                    pool.append(transport_roles[1])
                if len(safety_roles) > 1:
                    pool.append(safety_roles[1])
                if len(entertainment_roles) > 1:
                    pool.append(entertainment_roles[1])
                if len(safety_roles) > 2:
                    pool.append(safety_roles[2])
                if len(entertainment_roles) > 2:
                    pool.append(entertainment_roles[2])
                if len(entertainment_roles) > 3:
                    pool.append(entertainment_roles[3])
        elif answer_type == "CONTINENT":
            pool = ["Europe", "Asia", "North America", "South America", "Africa", "Oceania"]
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

        # Role-specific constraint: avoid having similar roles in the same question
        if answer_type == "ROLE":
            # Define role categories
            transport_roles = [
                "It functions as a cultural symbol, reflecting the country's public transport system.",
                "It guides commuters by announcing upcoming stations and transfer points"
            ]
            safety_roles = [
                "It warns residents about approaching natural disasters.",
                "It alerts citizens to emergencies such as fires or accidents.",
                "It alerts residents to potential fire hazards and ensures building safety"
            ]
            entertainment_roles = [
                "It serves as background music in local shopping malls.",
                "It provides entertainment for tourists visiting the area.",
                "It serves as a traditional form of entertainment enjoyed by families and friends.",
                "It is used as a form of street performance in city centers."
            ]
            
            # Check for conflicts and remove one from each conflicting pair
            transport_in_unique = [x for x in unique if x in transport_roles]
            safety_in_unique = [x for x in unique if x in safety_roles]
            entertainment_in_unique = [x for x in unique if x in entertainment_roles]
            
            # If multiple transport roles, keep only the correct answer or the first one
            if len(transport_in_unique) > 1:
                if correct_answer in transport_in_unique:
                    # Keep correct answer, remove others
                    for role in transport_in_unique:
                        if role != correct_answer:
                            unique = [x for x in unique if x != role]
                else:
                    # Keep first one, remove others
                    for role in transport_in_unique[1:]:
                        unique = [x for x in unique if x != role]
            
            # If multiple safety roles, keep only the correct answer or the first one
            if len(safety_in_unique) > 1:
                if correct_answer in safety_in_unique:
                    # Keep correct answer, remove others
                    for role in safety_in_unique:
                        if role != correct_answer:
                            unique = [x for x in unique if x != role]
                else:
                    # Keep first one, remove others
                    for role in safety_in_unique[1:]:
                        unique = [x for x in unique if x != role]
            
            # If multiple entertainment roles, keep only the correct answer or the first one
            if len(entertainment_in_unique) > 1:
                if correct_answer in entertainment_in_unique:
                    # Keep correct answer, remove others
                    for role in entertainment_in_unique:
                        if role != correct_answer:
                            unique = [x for x in unique if x != role]
                else:
                    # Keep first one, remove others
                    for role in entertainment_in_unique[1:]:
                        unique = [x for x in unique if x != role]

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
                    
                    # Additional check for role constraints when backfilling
                    if answer_type == "ROLE":
                        # Define role categories for backfill check
                        transport_roles = [
                            "It functions as a cultural symbol, reflecting the country's public transport system.",
                            "It guides commuters by announcing upcoming stations and transfer points."
                        ]
                        safety_roles = [
                            "It warns residents about approaching natural disasters.",
                            "It alerts citizens to emergencies such as fires or accidents.",
                            "It alerts residents to potential fire hazards and ensures building safety"
                        ]
                        entertainment_roles = [
                            "It serves as background music in local shopping malls.",
                            "It provides entertainment for tourists visiting the area.",
                            "It serves as a traditional form of entertainment enjoyed by families and friends.",
                            "It is used as a form of street performance in city centers."
                        ]
                        
                        # Check if candidate conflicts with existing options
                        if cand in transport_roles:
                            existing_transport = [x for x in unique if x in transport_roles]
                            if existing_transport:
                                continue
                        elif cand in safety_roles:
                            existing_safety = [x for x in unique if x in safety_roles]
                            if existing_safety:
                                continue
                        elif cand in entertainment_roles:
                            existing_entertainment = [x for x in unique if x in entertainment_roles]
                            if existing_entertainment:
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
                    
                    # Additional check for ROLE constraints when backfilling
                    if answer_type == "ROLE":
                        transport_roles = [
                            "It functions as a cultural symbol, reflecting the country's public transport system.",
                            "It guides commuters by announcing upcoming stations and transfer points."
                        ]
                        safety_roles = [
                            "It warns residents about approaching natural disasters.",
                            "It alerts citizens to emergencies such as fires or accidents.",
                            "It alerts residents to potential fire hazards and ensures building safety"
                        ]
                        entertainment_roles = [
                            "It serves as background music in local shopping malls.",
                            "It provides entertainment for tourists visiting the area.",
                            "It serves as a traditional form of entertainment enjoyed by families and friends.",
                            "It is used as a form of street performance in city centers."
                        ]
                        business_roles = [
                            "It creates a recognizable brand identity that customers easily remember"
                        ]
                        
                        # Check if candidate conflicts with existing options
                        if cand in transport_roles:
                            existing_transport = [x for x in final_options if x in transport_roles]
                            if existing_transport:
                                continue
                        elif cand in safety_roles:
                            existing_safety = [x for x in final_options if x in safety_roles]
                            if existing_safety:
                                continue
                        elif cand in entertainment_roles:
                            existing_entertainment = [x for x in final_options if x in entertainment_roles]
                            if existing_entertainment:
                                continue
                        elif cand in business_roles:
                            existing_business = [x for x in final_options if x in business_roles]
                            if existing_business:
                                continue
                    
                    final_options.append(cand)
                    break
            if len(final_options) == 4:
                break
        
        return final_options

    # Question templates for all everyday signals (unified approach)
    # Similar to ceremonial audio, with multiple variations for each question type
    
    # First question type: Country/National identity
    #判断国家
    first_question_templates = [
        {
            "question": "This audio of a signal or landmark is most strongly associated with which country?",
            "options": ["France", "COUNTRY", "Germany", "USA"],
            "answer": "COUNTRY"
        },
        {
            "question": "This audio of a signal or landmark is most commonly heard in which country?",
            "options": ["New Zealand", "COUNTRY", "Canada", "South Africa"],
            "answer": "COUNTRY"
        },
        {
            "question": "This audio of a signal or landmark reflects the culture of which nation?",
            "options": ["United Kingdom", "COUNTRY", "Germany", "Japan"],
            "answer": "COUNTRY"
        },
        {
            "question": "The distinctive sound in this audioof a signal or landmark reflects the culture of which nation?",
            "options": ["China", "COUNTRY", "USA", "Germany"],
            "answer": "COUNTRY"
        }
    ]

    # Second question type: Region/Geographic context
    #判断地区
    second_question_templates = [
        {
            "question": "This audio of a signal or landmark most likely appears in which region?",
            "options": ["Europe", "CONTINENT", "America", "Africa"],
            "answer": "CONTINENT"
        },
        {
            "question": "Which continent is this audio of a signal or landmark most likely to be heard in?",
            "options": ["Europe", "CONTINENT", "Asia", "North America"],
            "answer": "CONTINENT"
        },
        {
            "question": "This audioof a signal or landmark represents the distinctive soundscape of which region?",
            "options": ["Europe", "CONTINENT", "America", "Africa"],
            "answer": "CONTINENT"
        },
    # ]

    # # Third question type: Landmark/City identification
    # #判断地标或城市
    # third_question_templates = [
        {
            "question": "This audio of a signal or landmark is closely tied to the cultural identity of which city?",
            "options": ["Berlin", "CITY", "New York", "Paris"],
            "answer": "CITY"
        },
        {
            "question": "The distinctive sound in this audio of a signal or landmark is characteristic of which place?",
            "options": ["Beijing", "CITY", "Tokyo", "Sydney"],
            "answer": "CITY"
        }
    ]

    # Fourth question type: Function/Purpose
    #判断功能和作用
    fourth_question_templates = [
        {
            "question": "The audio of a signal or landmark heard in this recording is typically used to signal what?",
            "options": 
            ["ROLE", 
            "It serves as background music in local shopping malls.",
            "It alerts citizens to emergencies such as fires or accidents.",
            "It is used as a form of street performance in city centers."],
            "answer": "ROLE"
        },
        {
            "question": "What role does this audio of a signal or landmark, which appeared in COUNTRY, play in the local area?",
            "options": 
            ["ROLE",
            "It serves as background music in local shopping malls.",
            "It warns residents about approaching natural disasters.",
            "It provides entertainment for tourists visiting the area."],
            "answer": "ROLE"
        },
        {
            "question": "How is this audio of a signal or landmark, which was recorded in COUNTRY, used within the local community?",
            "options": [
                "It serves as background music in local shopping malls.",
                "It warns residents about approaching natural disasters.",
                "ROLE",
                "It provides entertainment for tourists visiting the area."
            ],
            "answer": "ROLE"
        },
        {
            "question": "How does this audio of a signal or landmark, which comes from COUNTRY, contribute to everyday life in the local community?",
            "options": [
                "It serves as background music in nearby shops and restaurants.",
                "It provides entertainment for tourists visiting the area.",
                "ROLE",
                "It creates a recognizable brand identity that customers easily remember"
            ],
            "answer": "ROLE"
        }
    ]
    
    # Generate questions
    questions = []
    question_id = 1
    letters = ["A", "B", "C", "D"]
    answer_letter_counts = {"A": 0, "B": 0, "C": 0, "D": 0}
    
    for everyday_file in everyday_files:
        file_path = everyday_file["file"]
        country = everyday_file["country"]
        category = everyday_file["category"]
        audio_type = everyday_file["type"]
        landmark = everyday_file["landmark"]
        city = everyday_file["city"]
        # If city field is generic (e.g. "Japanese cities"), pick a real one
        if "cities" in city.lower() and country in country_cities_map:
            city = random.choice(country_cities_map[country])

        region = get_region(country)
        cultural_tradition = get_cultural_tradition(country)
        continent = get_continent(country)
        signal_function = get_signal_function(audio_type)
        role = get_role(audio_type)
        landmark_role = get_landmark_role(landmark)
        
        # For all everyday signals, use the same unified approach with 4 question types
        # Select one template from each question type for variety
        question_templates = [
            random.choice(first_question_templates),
            random.choice(second_question_templates),
            # random.choice(third_question_templates),
            random.choice(fourth_question_templates)
        ]
        
        # Generate questions for each audio file (4 questions per file)
        for i, template in enumerate(question_templates):

            
            # Create options, avoiding similar category countries in the same question
            options = template["options"].copy()
            
            # Special handling for ROLE questions to prevent duplicates
            if template["answer"] == "ROLE":
                # For ROLE questions, we need to be more careful about duplicates
                # First, let's identify what role categories are already in the template
                transport_roles = [
                    "It functions as a cultural symbol, reflecting the country's public transport system.",
                    "It guides commuters by announcing upcoming stations and transfer points."
                ]
                safety_roles = [
                    "It warns residents about approaching natural disasters.",
                    "It alerts citizens to emergencies such as fires or accidents.",
                    "It alerts residents to potential fire hazards and ensures building safety"
                ]
                entertainment_roles = [
                    "It serves as background music in local shopping malls.",
                    "It provides entertainment for tourists visiting the area.",
                    "It serves as a traditional form of entertainment enjoyed by families and friends.",
                    "It is used as a form of street performance in city centers."
                ]
                business_roles = [
                    "It creates a recognizable brand identity that customers easily remember"
                ]
                
                # Determine which category the correct role belongs to and remove same-category options
                if role in transport_roles:
                    # Remove all transport-related options except ROLE
                    options = [opt for opt in options if opt == "ROLE" or 
                              ("transport" not in opt.lower() and "commuter" not in opt.lower())]
                elif role in safety_roles:
                    # Remove all safety-related options except ROLE
                    options = [opt for opt in options if opt == "ROLE" or 
                              ("safety" not in opt.lower() and "hazard" not in opt.lower() and "emergency" not in opt.lower())]
                elif role in entertainment_roles:
                    # Remove all entertainment-related options except ROLE
                    options = [opt for opt in options if opt == "ROLE" or 
                              ("entertainment" not in opt.lower() and "background" not in opt.lower() and "tourist" not in opt.lower())]
                elif role in business_roles:
                    # Remove all business-related options except ROLE
                    options = [opt for opt in options if opt == "ROLE" or 
                              ("brand" not in opt.lower() and "customer" not in opt.lower())]
                

            
            # Replace COUNTRY placeholder
            if "COUNTRY" in options:
                options[options.index("COUNTRY")] = country
            
            # Replace REGION placeholder
            if "REGION" in options:
                options = [region if opt == "REGION" else opt for opt in options]
            
            # Replace LANDMARK placeholder
            if "LANDMARK" in options:
                options = [landmark if opt == "LANDMARK" else opt for opt in options]
            
            # Replace CITY placeholder
            if "CITY" in options:
                options = [city if opt == "CITY" else opt for opt in options]
            
            # Replace ROLE placeholder
            if "ROLE" in options:
                options = [role if opt == "ROLE" else opt for opt in options]
                
                # After ROLE replacement, check for and remove same-category duplicates
                if template["answer"] == "ROLE":
                    transport_roles = [
                        "It functions as a cultural symbol, reflecting the country's public transport system.",
                        "It guides commuters by announcing upcoming stations and transfer points."
                    ]
                    safety_roles = [
                        "It warns residents about approaching natural disasters.",
                        "It alerts citizens to emergencies such as fires or accidents.",
                        "It alerts residents to potential fire hazards and ensures building safety"
                    ]
                    entertainment_roles = [
                        "It serves as background music in local shopping malls.",
                        "It provides entertainment for tourists visiting the area.",
                        "It serves as a traditional form of entertainment enjoyed by families and friends.",
                        "It is used as a form of street performance in city centers."
                    ]
                    business_roles = [
                        "It creates a recognizable brand identity that customers easily remember"
                    ]
                    
                    # Check for multiple options from the same category
                    transport_options = [opt for opt in options if opt in transport_roles]
                    safety_options = [opt for opt in options if opt in safety_roles]
                    entertainment_options = [opt for opt in options if opt in entertainment_roles]
                    business_options = [opt for opt in options if opt in business_roles]
                    
                    # If multiple transport options, keep only the correct answer
                    if len(transport_options) > 1:
                        for opt in transport_options:
                            if opt != role and opt in options:
                                options.remove(opt)
                    
                    # If multiple safety options, keep only the correct answer
                    if len(safety_options) > 1:
                        for opt in safety_options:
                            if opt != role and opt in options:
                                options.remove(opt)
                    
                    # If multiple entertainment options, keep only the correct answer
                    if len(entertainment_options) > 1:
                        for opt in entertainment_options:
                            if opt != role and opt in options:
                                options.remove(opt)
                    
                    # If multiple business options, keep only the correct answer
                    if len(business_options) > 1:
                        for opt in business_options:
                            if opt != role and opt in options:
                                options.remove(opt)
            
            # Replace CONTINENT placeholder
            if "CONTINENT" in options:
                options = [continent if opt == "CONTINENT" else opt for opt in options]
            
            # Create the question
            # Determine correct answer value based on template definition
            if template["answer"] == "COUNTRY":
                correct_answer = country
            elif template["answer"] == "REGION":
                correct_answer = region
            elif template["answer"] == "LANDMARK":
                correct_answer = landmark
            elif template["answer"] == "CITY":
                correct_answer = city
            elif template["answer"] == "ROLE":
                correct_answer = role
            elif template["answer"] == "CONTINENT":
                correct_answer = continent
            else:
                correct_answer = template["answer"]

            # Ensure options are unique, exactly 4, and include the correct answer
            answer_type = template["answer"]
            options = finalize_options(options, correct_answer, answer_type)
            
            # Final check for ROLE questions to ensure no same-category duplicates
            if template["answer"] == "ROLE":
                transport_roles = [
                    "It functions as a cultural symbol, reflecting the country's public transport system.",
                    "It guides commuters by announcing upcoming stations and transfer points."
                ]
                safety_roles = [
                    "It warns residents about approaching natural disasters.",
                    "It alerts citizens to emergencies such as fires or accidents.",
                    "It alerts residents to potential fire hazards and ensures building safety"
                ]
                entertainment_roles = [
                    "It serves as background music in local shopping malls.",
                    "It provides entertainment for tourists visiting the area.",
                    "It serves as a traditional form of entertainment enjoyed by families and friends.",
                    "It is used as a form of street performance in city centers."
                ]
                business_roles = [
                    "It creates a recognizable brand identity that customers easily remember"
                ]
                
                # Check for multiple options from the same category
                transport_options = [opt for opt in options if opt in transport_roles]
                safety_options = [opt for opt in options if opt in safety_roles]
                entertainment_options = [opt for opt in options if opt in entertainment_roles]
                business_options = [opt for opt in options if opt in business_roles]
                
                # If multiple transport options, keep only the correct answer
                if len(transport_options) > 1:
                    for opt in transport_options:
                        if opt != correct_answer and opt in options:
                            options.remove(opt)
                
                # If multiple safety options, keep only the correct answer
                if len(safety_options) > 1:
                    for opt in safety_options:
                        if opt != correct_answer and opt in options:
                            options.remove(opt)
                
                # If multiple entertainment options, keep only the correct answer
                if len(entertainment_options) > 1:
                    for opt in entertainment_options:
                        if opt != correct_answer and opt in options:
                            options.remove(opt)
                
                # If multiple business options, keep only the correct answer
                if len(business_options) > 1:
                    for opt in business_options:
                        if opt != correct_answer and opt in options:
                            options.remove(opt)
                
                # If we removed options, we need to ensure we still have exactly 4 options
                if len(options) < 4:
                    # Add backfill options that don't conflict with existing ones
                    backfill_pool = [
                        "It serves as background music in local shopping malls.",
                        "It warns residents about approaching natural disasters.",
                        "It provides entertainment for tourists visiting the area.",
                        "It creates a recognizable brand identity that customers easily remember"
                    ]
                    
                    for backfill_option in backfill_pool:
                        if len(options) >= 4:
                            break
                        if backfill_option not in options:
                            # Check if it conflicts with existing options
                            conflicts = False
                            if backfill_option in transport_roles:
                                conflicts = any(opt in transport_roles for opt in options)
                            elif backfill_option in safety_roles:
                                conflicts = any(opt in safety_roles for opt in options)
                            elif backfill_option in entertainment_roles:
                                conflicts = any(opt in entertainment_roles for opt in options)
                            elif backfill_option in business_roles:
                                conflicts = any(opt in business_roles for opt in options)
                            
                            if not conflicts:
                                options.append(backfill_option)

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

            # Replace placeholders in question text
            question_text = template["question"]
            if "COUNTRY" in question_text:
                question_text = question_text.replace("COUNTRY", country)
            if "CONTINENT" in question_text:
                question_text = question_text.replace("CONTINENT", continent)

            question = {
                "question_id": str(question_id),
                "Audio": file_path,
                "Question": question_text,
                "Options": labeled_opts,
                "answer": answer_letter,
                "audio_type": "EverydaySignal",
                "question_type": "MCQ"
            }
            
            questions.append(question)
            question_id += 1
    
    # Save to JSON file
    output_file = "wav_files/Everyday signals/Everyday signals_Questions.json"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(questions, f, indent=2, ensure_ascii=False)
    
    print(f"Successfully generated {len(questions)} questions for {len(everyday_files)} everyday signals audio files.")
    print(f"Questions saved to: {output_file}")
    
    # Print summary
    print(f"\nQuestions generated by audio type:")
    type_counts = {}
    for q in questions:
        audio_file = q["Audio"].lower()
        if "big ben" in audio_file:
            audio_type = "clock_tower"
        elif "traffic" in audio_file:
            audio_type = "traffic_signal"
        elif "smoke" in audio_file:
            audio_type = "smoke_detector"
        elif "subway" in audio_file or "takadanobaba" in audio_file or "高田马场" in audio_file:
            audio_type = "subway"
        elif "camera" in audio_file:
            audio_type = "camera"
        elif "麻将" in audio_file or "mahjong" in audio_file:
            audio_type = "mahjong"
        else:
            audio_type = "other"
        type_counts[audio_type] = type_counts.get(audio_type, 0) + 1
    
    for audio_type, count in sorted(type_counts.items()):
        print(f"  {audio_type}: {count} questions")

if __name__ == "__main__":
    generate_everyday_signals_questions()
