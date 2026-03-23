#!/usr/bin/env python3
"""
Script to calculate the average duration of audio files in the Specific_instrument folder
"""

import json
from pathlib import Path
from pydub import AudioSegment

def get_audio_duration(file_path):
    """Get duration of audio file in seconds"""
    try:
        audio = AudioSegment.from_file(str(file_path))
        duration = len(audio) / 1000.0  # Convert milliseconds to seconds
        return duration
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

def calculate_specific_instrument_duration():
    """Calculate average duration of all audio files in Specific_instrument folder"""
    
    specific_instrument_path = Path("wav_files/Specific_instrument")
    
    if not specific_instrument_path.exists():
        print("Specific_instrument folder not found!")
        return
    
    audio_files = []
    durations = []
    
    # Process all audio files in the directory
    print("Processing Specific_instrument folder...")
    
    # Look for both .wav and .WAV files
    for file in specific_instrument_path.glob("*.wav"):
        duration = get_audio_duration(file)
        if duration is not None:
            audio_files.append(str(file))
            durations.append(duration)
            print(f"  {file.name}: {duration:.2f} seconds")
    
    for file in specific_instrument_path.glob("*.WAV"):
        duration = get_audio_duration(file)
        if duration is not None:
            audio_files.append(str(file))
            durations.append(duration)
            print(f"  {file.name}: {duration:.2f} seconds")
    
    if not durations:
        print("No audio files found or all files failed to read!")
        return
    
    # Calculate overall statistics
    total_files = len(durations)
    total_duration = sum(durations)
    average_duration = total_duration / total_files
    min_duration = min(durations)
    max_duration = max(durations)
    
    # Find files with min and max duration
    min_file = audio_files[durations.index(min_duration)]
    max_file = audio_files[durations.index(max_duration)]
    
    print(f"\n{'='*60}")
    print("SPECIFIC INSTRUMENT AUDIO DURATION ANALYSIS")
    print(f"{'='*60}")
    print(f"Total audio files: {total_files}")
    print(f"Total duration: {total_duration:.2f} seconds ({total_duration/60:.2f} minutes)")
    print(f"Average duration: {average_duration:.2f} seconds ({average_duration/60:.2f} minutes)")
    print(f"Shortest file: {min_duration:.2f} seconds - {Path(min_file).name}")
    print(f"Longest file: {max_duration:.2f} seconds - {Path(max_file).name}")
    
    # Group by instrument type/country for better analysis
    print(f"\n{'='*60}")
    print("INSTRUMENT ANALYSIS")
    print(f"{'='*60}")
    
    # Chinese instruments
    chinese_instruments = []
    chinese_durations = []
    
    # European instruments
    european_instruments = []
    european_durations = []
    
    # Other instruments
    other_instruments = []
    other_durations = []
    
    for file_path, duration in zip(audio_files, durations):
        file_name = Path(file_path).name.lower()
        if any(chinese in file_name for chinese in ['古琴', '古筝', '琵琶', '萧', '笙']):
            chinese_instruments.append(file_path)
            chinese_durations.append(duration)
        elif any(european in file_name for european in ['sweden', 'ireland', 'norway', 'italy', 'russia']):
            european_instruments.append(file_path)
            european_durations.append(duration)
        else:
            other_instruments.append(file_path)
            other_durations.append(duration)
    
    # Print grouped statistics
    if chinese_durations:
        print(f"Chinese Traditional Instruments:")
        print(f"  Files: {len(chinese_durations)}")
        print(f"  Total duration: {sum(chinese_durations):.2f}s ({sum(chinese_durations)/60:.2f}m)")
        print(f"  Average duration: {sum(chinese_durations)/len(chinese_durations):.2f}s")
        print(f"  Range: {min(chinese_durations):.2f}s - {max(chinese_durations):.2f}s")
        print()
    
    if european_durations:
        print(f"European Traditional Instruments:")
        print(f"  Files: {len(european_durations)}")
        print(f"  Total duration: {sum(european_durations):.2f}s ({sum(european_durations)/60:.2f}m)")
        print(f"  Average duration: {sum(european_durations)/len(european_durations):.2f}s")
        print(f"  Range: {min(european_durations):.2f}s - {max(european_durations):.2f}s")
        print()
    
    if other_durations:
        print(f"Other World Instruments:")
        print(f"  Files: {len(other_durations)}")
        print(f"  Total duration: {sum(other_durations):.2f}s ({sum(other_durations)/60:.2f}m)")
        print(f"  Average duration: {sum(other_durations)/len(other_durations):.2f}s")
        print(f"  Range: {min(other_durations):.2f}s - {max(other_durations):.2f}s")
        print()
    
    # Save results to JSON
    results = {
        "total_files": total_files,
        "total_duration_seconds": round(total_duration, 2),
        "total_duration_minutes": round(total_duration/60, 2),
        "average_duration_seconds": round(average_duration, 2),
        "average_duration_minutes": round(average_duration/60, 2),
        "min_duration_seconds": round(min_duration, 2),
        "max_duration_seconds": round(max_duration, 2),
        "min_duration_file": Path(min_file).name,
        "max_duration_file": Path(max_file).name,
        "instrument_categories": {
            "chinese_traditional": {
                "file_count": len(chinese_durations),
                "total_duration_seconds": round(sum(chinese_durations), 2) if chinese_durations else 0,
                "total_duration_minutes": round(sum(chinese_durations)/60, 2) if chinese_durations else 0,
                "average_duration_seconds": round(sum(chinese_durations)/len(chinese_durations), 2) if chinese_durations else 0,
                "average_duration_minutes": round(sum(chinese_durations)/len(chinese_durations)/60, 2) if chinese_durations else 0,
                "min_duration_seconds": round(min(chinese_durations), 2) if chinese_durations else 0,
                "max_duration_seconds": round(max(chinese_durations), 2) if chinese_durations else 0
            },
            "european_traditional": {
                "file_count": len(european_durations),
                "total_duration_seconds": round(sum(european_durations), 2) if european_durations else 0,
                "total_duration_minutes": round(sum(european_durations)/60, 2) if european_durations else 0,
                "average_duration_seconds": round(sum(european_durations)/len(european_durations), 2) if european_durations else 0,
                "average_duration_minutes": round(sum(european_durations)/len(european_durations)/60, 2) if european_durations else 0,
                "min_duration_seconds": round(min(european_durations), 2) if european_durations else 0,
                "max_duration_seconds": round(max(european_durations), 2) if european_durations else 0
            },
            "other_world": {
                "file_count": len(other_durations),
                "total_duration_seconds": round(sum(other_durations), 2) if other_durations else 0,
                "total_duration_minutes": round(sum(other_durations)/60, 2) if other_durations else 0,
                "average_duration_seconds": round(sum(other_durations)/len(other_durations), 2) if other_durations else 0,
                "average_duration_minutes": round(sum(other_durations)/len(other_durations)/60, 2) if other_durations else 0,
                "min_duration_seconds": round(min(other_durations), 2) if other_durations else 0,
                "max_duration_seconds": round(max(other_durations), 2) if other_durations else 0
            }
        },
        "all_files": [
            {
                "file": Path(f).name,
                "duration_seconds": round(d, 2),
                "duration_minutes": round(d/60, 2),
                "file_size_mb": round(Path(f).stat().st_size / (1024*1024), 2)
            }
            for f, d in zip(audio_files, durations)
        ]
    }
    
    output_file = "specific_instrument_duration_analysis.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\nDetailed results saved to: {output_file}")

if __name__ == "__main__":
    calculate_specific_instrument_duration()

