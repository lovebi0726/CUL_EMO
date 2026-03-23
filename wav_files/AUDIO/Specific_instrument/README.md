# Cultural Instrument Questions Generator

This script generates comprehensive multiple-choice questions for cultural instrument audio files.

## Generated Questions

The script has successfully generated **60 questions** for **15 cultural instruments** from various regions:

### Question Types
1. **Instrument Identification** - Identify the specific instrument being played
2. **Cultural Origin** - Determine which country's tradition the instrument represents  
3. **Geographical Region** - Identify the geographical region of origin
4. **Cultural Events** - Determine the cultural events where this music is typically performed

### Instruments Covered

#### Chinese Instruments (5 instruments, 20 questions)
- Guqin (古琴) - Chinese classical zither
- Guzheng (古筝) - Chinese traditional zither  
- Pipa (琵琶) - Chinese lute
- Xiao (萧) - Chinese bamboo flute
- Sheng (笙) - Chinese mouth organ

#### European Instruments (6 instruments, 24 questions)
- Nyckelharpa - Swedish bowed string instrument
- Irish Bagpipes - Irish wind instrument
- Scottish Smallpipes - Scottish wind instrument
- Tin Whistle - Irish wind instrument
- Willow Flute - Norwegian wind instrument
- Timbrel - Italian percussion instrument

#### Asian Instruments (2 instruments, 8 questions)
- Balinese Gamelan - Indonesian percussion ensemble
- Kanjira - Indian frame drum

#### Middle Eastern Instruments (1 instrument, 4 questions)
- Rubab - Afghan lute

#### Russian Instruments (1 instrument, 4 questions)
- Gusli - Russian plucked string instrument

## Question Format

Each question includes:
- **Question ID**: Unique identifier
- **Audio File**: Reference to the audio file
- **Question**: Clear, culturally relevant question
- **Options**: Four multiple-choice options (A, B, C, D)
- **Answer**: Correct answer letter

## Features

- ✅ All options in English (no Chinese characters in choices)
- ✅ Balanced answer distribution across A, B, C, D
- ✅ Realistic distractors from appropriate cultural contexts
- ✅ Comprehensive coverage of instrument characteristics
- ✅ Culturally accurate information
- ✅ Semantic similarity prevention (no semantically similar options in same question)

## Files Generated

- `Specific instruments_Question.json` - Complete question set
- `generate_cultural_instrument_questions.py` - Generation script

## Usage

```bash
python generate_cultural_instrument_questions.py
```

The script will generate questions and save them to `Specific instruments_Question.json`.
