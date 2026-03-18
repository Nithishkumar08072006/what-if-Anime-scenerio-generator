import random

anime_data = [
    {"name": "Luffy", "anime": "One Piece", "power": "Haki/Gum-Gum Fruit"},
    {"name": "Gojo", "anime": "Jujutsu Kaisen", "power": "Limitless/Six Eyes"},
    {"name": "Saitama", "anime": "One Punch Man", "power": "Unmatched Strength"},
    {"name": "Tanjiro", "anime": "Demon Slayer", "power": "Sun Breathing"},
    {"name": "Naruto", "anime": "Naruto", "power": "Nine-Tails Chakra"},
    {"name": "Ichigo", "anime": "Bleach", "power": "Bankai"},
    {"name": "Eren Yeager", "anime": "Attack on Titan", "power": "Founding Titan"},
    {"name": "Denji", "anime": "Chainsaw Man", "power": "Chainsaw Devil"},
    {"name": "Sung Jinwoo", "anime": "Solo Leveling", "power": "Shadow Extraction"},
    {"name": "Light Yagami", "anime": "Death Note", "power": "Death Note"},
    {"name": "Edward Elric", "anime": "Fullmetal Alchemist", "power": "Alchemy"},
    {"name": "Frieren", "anime": "Frieren: Beyond Journey's End", "power": "Ancient Magic"},
    {"name": "Deku", "anime": "My Hero Academia", "power": "One For All"},
    {"name": "Killua", "anime": "Hunter x Hunter", "power": "Godspeed (Nen)"},
    {"name": "Jotaro Kujo", "anime": "JoJo's Bizarre Adventure", "power": "Star Platinum (Time Stop)"},
    {"name": "Okabe Rintarou", "anime": "Steins;Gate", "power": "Reading Steiner (Time Travel)"},
    {"name": "Mob", "anime": "Mob Psycho 100", "power": "Psychic Burst"},
    {"name": "Tanya Degurechaff", "anime": "Saga of Tanya the Evil", "power": "Aerial Combat Magic"},
    {"name": "Gabimaru", "anime": "Hell's Paradise", "power": "Asceticism/Ninjutsu"},
    {"name": "Anya Forger", "anime": "Spy x Family", "power": "Telepathy"},
    {"name": "Rimuru Tempest", "anime": "That Time I Got Reincarnated as a Slime", "power": "Gluttony/Magicicule Control"}
]

worlds = [
    "the cyberpunk streets of Night City", "the dangerous Abyss", "a high-stakes Poker tournament",
    "a zombie apocalypse", "the underwater city of Fishman Island", "a world where magic is illegal",
    "the 1890s American horse race (Steel Ball Run)", "a peaceful farming village", "the Hunter Exam"
]

scenarios = [
    "is hired as a bodyguard for a cowardly King",
    "wakes up as a common citizen with zero memories",
    "is forced to win a cooking competition to save the world",
    "discovers their powers work completely differently here",
    "becomes the main villain of this world by accident",
    "has to lead a group of children to safety"
]

def generate_bulk_ideas(count=1):
    results = []
    for _ in range(count):
        char = random.choice(anime_data)
        world = random.choice(worlds)
        event = random.choice(scenarios)
        
        line = f"PROMPT: What if {char['name']} ({char['anime']}) {event} in {world}?\n"
        line += f"TWIST: How would they use {char['power']} in this situation?\n"
        results.append(line)
    
    for result in results:
        print(result)

generate_bulk_ideas(int(input("How many ideas do you want to generate? ")))