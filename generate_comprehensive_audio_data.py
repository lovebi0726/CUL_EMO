import json
import os

# 国旗图标映射
flag_icons = {
    "China": "🇨🇳",
    "Japan": "🇯🇵",
    "USA": "🇺🇸",
    "UK": "🇬🇧",
    "Germany": "🇩🇪",
    "France": "🇫🇷",
    "Italy": "🇮🇹",
    "Spain": "🇪🇸",
    "Russia": "🇷🇺",
    "Netherlands": "🇳🇱",
    "Belgium": "🇧🇪",
    "Norway": "🇳🇴",
    "Sweden": "🇸🇪",
    "Denmark": "🇩🇰",
    "Finland": "🇫🇮",
    "Ireland": "🇮🇪",
    "Scotland": "🏴󠁧󠁢󠁳󠁣󠁴󠁿",
    "Korea": "🇰🇷",
    "India": "🇮🇳",
    "Turkey": "🇹🇷",
    "Brazil": "🇧🇷",
    "Argentina": "🇦🇷",
    "Saudi Arabia": "🇸🇦",
    "South Africa": "🇿🇦",
    "Singapore": "🇸🇬",
    "Afghanistan": "🇦🇫",
    "Indonesia": "🇮🇩",
    "Thailand": "🇹🇭",
    "Australia": "🇦🇺",
    "England": "🏴󠁧󠁢󠁥󠁮󠁧󠁿",
    "Arabic": "🇸🇦",  # 使用沙特阿拉伯国旗代表阿拉伯语
    "Portugal": "🇵🇹"
}

