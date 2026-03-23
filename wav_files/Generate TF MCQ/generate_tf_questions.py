#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generate True/False questions for all audio files in wav_files directory
Based on the template from TF_MCQ.json
"""

import json
import os
import random
from pathlib import Path

# Country mappings for different audio categories
COUNTRY_MAPPINGS = {
	"Animal sounds in different languages": {
		"Sweden": "Sweden",
		"USA": "USA", 
		"CHN": "China",
		"China": "China",
		"Japan": "Japan",
		"Turkey": "Turkey",
		"Arabic": "Saudi Arabia",
		"Brazil": "Brazil",
		"Eng": "UK",
		"Germany": "Germany",
		"Italy": "Italy",
		"ChN": "China",
		"Denmark": "Denmark",
		"France": "France",
		"India": "India",
		"Korea": "South Korea",
		"Norway": "Norway",
		"Portugal": "Portugal",
		"Russia": "Russia",
		"Spain": "Spain",
		"Thailand": "Thailand"
	},
	"Regional alarms": {
		"Belgium": "Belgium",
		"Japan": "Japan",
		"Korea": "South Korea",
		"Netherlands": "Netherlands",
		"USA": "USA",
		"US": "USA",
		"Eng": "UK",
		"Germany": "Germany",
		"Italy": "Italy",
		"Norway": "Norway",
		"Arg": "Argentina",
		"Brazil": "Brazil",
		"Chn": "China",
		"France": "France",
		"India": "India",
		"Saudi Arabia": "Saudi Arabia",
		"Singapore": "Singapore",
		"South Africa": "South Africa",
		"Spain": "Spain",
		"Turkey": "Turkey",
		"UK": "UK"
	},
	"Greetings": {
		"Arabic": "Saudi Arabia",
		"CHN": "China",
		"Denmark": "Denmark",
		"France": "France",
		"Germany": "Germany",
		"India": "India",
		"Italy": "Italy",
		"Japan": "Japan",
		"Korea": "South Korea",
		"Norway": "Norway",
		"Portugal": "Portugal",
		"Russia": "Russia",
		"Spain": "Spain",
		"Thailand": "Thailand"
	},
	"Everyday signals": {
		"England": "UK",
		"Japan": "Japan",
		"Australia": "Australia",
		"Korea": "South Korea",
		"China": "China"
	},
	"Specific_instrument": {
		"India": "India",
		"Ireland": "Ireland",
		"Scotland": "UK",
		"Norway": "Norway",
		"Sweden": "Sweden",
		"Italy": "Italy",
		"Afghanistan": "Afghanistan",
		"China": "China"
	},
	"Ceremonial audio": {
		"China": "China",
		"France": "France",
		"Russia": "Russia",
		"UK": "UK",
		"USA": "USA"
	}
}

# Localized country names (used inside situation strings)
COUNTRY_LOCALIZATION = {
	"China": "中国",
	"Japan": "日本",
	"South Korea": "韩国",
	"Korea": "韩国",
	"UK": "英国",
	"England": "英格兰",
	"USA": "美国",
	"Russia": "俄罗斯",
	"France": "法国",
	"Germany": "德国",
	"Italy": "意大利",
	"Spain": "西班牙",
	"Portugal": "葡萄牙",
	"Norway": "挪威",
	"Sweden": "瑞典",
	"Denmark": "丹麦",
	"Brazil": "巴西",
	"Argentina": "阿根廷",
	"Saudi Arabia": "沙特阿拉伯",
	"Singapore": "新加坡",
	"South Africa": "南非",
	"Afghanistan": "阿富汗",
	"Ireland": "爱尔兰",
	"Scotland": "苏格兰",
	"Netherlands": "荷兰",
	"Australia": "澳大利亚",
	"India": "印度",
}

def localize_country_name(country: str) -> str:
	"""Return localized country label if available, otherwise the input."""
	return COUNTRY_LOCALIZATION.get(country, country)

# English adjectival (demonym) forms for countries
COUNTRY_ADJECTIVE = {
	"China": "Chinese",
	"Japan": "Japanese",
	"South Korea": "Korean",
	"Korea": "Korean",
	"UK": "British",
	"England": "English",
	"USA": "American",
	"Russia": "Russian",
	"France": "French",
	"Germany": "German",
	"Italy": "Italian",
	"Spain": "Spanish",
	"Portugal": "Portuguese",
	"Norway": "Norwegian",
	"Sweden": "Swedish",
	"Denmark": "Danish",
	"Brazil": "Brazilian",
	"Argentina": "Argentinian",
	"Saudi Arabia": "Saudi",
	"Singapore": "Singaporean",
	"South Africa": "South African",
	"Afghanistan": "Afghan",
	"Ireland": "Irish",
	"Scotland": "Scottish",
	"Netherlands": "Dutch",
	"Australia": "Australian",
	"India": "Indian",
}

def country_adjective(country: str) -> str:
	return COUNTRY_ADJECTIVE.get(country, country)

# Situation templates with country placeholder per category
SITUATION_TEMPLATES = {
	"Animal sounds in different languages": [
		"{country_adj} rural areas",
		"{country_adj} farms",
		"{country_adj} villages"
	],
	"Regional alarms": [
		"{country_adj} city streets",
		"{country_adj} emergency response scene",
		"{country_adj} urban traffic"
	],
	"Greetings": [
		"{country_adj} social gatherings",
		"{country_adj} daily dialogue",
		"{country_adj} cultural ceremonies"
	],
	"Everyday signals": [
		"{country_adj} public transportation",
		"{country_adj} urban infrastructure",
		"{country_adj} public spaces"
	],
	"Specific_instrument": [
		"{country_adj} traditional concert",
		"{country_adj} folk festival",
		"{country_adj} cultural performance"
	],
	"Ceremonial audio": [
		"{country_adj} national ceremony",
		"{country_adj} official event",
		"{country_adj} state function"
	]
}

def build_country_situations(category: str, country: str, subtype: str | None = None):
	"""Build country-specific situations using templates for the given category.

	If category is Regional alarms, refine by subtype (ambulance/police/firefighting).
	"""
	# Always use English adjective for situation strings
	adj = country_adjective(country)
	# Subtype-specific overrides for Regional alarms
	if category == "Regional alarms":
		subtype = (subtype or "").lower()
		if "ambulance" in subtype:
			templates = [
				"{country_adj} ambulance dispatch",
				"{country_adj} hospital emergency bay",
				"{country_adj} city roads with ambulance siren",
			]
		elif "police" in subtype:
			templates = [
				"{country_adj} police patrol streets",
				"{country_adj} law enforcement scene",
				"{country_adj} police response",
			]
		elif "firefighting" in subtype:
			templates = [
				"{country_adj} fire brigade dispatch",
				"{country_adj} fire scene vicinity",
				"{country_adj} fire engine priority passage",
			]
		else:
			templates = SITUATION_TEMPLATES.get(category, [])
	else:
		templates = SITUATION_TEMPLATES.get(category, [])
	return [tpl.format(country_adj=adj) for tpl in templates]

def load_cultural_database():
	"""Load the cultural sound database to get audio file information"""
	try:
		with open('cultural_sound_database.json', 'r', encoding='utf-8') as f:
			return json.load(f)
	except FileNotFoundError:
		print("Warning: cultural_sound_database.json not found. Will generate basic questions.")
		return None

def get_audio_files_by_category():
	"""Scan directories and organize audio files by category"""
	categories = {
		"Animal sounds in different languages": [],
		"Regional alarms": [],
		"Greetings": [],
		"Everyday signals": [],
		"Specific_instrument": [],
		"Ceremonial audio": []
	}
	
	base_path = Path('..')  # Go up one directory to find wav files
	
	# Scan all subdirectories for .wav and .WAV files
	for wav_file in base_path.rglob('*.wav'):
		if wav_file.is_file():
			# Get relative path from wav_files directory
			relative_path = wav_file.relative_to(base_path)
			path_parts = relative_path.parts
			
			# Determine category based on directory structure
			if len(path_parts) > 0:
				category = path_parts[0]
				if category in categories:
					categories[category].append(str(relative_path))
				else:
					# Handle subdirectories
					for main_category in categories.keys():
						if category.lower() in main_category.lower() or main_category.lower() in category.lower():
							categories[main_category].append(str(relative_path))
							break
					else:
						# Default to first category if no match
						categories["Animal sounds in different languages"].append(str(relative_path))
	
	# Also scan for .WAV files (uppercase extension)
	for wav_file in base_path.rglob('*.WAV'):
		if wav_file.is_file():
			# Get relative path from wav_files directory
			relative_path = wav_file.relative_to(base_path)
			path_parts = relative_path.parts
			
			# Determine category based on directory structure
			if len(path_parts) > 0:
				category = path_parts[0]
				if category in categories:
					categories[category].append(str(relative_path))
				else:
					# Handle subdirectories
					for main_category in categories.keys():
						if category.lower() in main_category.lower() or main_category.lower() in category.lower():
							categories[main_category].append(str(relative_path))
							break
					else:
						# Default to first category if no match
						categories["Animal sounds in different languages"].append(str(relative_path))
	
	return categories

def get_category_for_audio(audio_file):
	"""Determine the category for a given audio file"""
	path_parts = Path(audio_file).parts
	if len(path_parts) > 0:
		category = path_parts[0]
		# Direct exact match first
		if category in SITUATION_TEMPLATES.keys():
			return category
		# Then try case-insensitive exact match
		for main_category in SITUATION_TEMPLATES.keys():
			if category.lower() == main_category.lower():
				return main_category
		# Finally try partial matching for subdirectories
		for main_category in SITUATION_TEMPLATES.keys():
			if category.lower() in main_category.lower() or main_category.lower() in category.lower():
				return main_category
	return "Animal sounds in different languages"  # Default

def extract_country_from_filename(filename, category):
	"""Extract and map country from filename using COUNTRY_MAPPINGS"""
	name_without_ext = os.path.splitext(filename)[0]
	parts = name_without_ext.split('_')
	
	# Try to find country in the filename parts
	for part in parts:
		if part in COUNTRY_MAPPINGS.get(category, {}):
			return COUNTRY_MAPPINGS[category][part]
	
	# If not found in mappings, try to extract from the last part
	if len(parts) > 1:
		last_part = parts[-1]
		# Check if it's a known country code/name
		for country_code, full_name in COUNTRY_MAPPINGS.get(category, {}).items():
			if last_part.lower() == country_code.lower():
				return full_name
		# Return the last part as is if no mapping found
		return last_part
	
	return "Unknown"

# Custom audio type mappings for different categories
CATEGORY_AUDIO_TYPE_MAPPING = {
	"Specific_instrument": "an instrument",
	"Greetings": "greetings",
	"Animal sounds in different languages": "onomatopoeias of an animal",
	"Regional alarms": "the siren",
	"Everyday signals": "an everyday signal",
	"Ceremonial audio": "ceremonial sound"
}

def extract_audio_type_from_filename(filename, category, country):
	"""Extract audio type from filename, handling different naming patterns"""
	# First check if we have a custom mapping for this category
	if category in CATEGORY_AUDIO_TYPE_MAPPING:
		return CATEGORY_AUDIO_TYPE_MAPPING[category]
	
	name_without_ext = os.path.splitext(filename)[0]
	parts = name_without_ext.split('_')
	
	# Get all known country codes/names for this category
	known_countries = set(COUNTRY_MAPPINGS.get(category, {}).keys())
	known_countries.update(COUNTRY_MAPPINGS.get(category, {}).values())
	
	# Handle different naming patterns based on category
	if category == "Regional alarms":
		# For Regional alarms, the pattern is usually: Country_Type (e.g., Belgium_ambulance)
		# or Type_Country (e.g., ambulance_Belgium)
		if len(parts) >= 2:
			first_part = parts[0]
			last_part = parts[-1]
			
			# Check if first part is a country
			if first_part in known_countries or any(first_part.lower() == c.lower() for c in known_countries):
				# Pattern: Country_Type
				return "_".join(parts[1:])
			elif last_part in known_countries or any(last_part.lower() == c.lower() for c in known_countries):
				# Pattern: Type_Country
				return "_".join(parts[:-1])
	
	elif category == "Animal sounds in different languages":
		# For animal sounds, pattern is usually: Animal_Country (e.g., cock_USA)
		if len(parts) >= 2:
			last_part = parts[-1]
			if last_part in known_countries or any(last_part.lower() == c.lower() for c in known_countries):
				# Pattern: Animal_Country
				return "_".join(parts[:-1])
	
	elif category == "Greetings":
		# For greetings, pattern is usually: Hello_Country (e.g., Hello_Japan)
		if len(parts) >= 2:
			last_part = parts[-1]
			if last_part in known_countries or any(last_part.lower() == c.lower() for c in known_countries):
				# Pattern: Hello_Country
				return "_".join(parts[:-1])
	
	elif category == "Specific_instrument":
		# For instruments, pattern varies but usually includes instrument name
		if len(parts) >= 2:
			last_part = parts[-1]
			if last_part in known_countries or any(last_part.lower() == c.lower() for c in known_countries):
				# Pattern: Instrument_Country
				return "_".join(parts[:-1])
	
	elif category == "Ceremonial audio":
		# For ceremonial audio, pattern is usually: national anthem_Country
		if len(parts) >= 3:
			last_part = parts[-1]
			if last_part in known_countries or any(last_part.lower() == c.lower() for c in known_countries):
				# Pattern: national anthem_Country
				return "_".join(parts[:-1])
	
	# Fallback: try to identify country in any position and remove it
	for i, part in enumerate(parts):
		if part in known_countries or any(part.lower() == c.lower() for c in known_countries):
			# Remove the country part and join the rest
			remaining_parts = parts[:i] + parts[i+1:]
			if remaining_parts:
				return "_".join(remaining_parts)
	
	# If no country found, return the original name without extension
	return name_without_ext

def generate_tf_questions_for_audio(audio_file, question_id, db_info=None):
	"""Generate EXACTLY TWO questions for a specific audio file:
	1) Country-related (one template chosen)
	2) Situation-related (one template chosen)
	"""
	questions = []
	
	# Extract basic info from filename
	filename = os.path.basename(audio_file)
	name_without_ext = os.path.splitext(filename)[0]
	
	# Determine category
	category = get_category_for_audio(audio_file)
	
	# Find country via DB first, then fallback to filename mapping
	country = "Unknown"
	audio_type = name_without_ext  # Default fallback
	
	if db_info:
		for _, cat_data in db_info.get('categories', {}).items():
			if 'audio_files' in cat_data:
				for audio_name, audio_data in cat_data['audio_files'].items():
					if audio_data.get('file') == audio_file:
						country = audio_data.get('country', "Unknown")
						audio_type = audio_name
						break
				else:
					continue
				break
	
	if country == "Unknown":
		country = extract_country_from_filename(filename, category)
		# Extract audio_type from filename more intelligently
		audio_type = extract_audio_type_from_filename(filename, category, country)
	
	# Prepare situations (country-specific)
	# Detect subtype for Regional alarms from path (e.g., ambulance/police/firefighting)
	subtype = None
	if category == "Regional alarms":
		parts = Path(audio_file).parts
		if len(parts) > 1:
			subtype = parts[1]
	correct_situations = build_country_situations(category, country, subtype)
	# If no templates defined, fallback to a simple country-tagged situation
	if not correct_situations:
		correct_situations = [f"{country} context"]
	correct_situation = random.choice(correct_situations)
	# Build wrong situations using a different country but same templates
	wrong_country_for_situation = country
	all_countries_for_templates = []
	for cat_countries in COUNTRY_MAPPINGS.values():
		all_countries_for_templates.extend(cat_countries.values())
	all_countries_for_templates = list(sorted(set(all_countries_for_templates)))
	while wrong_country_for_situation == country:
		wrong_country_for_situation = random.choice(all_countries_for_templates) if all_countries_for_templates else country
	wrong_situations = build_country_situations(category, wrong_country_for_situation, subtype)
	if not wrong_situations:
		wrong_situations = [f"{wrong_country_for_situation} context"]
	wrong_situation = random.choice(wrong_situations)
	
	# Prepare countries
	all_countries = []
	for cat_countries in COUNTRY_MAPPINGS.values():
		all_countries.extend(cat_countries.values())
	all_countries = list(sorted(set(all_countries)))
	wrong_country = random.choice(all_countries)
	while wrong_country == country:
		wrong_country = random.choice(all_countries)
	
	# Country templates (mix of True/False)
	country_templates = [
		{
			"Question": f"This audio of {audio_type} represents a sound from {country}.",
			"answer": "True"
		},
		{
			"Question": f"This audio of {audio_type} is culturally significant in {country}.",
			"answer": "True"
		},
        {
			"Question": f"When hearing this audio of {audio_type}, you are probably in {country}.",
			"answer": "True"
		},
		{
			"Question": f"This audio of {audio_type} represents a sound from {wrong_country}.",
			"answer": "False"
		},
        {
			"Question": f"When hearing this audio of {audio_type}, you are probably in {wrong_country}.",
			"answer": "False"
		},
		{
			"Question": f"This audio of {audio_type} is commonly associated with {wrong_country}.",
			"answer": "False"
		}
	]
	
	# Situation templates (mix of True/False)
	situation_templates = [
		{
			"Question": f"People usually hear this audio when they are in {correct_situation}.",
			"answer": "True"
		},
		{
			"Question": f"You would typically hear this in {correct_situation}.",
			"answer": "True"
		},
        {
			"Question": f"This sound is most likely to be heard in {correct_situation}.",
			"answer": "True"
		},
		{
			"Question": f"People usually hear this audio when they are in {wrong_situation}.",
			"answer": "False"
		},
		{
			"Question": f"You would typically hear this in {wrong_situation}.",
			"answer": "False"
		},
        {
			"Question": f"This sound is most likely to be heard in {wrong_situation}.",
			"answer": "False"
		}
	]
	
	country_q = random.choice(country_templates).copy()
	situation_q = random.choice(situation_templates).copy()
	
	country_q.update({
		"question_id": str(question_id),
		"Audio": filename,
		"category": category,
		"country": country
	})
	
	situation_q.update({
		"question_id": str(question_id + 1),
		"Audio": filename,
		"category": category,
		"situation": correct_situation if situation_q["answer"] == "True" else wrong_situation
	})
	
	# Generate both questions for all categories
	questions.append(country_q)
	questions.append(situation_q)
	
	return questions

def generate_all_tf_questions():
	"""Generate True/False questions for all audio files, organized by category"""
	print("Loading cultural sound database...")
	db_info = load_cultural_database()
	
	print("Scanning for audio files by category...")
	audio_files_by_category = get_audio_files_by_category()
	
	all_questions = []
	question_counter = 1
	
	# Process each category
	for category, audio_files in audio_files_by_category.items():
		if not audio_files:
			continue
			
		print(f"\nProcessing category: {category}")
		print(f"Found {len(audio_files)} audio files in this category.")
		
		category_questions = []
		
		for audio_file in sorted(audio_files):
			print(f"  Generating questions for: {audio_file}")
			questions = generate_tf_questions_for_audio(audio_file, question_counter, db_info)
			category_questions.extend(questions)
			question_counter += len(questions)  # Should be +2
		
		all_questions.extend(category_questions)
		
		# Save category-specific questions
		category_filename = f"TF_MCQ_{category.replace(' ', '_').replace('/', '_')}.json"
		with open(category_filename, 'w', encoding='utf-8') as f:
			json.dump(category_questions, f, ensure_ascii=False, indent=2)
		print(f"  Category questions saved to: {category_filename}")
	
	if not all_questions:
		print("No WAV files found in the directory structure.")
		return
	
	# Save complete questions file
	output_file = "TF_MCQ_Complete.json"
	with open(output_file, 'w', encoding='utf-8') as f:
		json.dump(all_questions, f, ensure_ascii=False, indent=2)
	
	print(f"\nGenerated {len(all_questions)} True/False questions total.")
	print(f"Complete questions saved to: {output_file}")
	
	# Create summary file
	summary = {
		"total_questions": len(all_questions),
		"categories": {}
	}
	
	# Count questions by category
	for question in all_questions:
		category = question.get("category", "Unknown")
		summary["categories"][category] = summary["categories"].get(category, 0) + 1
	
	with open("TF_MCQ_Summary.json", 'w', encoding='utf-8') as f:
		json.dump(summary, f, ensure_ascii=False, indent=2)
	
	print(f"Summary saved to: TF_MCQ_Summary.json")
	
	return all_questions

def create_sample_questions():
	"""Create a small sample of questions for testing"""
	sample_questions = [
		{
			"question_id": "1",
			"Audio": "cock_Sweden.wav",
			"Question": "This onomatopoeia for a cock's sound is most commonly used in Japan.",
			"answer": "False",
			"category": "Animal sounds in different languages",
			"country": "Japan"
		},
		{
			"question_id": "2",
			"Audio": "cock_Sweden.wav", 
			"Question": "You would typically hear this in farms.",
			"answer": "True",
			"category": "Animal sounds in different languages",
			"situation": "farms"
		}
	]
	
	with open("TF_MCQ_Sample.json", 'w', encoding='utf-8') as f:
		json.dump(sample_questions, f, ensure_ascii=False, indent=2)
	
	print("Sample questions created: TF_MCQ_Sample.json")

if __name__ == "__main__":
	print("=== True/False Question Generator for Cultural Audio ===")
	print()
	
	# Create sample questions first
	print("Creating sample questions...")
	create_sample_questions()
	
	print("\nGenerating complete question set by category...")
	questions = generate_all_tf_questions()
	
	print("\n=== Generation Complete ===")
	print("Files created:")
	print("- TF_MCQ_Sample.json (sample questions)")
	print("- TF_MCQ_Complete.json (all questions)")
	print("- TF_MCQ_Summary.json (summary statistics)")
	print("- TF_MCQ_[Category].json (category-specific questions)")
