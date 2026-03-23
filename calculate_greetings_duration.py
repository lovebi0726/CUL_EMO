#!/usr/bin/env python3
"""
Script to calculate the average duration of audio files in the Greetings folder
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

def calculate_greetings_duration():
    """Calculate average duration of all audio files in Greetings folder"""
    
    greetings_path = Path("wav_files/Greetings")
    
    if not greetings_path.exists():
        print("Greetings folder not found!")
        return
    
    audio_files = []
    durations = []
    category_stats = {}
    
    # Process Hello_different language subdirectory
    hello_path = greetings_path / "Hello_different language"
    if hello_path.exists():
        print("Processing Hello_different language folder...")
        hello_files = []
        hello_durations = []
        
        for file in hello_path.glob("*.wav"):
            duration = get_audio_duration(file)
            if duration is not None:
                audio_files.append(str(file))
                durations.append(duration)
                hello_files.append(str(file))
                hello_durations.append(duration)
                print(f"  {file.name}: {duration:.2f} seconds")
        
        if hello_durations:
            category_stats["hello_greetings"] = {
                "file_count": len(hello_durations),
                "total_duration": sum(hello_durations),
                "average_duration": sum(hello_durations) / len(hello_durations),
                "min_duration": min(hello_durations),
                "max_duration": max(hello_durations)
            }
    
    # Process Goodbye in different language subdirectory
    goodbye_path = greetings_path / "Goodbye in different language"
    if goodbye_path.exists():
        print("\nProcessing Goodbye in different language folder...")
        goodbye_files = []
        goodbye_durations = []
        
        for file in goodbye_path.glob("*.WAV"):
            duration = get_audio_duration(file)
            if duration is not None:
                audio_files.append(str(file))
                durations.append(duration)
                goodbye_files.append(str(file))
                goodbye_durations.append(duration)
                print(f"  {file.name}: {duration:.2f} seconds")
        
        if goodbye_durations:
            category_stats["goodbye_greetings"] = {
                "file_count": len(goodbye_durations),
                "total_duration": sum(goodbye_durations),
                "average_duration": sum(goodbye_durations) / len(goodbye_durations),
                "min_duration": min(goodbye_durations),
                "max_duration": max(goodbye_durations)
            }
    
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
    print("GREETINGS AUDIO DURATION ANALYSIS")
    print(f"{'='*60}")
    print(f"Total audio files: {total_files}")
    print(f"Total duration: {total_duration:.2f} seconds ({total_duration/60:.2f} minutes)")
    print(f"Average duration: {average_duration:.2f} seconds ({average_duration/60:.2f} minutes)")
    print(f"Shortest file: {min_duration:.2f} seconds - {Path(min_file).name}")
    print(f"Longest file: {max_duration:.2f} seconds - {Path(max_file).name}")
    
    # Print category statistics
    print(f"\n{'='*60}")
    print("CATEGORY BREAKDOWN")
    print(f"{'='*60}")
    for category, stats in category_stats.items():
        category_name = category.replace("_", " ").title()
        print(f"{category_name}:")
        print(f"  Files: {stats['file_count']}")
        print(f"  Total duration: {stats['total_duration']:.2f}s ({stats['total_duration']/60:.2f}m)")
        print(f"  Average duration: {stats['average_duration']:.2f}s ({stats['average_duration']/60:.2f}m)")
        print(f"  Range: {stats['min_duration']:.2f}s - {stats['max_duration']:.2f}s")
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
        "category_statistics": {
            category: {
                "file_count": stats["file_count"],
                "total_duration_seconds": round(stats["total_duration"], 2),
                "total_duration_minutes": round(stats["total_duration"]/60, 2),
                "average_duration_seconds": round(stats["average_duration"], 2),
                "average_duration_minutes": round(stats["average_duration"]/60, 2),
                "min_duration_seconds": round(stats["min_duration"], 2),
                "max_duration_seconds": round(stats["max_duration"], 2)
            }
            for category, stats in category_stats.items()
        },
        "all_files": [
            {
                "file": Path(f).name,
                "category": Path(f).parent.name,
                "duration_seconds": round(d, 2),
                "duration_minutes": round(d/60, 2)
            }
            for f, d in zip(audio_files, durations)
        ]
    }
    
    output_file = "greetings_duration_analysis.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\nDetailed results saved to: {output_file}")

if __name__ == "__main__":
    calculate_greetings_duration()