# 音频数据
audio_data = {
    "metadata": {
        "title": "Cultural Sound Database",
        "description": "A comprehensive collection of cultural audio samples from around the world",
        "version": "1.0",
        "total_categories": 6,
        "total_audio_files": 0
    },
    "categories": {
        "Everyday signals": {
            "description": "Common everyday sounds and signals from different cultures",
            "icon": "🔊",
            "audio_files": {
                "trafficlight_australia": {
                    "file": "Everyday signals/trafficlight_australia.wav",
                    "country": "Australia",
                    "flag": "🇦🇺",
                    "description": "Australian traffic light sound"
                },
                "麻将_china": {
                    "file": "Everyday signals/麻将_china.wav",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese mahjong tile sounds"
                },
                "subway_korea": {
                    "file": "Everyday signals/subway_korea.wav",
                    "country": "Korea",
                    "flag": "🇰🇷",
                    "description": "Korean subway announcement"
                },
                "Big Ben_England": {
                    "file": "Everyday signals/Big Ben_England.wav",
                    "country": "England",
                    "flag": "🏴󠁧󠁢󠁥󠁮󠁧󠁿",
                    "description": "Big Ben clock tower chimes"
                },
                "smoke detector_australia": {
                    "file": "Everyday signals/smoke detector_australia.wav",
                    "country": "Australia",
                    "flag": "🇦🇺",
                    "description": "Australian smoke detector alarm"
                },
                "bigcamera_japan": {
                    "file": "Everyday signals/Japan_specific/bigcamera_japan.wav",
                    "country": "Japan",
                    "flag": "🇯🇵",
                    "description": "Japanese camera shutter sound"
                },
                "高田马场_japan": {
                    "file": "Everyday signals/Japan_specific/高田马场_japan.wav",
                    "country": "Japan",
                    "flag": "🇯🇵",
                    "description": "Takadanobaba station announcement"
                },
                "Takadanobaba_japan": {
                    "file": "Everyday signals/Japan_specific/Takadanobaba_japan.wav",
                    "country": "Japan",
                    "flag": "🇯🇵",
                    "description": "Takadanobaba station sound"
                },
                "traficlight_japan": {
                    "file": "Everyday signals/Japan_specific/traficlight_japan.wav",
                    "country": "Japan",
                    "flag": "🇯🇵",
                    "description": "Japanese traffic light sound"
                }
            }
        },
        "Hello different language": {
            "description": "Greetings in different languages from around the world",
            "icon": "👋",
            "audio_files": {
                "Hello_Potugal": {
                    "file": "Hello_different language/Hello_Potugal.wav",
                    "country": "Portugal",
                    "flag": "🇵🇹",
                    "description": "Portuguese greeting"
                },
                "Hello_Thailand": {
                    "file": "Hello_different language/Hello_Thailand.wav",
                    "country": "Thailand",
                    "flag": "🇹🇭",
                    "description": "Thai greeting"
                },
                "Hello_Norway": {
                    "file": "Hello_different language/Hello_Norway.wav",
                    "country": "Norway",
                    "flag": "🇳🇴",
                    "description": "Norwegian greeting"
                },
                "Hello_Spn": {
                    "file": "Hello_different language/Hello_Spn.wav",
                    "country": "Spain",
                    "flag": "🇪🇸",
                    "description": "Spanish greeting"
                },
                "Hello_France": {
                    "file": "Hello_different language/Hello_France.wav",
                    "country": "France",
                    "flag": "🇫🇷",
                    "description": "French greeting"
                },
                "Hello_Arabic": {
                    "file": "Hello_different language/Hello_Arabic.wav",
                    "country": "Arabic",
                    "flag": "🇸🇦",
                    "description": "Arabic greeting"
                },
                "Hello_Italy": {
                    "file": "Hello_different language/Hello_Italy.wav",
                    "country": "Italy",
                    "flag": "🇮🇹",
                    "description": "Italian greeting"
                },
                "Hello_India": {
                    "file": "Hello_different language/Hello_India.wav",
                    "country": "India",
                    "flag": "🇮🇳",
                    "description": "Indian greeting"
                },
                "Hello_Denmark": {
                    "file": "Hello_different language/Hello_Denmark.wav",
                    "country": "Denmark",
                    "flag": "🇩🇰",
                    "description": "Danish greeting"
                },
                "Hello_Japan": {
                    "file": "Hello_different language/Hello_Japan.wav",
                    "country": "Japan",
                    "flag": "🇯🇵",
                    "description": "Japanese greeting"
                },
                "Hello_CHN": {
                    "file": "Hello_different language/Hello_CHN.wav",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese greeting"
                },
                "Hello_Russia": {
                    "file": "Hello_different language/Hello_Russia.wav",
                    "country": "Russia",
                    "flag": "🇷🇺",
                    "description": "Russian greeting"
                },
                "Hello_Korea": {
                    "file": "Hello_different language/Hello_Korea.wav",
                    "country": "Korea",
                    "flag": "🇰🇷",
                    "description": "Korean greeting"
                },
                "Hello_Germany": {
                    "file": "Hello_different language/Hello_Germany.wav",
                    "country": "Germany",
                    "flag": "🇩🇪",
                    "description": "German greeting"
                }
            }
        },
        "Regional alarms": {
            "description": "Emergency vehicle sirens and alarms from different countries",
            "icon": "🚨",
            "subcategories": {
                "ambulance": {
                    "description": "Ambulance sirens from different countries",
                    "icon": "🚑",
                    "audio_files": {
                        "Belgium_ambulance": {
                            "file": "Egional alarms/ambulance/Belgium_ambulance.wav",
                            "country": "Belgium",
                            "flag": "🇧🇪",
                            "description": "Belgian ambulance siren"
                        },
                        "Netherlands_ambulance": {
                            "file": "Egional alarms/ambulance/Netherlands_ambulance.wav",
                            "country": "Netherlands",
                            "flag": "🇳🇱",
                            "description": "Dutch ambulance siren"
                        },
                        "Japan_ambulance": {
                            "file": "Egional alarms/ambulance/Japan_ambulance.wav",
                            "country": "Japan",
                            "flag": "🇯🇵",
                            "description": "Japanese ambulance siren"
                        },
                        "Korea_ambulance": {
                            "file": "Egional alarms/ambulance/Korea_ambulance.wav",
                            "country": "Korea",
                            "flag": "🇰🇷",
                            "description": "Korean ambulance siren"
                        },
                        "USA_ambulance": {
                            "file": "Egional alarms/ambulance/USA_ambulance.wav",
                            "country": "USA",
                            "flag": "🇺🇸",
                            "description": "American ambulance siren"
                        }
                    }
                },
                "police": {
                    "description": "Police car sirens from different countries",
                    "icon": "🚓",
                    "audio_files": {
                        "Turkey_police": {
                            "file": "Egional alarms/police/Turkey_police.wav",
                            "country": "Turkey",
                            "flag": "🇹🇷",
                            "description": "Turkish police siren"
                        },
                        "France_police": {
                            "file": "Egional alarms/police/France_police.wav",
                            "country": "France",
                            "flag": "🇫🇷",
                            "description": "French police siren"
                        },
                        "Brazil_police": {
                            "file": "Egional alarms/police/Brazil_police.wav",
                            "country": "Brazil",
                            "flag": "🇧🇷",
                            "description": "Brazilian police siren"
                        },
                        "Spain_police": {
                            "file": "Egional alarms/police/Spain_police.wav",
                            "country": "Spain",
                            "flag": "🇪🇸",
                            "description": "Spanish police siren"
                        },
                        "Russia_police": {
                            "file": "Egional alarms/police/Russia_police.wav",
                            "country": "Russia",
                            "flag": "🇷🇺",
                            "description": "Russian police siren"
                        },
                        "UK_police": {
                            "file": "Egional alarms/police/UK_police.wav",
                            "country": "UK",
                            "flag": "🇬🇧",
                            "description": "British police siren"
                        },
                        "Germany_police": {
                            "file": "Egional alarms/police/Germany_police.wav",
                            "country": "Germany",
                            "flag": "🇩🇪",
                            "description": "German police siren"
                        },
                        "Italy_police": {
                            "file": "Egional alarms/police/Italy_police.wav",
                            "country": "Italy",
                            "flag": "🇮🇹",
                            "description": "Italian police siren"
                        },
                        "Saudi Arabia_police": {
                            "file": "Egional alarms/police/Saudi Arabia_police.wav",
                            "country": "Saudi Arabia",
                            "flag": "🇸🇦",
                            "description": "Saudi Arabian police siren"
                        },
                        "South Africa_police": {
                            "file": "Egional alarms/police/South Africa_police.wav",
                            "country": "South Africa",
                            "flag": "🇿🇦",
                            "description": "South African police siren"
                        },
                        "US_police": {
                            "file": "Egional alarms/police/US_police.wav",
                            "country": "USA",
                            "flag": "🇺🇸",
                            "description": "American police siren"
                        },
                        "Chn_police": {
                            "file": "Egional alarms/police/Chn_police.wav",
                            "country": "China",
                            "flag": "🇨🇳",
                            "description": "Chinese police siren"
                        },
                        "Japan_police": {
                            "file": "Egional alarms/police/Japan_police.wav",
                            "country": "Japan",
                            "flag": "🇯🇵",
                            "description": "Japanese police siren"
                        },
                        "Singapore_police": {
                            "file": "Egional alarms/police/Singapore_police.wav",
                            "country": "Singapore",
                            "flag": "🇸🇬",
                            "description": "Singaporean police siren"
                        },
                        "India_police": {
                            "file": "Egional alarms/police/India_police.wav",
                            "country": "India",
                            "flag": "🇮🇳",
                            "description": "Indian police siren"
                        },
                        "Netherlands_police": {
                            "file": "Egional alarms/police/Netherlands_police.wav",
                            "country": "Netherlands",
                            "flag": "🇳🇱",
                            "description": "Dutch police siren"
                        },
                        "Arg_police": {
                            "file": "Egional alarms/police/Arg_police.wav",
                            "country": "Argentina",
                            "flag": "🇦🇷",
                            "description": "Argentine police siren"
                        }
                    }
                },
                "firefighting": {
                    "description": "Fire truck sirens from different countries",
                    "icon": "🚒",
                    "audio_files": {
                        "USA_firefighting": {
                            "file": "Egional alarms/firefighting/USA_firefighting.wav",
                            "country": "USA",
                            "flag": "🇺🇸",
                            "description": "American fire truck siren"
                        },
                        "Japan_firefighting": {
                            "file": "Egional alarms/firefighting/Japan_firefighting.wav",
                            "country": "Japan",
                            "flag": "🇯🇵",
                            "description": "Japanese fire truck siren"
                        },
                        "Eng_firefighting": {
                            "file": "Egional alarms/firefighting/Eng_firefighting.wav",
                            "country": "UK",
                            "flag": "🇬🇧",
                            "description": "British fire truck siren"
                        },
                        "Norway_firefighting": {
                            "file": "Egional alarms/firefighting/Norway_firefighting.wav",
                            "country": "Norway",
                            "flag": "🇳🇴",
                            "description": "Norwegian fire truck siren"
                        },
                        "Germany_firefighting": {
                            "file": "Egional alarms/firefighting/Germany_firefighting.wav",
                            "country": "Germany",
                            "flag": "🇩🇪",
                            "description": "German fire truck siren"
                        },
                        "Italy_firefighting": {
                            "file": "Egional alarms/firefighting/Italy_firefighting.wav",
                            "country": "Italy",
                            "flag": "🇮🇹",
                            "description": "Italian fire truck siren"
                        }
                    }
                }
            }
        },
        "Ceremonial audio": {
            "description": "National anthems and ceremonial music from different countries",
            "icon": "🎵",
            "audio_files": {
                "national anthem_Finland": {
                    "file": "Ceremonial audio/nationa anthem_Finland.WAV",
                    "country": "Finland",
                    "flag": "🇫🇮",
                    "description": "Finnish national anthem"
                },
                "national anthem_Norway": {
                    "file": "Ceremonial audio/natinal anthem_Norway.WAV",
                    "country": "Norway",
                    "flag": "🇳🇴",
                    "description": "Norwegian national anthem"
                },
                "national anthem_Denmark": {
                    "file": "Ceremonial audio/national anthem_Denmark.WAV",
                    "country": "Denmark",
                    "flag": "🇩🇰",
                    "description": "Danish national anthem"
                },
                "national anthem_Japan": {
                    "file": "Ceremonial audio/national anthem_Japan.WAV",
                    "country": "Japan",
                    "flag": "🇯🇵",
                    "description": "Japanese national anthem"
                },
                "national anthem_Korea": {
                    "file": "Ceremonial audio/national anthem_Korea.WAV",
                    "country": "Korea",
                    "flag": "🇰🇷",
                    "description": "Korean national anthem"
                },
                "national anthem_German": {
                    "file": "Ceremonial audio/natinal anthem_German.WAV",
                    "country": "Germany",
                    "flag": "🇩🇪",
                    "description": "German national anthem"
                },
                "national anthem_India": {
                    "file": "Ceremonial audio/national anthem_India.WAV",
                    "country": "India",
                    "flag": "🇮🇳",
                    "description": "Indian national anthem"
                },
                "national anthem_Russia": {
                    "file": "Ceremonial audio/national anthem_Russia.wav",
                    "country": "Russia",
                    "flag": "🇷🇺",
                    "description": "Russian national anthem"
                },
                "national anthem_USA": {
                    "file": "Ceremonial audio/national anthem_USA.wav",
                    "country": "USA",
                    "flag": "🇺🇸",
                    "description": "American national anthem"
                },
                "national anthem_UK": {
                    "file": "Ceremonial audio/national anthem_UK.wav",
                    "country": "UK",
                    "flag": "🇬🇧",
                    "description": "British national anthem"
                },
                "national anthem_France": {
                    "file": "Ceremonial audio/national anthem_France.wav",
                    "country": "France",
                    "flag": "🇫🇷",
                    "description": "French national anthem"
                },
                "national anthem_China": {
                    "file": "Ceremonial audio/national anthem_China.wav",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese national anthem"
                }
            }
        },
        "Specific instruments": {
            "description": "Traditional musical instruments from different cultures",
            "icon": "🎼",
            "audio_files": {
                "笙_China": {
                    "file": "Specific_instrument/笙_China.WAV",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese Sheng (mouth organ)"
                },
                "gusli_Russia": {
                    "file": "Specific_instrument/gusli_Russia.WAV",
                    "country": "Russia",
                    "flag": "🇷🇺",
                    "description": "Russian Gusli (zither)"
                },
                "Balinese gamelan": {
                    "file": "Specific_instrument/Balinese gamelan.wav",
                    "country": "Indonesia",
                    "flag": "🇮🇩",
                    "description": "Balinese Gamelan ensemble"
                },
                "古筝_China": {
                    "file": "Specific_instrument/古筝_China.wav",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese Guzheng (zither)"
                },
                "琵琶_China": {
                    "file": "Specific_instrument/琵琶_China.wav",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese Pipa (lute)"
                },
                "nyckelharpa_Sweden": {
                    "file": "Specific_instrument/nyckelharpa_Sweden.wav",
                    "country": "Sweden",
                    "flag": "🇸🇪",
                    "description": "Swedish Nyckelharpa (keyed fiddle)"
                },
                "Tin whistle_Ireland": {
                    "file": "Specific_instrument/Tin whistle_Ireland.wav",
                    "country": "Ireland",
                    "flag": "🇮🇪",
                    "description": "Irish Tin whistle"
                },
                "Irish bagpipes": {
                    "file": "Specific_instrument/Irish bagpipes.wav",
                    "country": "Ireland",
                    "flag": "🇮🇪",
                    "description": "Irish bagpipes"
                },
                "Willow flute_Norway": {
                    "file": "Specific_instrument/Willow flute_Norway.wav",
                    "country": "Norway",
                    "flag": "🇳🇴",
                    "description": "Norwegian Willow flute"
                },
                "古琴_China": {
                    "file": "Specific_instrument/古琴_China.wav",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese Guqin (zither)"
                },
                "Scottish smallpipe": {
                    "file": "Specific_instrument/Scottish smallpipe.wav",
                    "country": "Scotland",
                    "flag": "🏴󠁧󠁢󠁳󠁣󠁴󠁿",
                    "description": "Scottish smallpipes"
                },
                "Rubab_Afghanistan": {
                    "file": "Specific_instrument/Rubab_Afghanistan.wav",
                    "country": "Afghanistan",
                    "flag": "🇦🇫",
                    "description": "Afghan Rubab (lute)"
                },
                "Kanjira_India": {
                    "file": "Specific_instrument/Kanjira_India.wav",
                    "country": "India",
                    "flag": "🇮🇳",
                    "description": "Indian Kanjira (frame drum)"
                },
                "萧_China": {
                    "file": "Specific_instrument/萧_China.wav",
                    "country": "China",
                    "flag": "🇨🇳",
                    "description": "Chinese Xiao (flute)"
                },
                "timbrel_Italy": {
                    "file": "Specific_instrument/timbrel_Italy.wav",
                    "country": "Italy",
                    "flag": "🇮🇹",
                    "description": "Italian Timbrel (tambourine)"
                }
            }
        },
        "Animal sounds in different languages": {
            "description": "Animal sounds and their representations in different languages",
            "icon": "🐾",
            "subcategories": {
                "Animals sound_cat": {
                    "description": "Cat sounds in different languages",
                    "icon": "🐱",
                    "audio_files": {
                        "Cat_Japan": {
                            "file": "Animal sounds in different languages/Animals sound_cat/Cat_Japan.wav",
                            "country": "Japan",
                            "flag": "🇯🇵",
                            "description": "Japanese cat sound"
                        },
                        "Cat_CHN": {
                            "file": "Animal sounds in different languages/Animals sound_cat/Cat_similar/Cat_CHN.wav",
                            "country": "China",
                            "flag": "🇨🇳",
                            "description": "Chinese cat sound"
                        },
                        "Cat_Arabic": {
                            "file": "Animal sounds in different languages/Animals sound_cat/Cat_similar/Cat_Arabic.wav",
                            "country": "Arabic",
                            "flag": "🇸🇦",
                            "description": "Arabic cat sound"
                        },
                        "Cat_USA": {
                            "file": "Animal sounds in different languages/Animals sound_cat/Cat_similar/Cat_USA.wav",
                            "country": "USA",
                            "flag": "🇺🇸",
                            "description": "American cat sound"
                        },
                        "Cat_Brazil": {
                            "file": "Animal sounds in different languages/Animals sound_cat/Cat_similar/Cat_Brazil.wav",
                            "country": "Brazil",
                            "flag": "🇧🇷",
                            "description": "Brazilian cat sound"
                        },
                        "Cat_Eng": {
                            "file": "Animal sounds in different languages/Animals sound_cat/Cat_similar/Cat_Eng.wav",
                            "country": "UK",
                            "flag": "🇬🇧",
                            "description": "English cat sound"
                        },
                        "Cat_Germany": {
                            "file": "Animal sounds in different languages/Animals sound_cat/Cat_similar/Cat_Germany.wav",
                            "country": "Germany",
                            "flag": "🇩🇪",
                            "description": "German cat sound"
                        }
                    }
                },
                "Animals sound_dog": {
                    "description": "Dog sounds in different languages",
                    "icon": "🐕",
                    "audio_files": {
                        "Dog_CHN": {
                            "file": "Animal sounds in different languages/Animals sound_dog/Dog_CHN.wav",
                            "country": "China",
                            "flag": "🇨🇳",
                            "description": "Chinese dog sound"
                        },
                        "Dog_Japan": {
                            "file": "Animal sounds in different languages/Animals sound_dog/Dog_Japan.wav",
                            "country": "Japan",
                            "flag": "🇯🇵",
                            "description": "Japanese dog sound"
                        },
                        "Dog_Sweden": {
                            "file": "Animal sounds in different languages/Animals sound_dog/Dog_Sweden.wav",
                            "country": "Sweden",
                            "flag": "🇸🇪",
                            "description": "Swedish dog sound"
                        },
                        "Dog_Eng": {
                            "file": "Animal sounds in different languages/Animals sound_dog/Dog_Eng.wav",
                            "country": "UK",
                            "flag": "🇬🇧",
                            "description": "English dog sound"
                        }
                    }
                },
                "Animal sounds_duck": {
                    "description": "Duck sounds in different languages",
                    "icon": "🦆",
                    "audio_files": {
                        "Duck_Japan": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_Japan.wav",
                            "country": "Japan",
                            "flag": "🇯🇵",
                            "description": "Japanese duck sound"
                        },
                        "Duck_CHN": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_CHN.wav",
                            "country": "China",
                            "flag": "🇨🇳",
                            "description": "Chinese duck sound"
                        },
                        "Duck_Turkey": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_Turkey.wav",
                            "country": "Turkey",
                            "flag": "🇹🇷",
                            "description": "Turkish duck sound"
                        },
                        "Duck_Germany": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_similar/Duck_Germany.wav",
                            "country": "Germany",
                            "flag": "🇩🇪",
                            "description": "German duck sound"
                        },
                        "Duck_Italy": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_similar/Duck_Italy.wav",
                            "country": "Italy",
                            "flag": "🇮🇹",
                            "description": "Italian duck sound"
                        },
                        "Duck_Arabic": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_similar/Duck_Arabic.wav",
                            "country": "Arabic",
                            "flag": "🇸🇦",
                            "description": "Arabic duck sound"
                        },
                        "Duck_Eng": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_similar/Duck_Eng.wav",
                            "country": "UK",
                            "flag": "🇬🇧",
                            "description": "English duck sound"
                        },
                        "Duck_Brazil": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_similar/Duck_Brazil.wav",
                            "country": "Brazil",
                            "flag": "🇧🇷",
                            "description": "Brazilian duck sound"
                        },
                        "Duck_USA": {
                            "file": "Animal sounds in different languages/Animal sounds_duck/Duck_similar/Duck_USA.wav",
                            "country": "USA",
                            "flag": "🇺🇸",
                            "description": "American duck sound"
                        }
                    }
                }
            }
        }
    }
}

# 计算总音频文件数量
total_files = 0
for category_name, category_data in audio_data["categories"].items():
    if "audio_files" in category_data:
        total_files += len(category_data["audio_files"])
    elif "subcategories" in category_data:
        for subcategory_name, subcategory_data in category_data["subcategories"].items():
            if "audio_files" in subcategory_data:
                total_files += len(subcategory_data["audio_files"])

audio_data["metadata"]["total_audio_files"] = total_files

# 写入JSON文件
with open('cultural_sound_database.json', 'w', encoding='utf-8') as f:
    json.dump(audio_data, f, indent=2, ensure_ascii=False)

print(f"成功生成文化音频数据库JSON文档！")
print(f"总共包含 {total_files} 个音频文件")
print(f"包含 {len(audio_data['categories'])} 个主要分类")
print("cultural_sound_database.json 文件已生成完成！")

