
from asyncio.windows_events import NULL
import random
import time
from ollama import chat

# =========================================
# LEGENDS OF PYTHON : FINAL AWAKENING X
# =========================================

# =========================================
# INTRO
# =========================================

print(r"""

██╗     ███████╗ ██████╗ ███████╗███╗   ██╗██████╗ ███████╗
██║     ██╔════╝██╔════╝ ██╔════╝████╗  ██║██╔══██╗██╔════╝
██║     █████╗  ██║  ███╗█████╗  ██╔██╗ ██║██║  ██║███████╗
██║     ██╔══╝  ██║   ██║██╔══╝  ██║╚██╗██║██║  ██║╚════██║
███████╗███████╗╚██████╔╝███████╗██║ ╚████║██████╔╝███████║
╚══════╝╚══════╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝╚═════╝ ╚══════╝

              FINAL AWAKENING X

""")

time.sleep(1)

# =========================================
# PLAYER SETUP
# =========================================

name = input("ENTER YOUR NAME, WARRIOR: ")

admin_code = "NULLKING"

# =========================================
# PLAYER STATS
# =========================================
owned_titles = [
    "The Weak"
]
hp = 300
max_hp = 300

gold = 1000
level = 1
xp = 0

skill_points = 0

domain_meter = 0

equipped_title = "The Weak"

inventory = [
    "Wooden Sword",
    "Potion"
]

domain_inventory = [
    "Void Collapse"
]
quests = []
# =========================================
# NULLSCAPE QUEST DATA
# =========================================

nullscape_quest_active = False
nullscape_quest_complete = False
nullscape_obtained = False

black_flash_boost = False
ai_memory = []

# =========================================
# SWORDS
# =========================================

swords = {

    "Wooden Sword": 20,
    "Iron Sword": 50,
    "Fire Blade": 90,
    "Shadow Katana": 150,
    "Dragon Slayer": 250,
    "Galaxy Destroyer": 400,
    "Void Splitter": 700,
    "Celestial Reaper": 1000,
    "Kamutoke": 2520,
    "Interdimensional Phasing Fists": 2700,
    "Legendary Fighting Style: DIVERGENT FISTS": 2850,
    "Nullscape": {
        "damage": 9999,
        "ability": "NULL SEVER"
    }
}


equipped_sword = "Wooden Sword"

# =========================================
# DOMAINS
# =========================================

domains = {

    "Void Collapse": {
        "damage": (300, 500),
        "rarity": "Common",
        "quote": "Reality begins collapsing..."
    },
    

    "Frozen Hell": {
        "damage": (1000, 1500),
        "rarity": "Epic",
        "quote": "Absolute zero consumes existence."
    },

    "Malevolent Shrine": {
        "damage": (1800, 2500),
        "rarity": "Legendary",
        "quote": "Everything nearby is sliced apart."
    },

    "Solar Catastrophe": {
        "damage": (2200, 3000),
        "rarity": "Legendary",
        "quote": "The sun descends from heaven."
    },

    
    "Timecell Moon Palace": {
        "damage": (2500, 4000),
        "rarity": "Zenin",
        "quote": "A lunar domain where time fractures into 24 FPS. Cellular backlash occurs on forced movement."
    },

    "Abyssal Monarch": {
        "damage": (5000, 8000),
        "rarity": "MYTHIC",
        "quote": "The abyss opens its eyes..."
    },

    "Incomplete Shrine Domain": {
        "damage": (4000, 7000),
        "rarity": "HEIAN",
        "quote": "A forbidden Heian-era domain where reality is erased in fractured incomplete slashes."
    },

    "Infinite Void Awakened Domain": {
        "damage": (6000, 9000),
        "rarity": "LIMITLESS",
        "quote": "Endless information floods the mind… reality ceases to respond."
    }
}

equipped_domain = "Void Collapse"

# =========================================
# ENEMIES
# =========================================

enemies = {

    "Troll Goblin": {
        "hp": 150,
        "damage": 25,
        "reward": 100,
        "title": "Troller"
    },

    "Dark Samurai": {
        "hp": 500,
        "damage": 60,
        "reward": 500,
        "title": "Blade Sovereign"
    },

    "Shadow Beast": {
        "hp": 900,
        "damage": 100,
        "reward": 1200,
        "title": "Void Hunter"
    },

    "Ancient Dragon": {
        "hp": 2000,
        "damage": 200,
        "reward": 5000,
        "title": "Infernal King"
    },
    "Interdimensional Warlord": {
        "hp": 5000,
        "damage": 350,
        "reward": 20000,
        "title": "THE VOID CONQUEROR"
    },
    "Sovereign Null": {
        "hp": 10000,
        "damage": 500,
        "reward": 50000,
        "title": "THE END OF REALITY"
    }
}

# =========================================
# BOSS ART
# =========================================

boss_art = {

    "Troll Goblin": r"""
    

░░░░░░▄▄▄▄▀▀▀▀▀▀▀▀▄▄▄▄▄▄▄
░░░░░█░░░░░░░░░░░░░░░░░░▀▀▄
░░░░█░░░░░░░░░░░░░░░░░░░░░░█
░░░█░░░░░░▄██▀▄▄░░░░░▄▄▄░░░░█
░▄▀░▄▄▄░░█▀▀▀▀▄▄█░░░██▄▄█░░░░█
█░░█░▄░▀▄▄▄▀░░░░░░░░█░░░░░░░░░█
█░░█░█▀▄▄░░░░░█▀░░░░▀▄░░▄▀▀▀▄░█
░█░▀▄░█▄░█▀▄▄░▀░▀▀░▄▄▀░░░░█░░█
░░█░░░▀▄▀█▄▄░█▀▀▀▄▄▄▄▀▀█▀██░█
░░░█░░░░██░░▀█▄▄▄█▄▄█▄▄██▄░░█
░░░░█░░░░▀▀▄░█░░░█░█▀█▀█▀██░█
░░░░░▀▄░░░░░▀▀▄▄▄█▄█▄█▄█▄▀░░█
░░░░░░░▀▄▄░░░░░░░░░░░░░░░░░░░█
░░▐▌░█░░░░▀▀▄▄░░░░░░░░░░░░░░░█
░░░█▐▌░░░░░░█░▀▄▄▄▄▄░░░░░░░░█
░░███░░░░░▄▄█░▄▄░██▄▄▄▄▄▄▄▄▀
░▐████░░▄▀█▀█▄▄▄▄▄█▀▄▀▄
░░█░░▌░█░░░▀▄░█▀█░▄▀░░░█
░░█░░▌░█░░█░░█░░░█░░█░░█
░░█░░▀▀░░██░░█░░░█░░█░░█
░░░▀▀▄▄▀▀░█░░░▀▄▀▀▀▀█░░█
░░░░░░░░░░█░░░░▄░░▄██▄▄▀
░░░░░░░░░░█░░░░▄░░████
░░░░░░░░░░█▄░░▄▄▄░░▄█
░░░░░░░░░░░█▀▀░▄░▀▀█
░░░░░░░░░░░█░░░█░░░█
░░░░░░░░░░░█░░░▐░░░█
░░░░░░░░░░░█░░░▐░░░█
░░░░░░░░░░░█░░░▐░░░█
░░░░░░░░░░░█░░░▐░░░█
░░░░░░░░░░░█░░░▐░░░█
░░░░░░░░░░░█▄▄▄▐▄▄▄█
░░░░░░░▄▄▄▄▀▄▄▀█▀▄▄▀▄▄▄▄
░░░░░▄▀▄░▄░▄░░░█░░░▄░▄░▄▀▄
░░░░░█▄▄▄▄▄▄▄▄▄▀▄▄▄▄▄▄▄▄▄█





""",

    "Dark Samurai": r"""

⠀⠀⠀⠀⠀⠀⠀⢸⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢸⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⢠⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢸⣿⠀⠀⠀⠀⠀⠀⠀⢀⡾⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣿⡇⠀⠀⠀⢠⡇⢀⣾⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⡄⢸⡇⣼⢃⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣷⣸⠁⣿⣸⣿⡿⠀⣤⣤⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠐⣎⣿⣿⣰⣿⣿⣿⡇⢸⣿⣿⣿⣿⣿⡦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠸⣿⣿⣿⣿⣿⣿⢃⣿⣿⣿⣿⣿⢋⣶⣶⣶⣦⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢻⣿⣿⣿⣿⣿⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣵⣶⣤⣤⡤⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⣿⣿⡇⣿⣿⣿⠿⣛⣩⣭⣭⣭⣭⣉⣙⡛⣋⣩⣥⣴⣶⣶⣶⣶⣶⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⠇⣾⣿⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⡿⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠛⠛⣛⡛⠛⠿⠿⠛⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠟⠁⠚⠙⢿⣿⣿⣿⣿⣿⣿⣿⣿⡿⢋⣡⣴⣾⣿⣿⣿⣿⣿⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣿⣿⣿⣿⣿⣿⣿⣏⣼⣿⣿⣿⣿⣿⣯⣍⣛⠿⣿⣷⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣿⠏⢻⣿⣿⣿⣿⣿⣿⣿⠿⠛⢛⣛⠛⠻⠿⣷⣤⡉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣾⣿⣿⣿⣿⣿⣿⡇⢰⣿⣿⣿⣿⣶⣷⣦⣝⣷⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⣿⣿⣿⣿⡇⢸⣿⣿⣿⣿⣍⣝⡛⠿⢿⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡄⢰⡿⣫⣿⣿⣿⡟⣿⣿⡇⢸⣿⣿⣿⣿⠿⢿⣿⣷⣦⣌⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣇⣡⢾⣿⣿⣿⡟⣸⣿⣿⡇⢸⣿⣿⣿⣿⣿⣷⣦⣌⡙⠛⠗⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠿⢋⣵⣿⣿⣿⣿⢡⣿⣿⣿⠃⢸⣿⣿⣿⣿⣤⣬⣙⡛⠿⢷⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣾⣶⣿⣿⣿⣿⣿⠇⣘⣩⣿⣿⠀⢸⣿⣿⣿⣿⡛⡻⠿⣿⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣵⣾⣿⣿⣿⣿⠀⢸⣿⣿⣿⣿⣿⣿⣷⣦⣌⡙⠛⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣿⣿⠿⠟⠛⠻⢿⣿⣿⣿⣿⠀⢾⣿⣿⣿⣿⣴⣮⣍⡛⠻⢿⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⠿⠛⠉⣠⣴⣾⠟⣃⣤⠙⣿⣿⣿⡀⠻⠿⢿⣿⣿⣿⣿⣿⣿⣶⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣠⣶⡿⢛⣩⣴⣿⣿⣿⣧⠘⣿⣿⣿⣶⣦⣤⣄⣀⣈⠉⠙⠻⢿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣀⣴⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠙⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⣠⣤⣴⣶⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠟⡛⢁⣼⣿⣿⣿⡿⠟⣋⣵⣿⣿⡇⠀⠀⠀⠀⠈⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⢠⣾⣿⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⣿⣿⣿⣶⣾⣿⣿⣾⣿⣿⣿⣿⣷⣿⣿⣿⣿⣿⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣼⡟⣿⣿⣿⣿⣿⡿⠟⣠⣿⣿⣿⣿⣿⣿⣿⣟⢻⡉⣛⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠉⠀⠈⠁⠉⠙⠉⠀⠀⠉⠉⠉⢛⠛⠛⠿⠿⠿⢠⢇⣿⣿⣿⣿⣿⣿⡿⢋⣉⣉⠛⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠛⣡⣴⣿⣿⣿⣷⣶⣤⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣿⣿⢟⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⣭⣭⣿⣿⣿⣿⠿⢿⣿⣿⣿⣷⣶⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⡿⣿⣟⣡⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣦⠀⠉⠙⠛⠿⣿⣿⣿⣿⣶⣦⣤⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⣼⡟⣡⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⣙⣋⣭⣿⣿⣿⣿⣧⠀⠀⠀⠀⠀⠀⠉⠛⠻⠿⣿⣿⣿⣶⣦⣄⣀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⣸⡟⠰⠿⠿⠿⠿⠿⣿⢿⣿⣿⣿⣿⢃⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠛⠿⣿⣿⣿⣶⣤⣀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢠⣿⢣⣿⣿⣿⣶⣶⣶⣶⣾⣿⣿⣿⡿⢸⣿⣿⣿⣿⣿⡸⠿⠿⠿⢿⣿⡇⢻⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⠻⢿⣿⣿⣷⣦⣀⠀
⠀⠀⠀⠀⠀⠀⣾⡏⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⣼⣿⣿⣿⣿⣿⣷⣶⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⢿⣿⠧
⠀⠀⠀⠀⠀⠀⣿⡇⠾⢿⣿⣿⣿⣿⣿⢿⣿⣿⣿⣿⠁⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢠⣿⠇⣶⣶⣶⣶⣶⣶⣦⣼⣿⣿⣿⡟⢠⣿⣿⣿⣿⣿⣿⣿⡇⠿⠿⠿⠿⠿⠿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣿⣿⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇⣸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣿⣿⠸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⣤⣤⣤⣤⣤⣤⣥⣾⣿⣿⡇⢠⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠿⠿⠿⠿⠟⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢼⣿⠿⣿⣿⣿⣿⣿⣿⣿⣿⠃⢸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣶⣶⣶⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀

""",

    "Shadow Beast": r"""

                            ,-.                               
       ___,---.__          /'|`\          __,---,___          
    ,-'    \`    `-.____,-'  |  `-.____,-'    //    `-.       
  ,'        |           ~'\     /`~           |        `.      
 /      ___//              `. ,'          ,  , \___      \    
|    ,-'   `-.__   _         |        ,    __,-'   `-.    |    
|   /          /\_  `   .    |    ,      _/\          \   |   
\  |           \ \`-.___ \   |   / ___,-'/ /           |  /  
 \  \           | `._   `\\  |  //'   _,' |           /  /      
  `-.\         /'  _ `---'' , . ``---' _  `\         /,-'     
     ``       /     \    ,='/ \`=.    /     \       ''          
             |__   /|\_,--.,-.--,--._/|\   __|                  
             /  `./  \\`\ |  |  | /,//' \,'  \                  
            /   /     ||--+--|--+-/-|     \   \                 
           |   |     /'\_\_\ | /_/_/`\     |   |                
            \   \__, \_     `~'     _/ .__/   /            
             `-._,-'   `-._______,-'   `-._,-'


""",

    "Ancient Dragon": r"""

⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⠄⠀⠀⠀⢠⡾⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣷⡜⢿⣇⠀⠀⡏⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡿⢸⡇⠀⠈⣷⡹⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢿⣷⡀⠉⠓⢶⡇⢠⣧⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣤⣴⣶⣶⣤⣄⣀⠀⠀⠀⠀⢸⡇⢸⣇⠀⠀⠸⡇⠙⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠻⣿⣷⣄⢸⡇⠈⣿⡟⠳⢦⣄⡀⠀⠀⠀⠀⠉⠻⢯⡉⠙⠶⣄⠉⠳⣤⠀⠀⠸⣇⠀⢻⡀⠀⠀⢱⠀⠸⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣿⣿⡇⠀⢯⢷⠀⠀⠀⠉⠛⠶⣦⣄⡀⠀⠀⢳⡀⠀⠀⠳⡄⠀⠳⡄⠀⠻⣆⠀⠻⣆⠀⢸⡆⠀⠘⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⡇⠀⢸⡌⣧⡀⠒⢦⣀⠀⠀⠀⠙⠻⢦⣀⢷⡀⠀⠀⢹⡄⠀⠹⣦⡠⢿⣿⡷⣮⣻⣾⡇⠀⠀⢻⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠘⣷⠙⣿⣶⣄⡉⠳⣄⡀⠀⠀⠀⠈⠻⢷⣄⠀⠀⣿⠀⠀⠙⣶⣏⣡⣶⠿⠿⠏⢻⣄⠀⠀⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⡤⠶⢿⠀⠀⠸⣆⠘⢷⡙⠿⣦⡈⠳⣦⣀⠀⠀⠀⠀⠙⢧⣀⣿⠆⠀⢸⠟⢻⣿⠻⣆⠀⠀⠀⠙⢧⠀⢸⡄⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⠛⠛⠛⢳⣾⡆⠀⠀⠻⡄⠈⠳⣄⠙⢿⣦⡈⠻⣧⡄⠀⠀⠀⠀⠙⢿⡆⠀⠃⠀⠉⣿⣆⢹⡄⠀⠀⠀⠈⣧⣸⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣤⣤⣴⣞⣉⣷⠀⠀⠀⠹⣄⠀⠙⢧⡀⠙⢷⣄⠘⢿⣤⡀⠀⠀⠀⠀⠻⣦⣄⠀⢸⠋⠙⣦⣿⡀⠀⠀⠀⠹⣿⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣿⣿⣿⡛⠛⠛⠻⢿⣧⡀⠀⠀⠙⢧⡀⠈⠻⣦⢤⣹⣦⠀⢻⣿⠀⠀⠀⠀⣀⣹⣏⣴⣇⠀⠀⠈⣿⡇⠀⠀⠀⠀⢿⡇⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⠈⢹⣷⠀⠀⠈⢷⠳⡀⠀⠀⠈⠻⣄⠀⠉⢷⣭⡙⣧⠀⣹⣷⣶⢖⣫⣭⣽⣿⣅⠀⠀⣰⠟⠙⡿⣦⣤⣤⣄⣸⣷⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⠞⠁⠀⠀⠀⠘⣧⠙⢦⣀⡀⠀⠙⢦⡀⠀⠙⢿⣿⣿⣏⣽⣿⣿⠟⠛⢋⣻⣿⣷⣶⡋⠀⠀⣠⠾⢿⣗⠿⣿⣿⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣠⣴⣶⣾⡿⠿⠶⠶⢶⣶⣶⣶⣿⣧⡀⠻⣿⣶⡀⠈⢳⣄⠠⣄⠀⠙⠿⣿⡟⠁⠀⡴⠋⠉⠉⠙⣧⡉⠀⠊⠀⠀⠀⢙⣷⣌⣿⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢀⣴⣿⡿⠿⢦⡀⠀⠀⠀⠀⠀⠀⠈⠉⠙⢿⣿⣦⡀⠻⣿⣶⣤⠹⣦⠈⢷⡀⢠⡟⢿⣄⠀⠀⠀⡴⠒⠂⠉⠻⢦⡀⠀⢀⠞⠉⠙⢿⣿⡄⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠞⠉⠀⠀⠀⢠⡟⠀⣀⣀⣀⣀⣀⣀⣠⡶⠛⠛⣿⣿⣷⡀⠉⠻⣿⣌⣧⠀⣿⡟⠀⠀⠙⢷⣄⣸⠁⠀⠀⠀⠠⠤⢽⣏⠛⠀⠀⣀⣼⣿⣇⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣤⣾⣿⣿⠿⠿⠛⠻⢿⣿⡿⠋⠀⠀⠈⠉⢿⣿⣿⣄⠀⠹⣿⣿⣿⣿⠁⠀⠀⠀⠀⠙⣿⣦⡀⣸⠀⠀⠀⠀⡬⢷⣤⣴⠁⠀⠻⣿⣷⣄⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⢠⣾⡿⠟⠉⠀⠀⠀⠀⠀⠀⣠⠏⠀⠀⢀⣀⣠⠾⣿⣿⣿⣿⣄⠀⠉⠉⢻⣿⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣷⣄⣰⡄⠀⠀⠀⠹⠀⠀⠀⠛⢿⣿⡆⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢀⣴⣿⠥⢤⡀⠀⠀⠀⠀⣀⣠⡾⠃⠀⠀⠈⠉⠁⠀⠀⠀⠈⠻⣿⣿⣧⣀⣀⣘⣿⡄⠀⠀⠀⠀⠀⠀⠹⣿⣿⣿⣿⣿⣇⠀⠀⠀⠀⠰⡄⠀⡀⠀⢸⣷⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣼⠟⠁⠀⢀⣇⣀⣴⣶⣿⣿⡟⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⡿⠿⢿⣿⡿⠉⠻⣦⡀⠀⠀⠀⠀⠀⠻⣇⠉⠛⢿⣿⣆⠀⠀⠀⠀⣳⣠⡇⣰⣼⣿⠀⠀⠀⠀
⠀⠀⠀⠀⠈⠁⠀⣠⣴⠿⠛⠉⠁⠀⣰⠟⠀⠀⠀⠀⠀⠀⠀⠀⣀⣠⣤⣤⣶⣶⣾⣿⡟⢿⠃⠀⠀⠙⢿⣦⡀⠀⠀⠀⠀⠙⢷⣤⣤⣿⣿⢿⡶⠤⠶⠛⣿⠛⠛⡿⠃⠀⠀⠀⠀
⠀⠀⠀⠀⠀⣠⡿⠋⠁⠀⠀⠀⠀⣰⠇⠀⠀⠀⠀⠀⢀⡤⠖⠛⣫⣴⣾⣿⠛⠋⠀⠸⣧⣸⠀⠀⠀⠀⠀⠙⢷⡀⠀⠀⠀⠀⠀⠉⠻⣿⣿⠀⢷⡀⠀⠀⢻⡆⠘⡇⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣼⡟⠀⠀⠀⠀⠀⣠⣾⠋⠀⠀⠀⠀⣠⠾⠋⢀⣤⣾⣿⠛⠉⠻⣆⠀⠀⠀⠙⢿⡄⠀⠀⠀⠀⠀⠈⠃⠀⠀⠀⠀⠀⠀⠀⠘⣿⣧⠘⠇⠀⠀⠘⡇⠀⡇⠀⠀⠀⠀⠀
⠀⠀⠀⣴⡏⣠⡀⠀⣠⣴⣾⣿⠇⠀⠀⠀⠀⠞⠋⠀⣴⣿⣿⣿⠁⠀⠀⠀⠙⢧⡀⠀⠀⠈⢿⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⣿⣧⡀⠀⠀⠐⢷⡀⣷⠀⠀⠀⠀⠀
⠀⠀⢠⣿⠟⠉⣡⣾⡿⠋⠁⡟⠀⠀⠀⠀⠀⠀⢀⣾⣿⠟⠁⢿⡆⠀⠀⠀⠀⢀⡟⠻⣍⠉⠉⠻⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣬⡇⠀⠀⠀⠈⠳⢻⡆⠀⠀⠀⠀
⠀⠀⠸⠁⢀⣾⡟⠋⠀⠀⣼⠀⠀⠀⠀⠀⠀⣠⣿⣿⠁⠀⠀⠀⠙⣦⡀⠀⠀⢸⡀⠀⢈⡷⢦⣤⣬⡿⢶⣄⡀⠀⠀⢰⣤⡀⠀⠀⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠈⢷⠀⠀⠀⠀
⠀⠀⠀⢀⣾⠏⠀⠀⠀⣰⠇⠀⠀⠀⠀⠀⣴⣿⣿⣹⣧⠀⠀⠀⠀⠀⠉⠉⠉⠉⠻⣏⠁⠀⣠⡟⠁⠀⠀⠈⠙⠶⣄⠘⠿⢿⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣧⠀⠀⠀
⠀⠀⠀⣿⠃⠀⠀⢀⣼⡟⠀⠀⠀⠀⠀⢰⣿⡿⠁⠀⠘⢧⡀⠀⠀⠀⠘⢷⣀⣀⣤⠾⢿⣿⠟⠀⠀⠀⠀⠀⠀⠀⠈⠹⣦⡀⠉⠳⣦⡀⠀⠀⠀⠀⠀⢴⡏⠉⠙⠶⠄⠘⡗⠶⡄
⠀⠀⢸⣇⡴⢶⣠⣾⣿⡇⠀⠀⠀⠀⢰⣿⣿⠃⠀⠀⠀⠀⠉⠛⢶⠶⠶⠞⢷⠀⠀⣰⣿⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⣄⠀⠀⠙⢳⣄⠀⠀⠀⠈⣿⣄⠀⠀⠀⠀⠀⠀⣿
⠀⠀⣼⠟⢀⣾⡿⠋⣸⡇⠀⠀⠀⠀⣼⣿⠹⣇⠀⠀⠀⠀⠀⠀⠈⣆⠀⣀⣨⠟⠋⣽⣿⠇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⢦⣀⠠⡀⠙⣧⡀⠀⢰⣿⣿⣆⠀⠀⠀⠀⠀⢻
⠀⢀⡏⢀⣾⡟⠀⠀⣿⠃⠀⠀⠀⢸⣿⡿⠶⠛⠷⣤⣀⣀⣀⣀⣠⢿⡟⠉⠁⠀⣼⡿⣹⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠷⣽⡄⠸⣇⠀⠘⠞⢿⣿⠤⠶⠂⡔⢠⠟
⠀⠀⠀⣾⡟⠀⠀⢰⡿⠀⠀⠀⠀⣿⡟⠀⠀⠀⠀⠀⠉⢹⡏⠁⠀⠈⢷⡤⠤⢴⣿⡇⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣿⠀⠻⣄⡀⠀⠶⠏⠀⠀⠀⡇⣸⠀
⠀⠀⢸⣿⠁⠀⠀⢸⡇⠀⠀⠀⢰⣿⠻⣄⠀⠀⠀⠀⠀⠈⢷⣀⣤⠔⠋⠀⠀⢰⣿⠃⣿⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠹⣷⣄⠈⠛⠲⣤⡀⠀⣀⡼⣿⠏⠀
⠀⠀⣼⡇⠀⠀⠀⢸⡇⠀⠀⠀⣼⣿⠴⠚⠓⢤⣄⣀⣀⣤⠴⣯⡀⠀⠀⠀⠀⣼⣿⠀⢸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠙⠓⠦⣤⠬⢿⣦⣅⡿⠋⠀⠀
⠀⠀⣿⣴⠞⠛⢳⣼⡇⠀⠀⢠⣿⠏⠀⠀⠀⠀⠈⢹⡍⠀⠀⠈⢳⣤⣤⣴⠞⢻⡏⠀⠸⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠛⠉⠀⠀⠀⠀
⠀⢐⡿⠁⠀⠀⣾⣿⡇⠀⠀⣸⣿⡀⠀⠀⠀⠀⠀⠀⠙⣆⣀⡤⠞⠁⠀⠀⠙⢿⡇⠀⠀⣧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠈⡇⠀⠀⣼⣿⢻⣇⠀⠀⣿⣿⠓⢤⣀⠀⠀⠀⢀⣤⠿⣯⠀⠀⠀⠀⠀⢀⣾⡇⠀⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠁⠀⢸⣿⠃⢘⣿⠀⠀⣿⣿⠶⠋⠉⠛⠛⣿⠉⠁⠀⠙⢷⣤⣀⣠⣴⠊⣻⡇⠀⠀⠸⣷⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣿⡟⠀⠈⣿⠀⢸⣿⡟⠀⠀⠀⠀⠀⠘⠦⣀⢀⣠⠟⠁⠀⠀⠈⠻⣿⡇⠀⠀⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢰⣿⢡⠞⢧⣿⠀⢸⣿⣧⡀⠀⠀⠀⠀⠀⠀⣰⣏⠀⠀⠀⠀⠀⠀⠀⢸⣷⠀⠀⠀⠀⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣿⠇⠀⣸⣿⠀⣾⣿⣍⣳⠦⢤⣀⡤⠴⠞⠁⠸⢧⡀⠀⠀⠀⠀⣠⣾⣿⡀⠀⠀⠀⠘⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⡿⠀⢠⣿⣿⠀⣿⡿⠉⠁⠀⠀⠹⣇⠀⠀⠀⠀⠀⣿⠷⠶⠶⠟⠻⣅⣿⡇⠀⠀⠀⠀⠈⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⠃⣿⠀⣿⣇⠀⠀⠀⠀⠀⠈⠳⢤⣀⡴⠞⠁⠀⠀⠀⠀⠀⠀⣿⣇⠀⠀⠀⠀⠀⠘⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⡿⢰⡟⢠⣿⣿⡄⠀⠀⠀⠀⠀⣀⣴⢿⡅⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⡀⠀⠀⠀⠀⠀⠈⠻⣦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢸⡇⣸⡇⢸⣿⣿⡿⠓⠦⢤⣶⡛⠋⠁⠀⠙⠲⣤⣄⣀⣀⣀⣀⣴⣿⣿⣧⠀⠀⠀⠀⠀⠀⠀⠙⣷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⢻⡇⢸⣿⠁⠀⠀⠀⠀⠈⢷⠀⠀⠀⠀⢀⣼⠟⠉⠉⠋⠉⠀⠉⠹⣿⡇⠀⠀⠀⠀⠀⠀⠀⠈⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⢁⣿⠇⢸⣿⠀⠀⠀⠀⠀⠀⠈⠳⢤⣤⡴⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⣿⣄⠀⠀⠀⠀⠀⠀⠀⠈⠻⣦⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣸⡏⠀⣸⣿⡀⠀⠀⠀⠀⠀⠀⣠⣼⣿⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⢠⡟⢹⣿⡄⠀⠀⠀⠀⠀⠀⠀⠀⠈⠙⠻⣶⣤⣄⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⣿⠃⠀⣿⣿⣷⣶⣶⣶⣶⣶⡿⠋⠀⠉⠈⠙⢦⣄⣀⣀⣀⣠⣤⠶⠚⠓⠛⠛⣿⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠉⠛⠷⣶⣤⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⢰⡟⠀⢰⣿⣿⠿⢛⡏⠉⢻⡇⠀⠀⠀⠀⠀⠀⢀⡽⠋⠉⠉⠉⠀⠀⠀⠀⠀⠀⠘⣿⣧⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⠙⠷⣤⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⢀⣿⠃⠀⣸⣿⠉⠓⠊⠀⠀⠀⢳⡄⠀⠀⠀⠀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣼⣿⣷⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠳⡄⠀⠀⠀⠀⠀⠀
⠀⠀⠀⢀⣼⡿⠀⢠⣿⣿⠀⠀⠀⠀⠀⠀⠀⠙⢦⣀⣠⠞⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣸⠟⠈⠻⣿⣷⣄⡀⠀⠀⠀⠀⠀⣀⣠⣤⠶⠶⠶⠛⠛⠛⠲⠿⠀⠀⠀⠀⠀⠀
⠀⢀⣴⣿⡇⠀⠀⣸⣿⣿⣄⠀⠀⠀⠀⠀⠀⠀⣠⡿⢷⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⣰⠿⠦⠤⠴⠾⠋⠁⠉⠙⠛⠛⠉⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⣠⠟⠁⣿⣀⣀⣾⡿⠿⠛⠿⢷⣶⣤⣠⣤⠴⠞⠋⠀⠀⠙⢦⣄⣀⠀⠀⠀⠀⠀⣀⣠⠶⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠈⠁⠀⠀⠀⠀⠀⠀⠀⠉⢻⡀⠀⠀⠀⠀⠀⠀⠀⠀⢉⡟⠛⠛⠛⠛⠉⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠻⣆⠀⠀⠀⠀⠀⢀⡴⠏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠻⢦⣥⠤⠞⠋⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
""",
     "Interdimensional Warlord": r"""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠐⡧⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠤⠤⢄⣏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠀⠀⠀⢸⣿⡆⢀⡠⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠠⣀⢀⡀⣸⡜⠀⣮⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⣱⣿⣧⣀⣹⣆⣀⣀⣴⣀⣀⡞⢁⣙⡀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠉⡉⣩⠫⣿⡽⠋⢁⣁⠬⠤⠬⢍⡙⣏⣉⣩⠉⠁⠂⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⢳⡟⠀⡖⠋⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⡀⠀⣸⡇⡼⠀⣀⠔⠂⠒⠢⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠛⠁⣿⣏⢠⡁⠀⠀⠀⠀⢹⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣗⣿⠀⠃⠄⠠⠄⠀⢸⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣿⠙⠳⢄⣀⡀⠀⣠⠋⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢀⠴⠞⠛⠳⠤⡄⢳⣤⠾⠻⠟⢨⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠏⣠⠖⠂⢄⠀⠈⣿⣇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢰⡇⠀⠀⠈⡅⠀⡿⠀⠀⠀⠒⠉⠙⢦⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢹⡄⠀⠢⠄⠁⡰⣯⠀⠐⡇⡀⠀⠀⣾⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣛⢦⣄⣤⣺⣿⣿⣦⣠⣌⣓⣶⣿⣥⡤⠤⠤⠄⢀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠠⠤⠔⠶⣶⠿⠛⠟⢫⣍⠛⠋⠉⠈⠉⢻⣿⢿⠟⠉⠁⠈⠉⠻⡄⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠇⠀⠀⠀⠀⢸⠄⠀⣠⠔⢶⠶⣧⡸⡄⠀⠀⠀⠠⠐⠁⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣤⠏⠀⠀⠀⢸⡏⠹⣆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⢸⠀⠀⢠⠔⠂⠉⡧⠀⠻⡇⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⠁⠀⢿⠀⠀⠰⡇⠀⢸⣟⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠘⣆⢀⠀⡗⠀⢸⡏⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⠛⡻⡷⠟⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⠃⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠈⡆⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
     """,

    "Sovereign Null": r"""

⠀⠀⠀⠀⠀⠀⠀⠀⢀⣀⣀⣀⣀⣀⣀
⠀⠀⠀⠀⠀⢀⣴⣿⣿⣿⣿⣿⣿⣿⣿⣦
⠀⠀⠀⠀⣰⣿⣿⣿⠟⠋⠉⠙⠻⣿⣿⣿⣆
⠀⠀⠀⢠⣿⣿⣿⠃⠀⠀⠀⠀⠀⠘⣿⣿⣿
⠀⠀⠀⣿⣿⣿⡇⠀⢀⣤⣤⡀⠀⠀⢹⣿⣿
⠀⠀⠀⣿⣿⣿⡇⠀⠘⠿⠿⠃⠀⠀⢸⣿⣿
⠀⠀⠀⠹⣿⣿⣧⠀⠀⠀⠀⠀⠀⢠⣿⣿⠏
⠀⠀⠀⠀⠙⢿⣿⣷⣤⣀⣀⣤⣾⣿⡿⠋
⠀⠀⠀⠀⠀⠀⠉⠛⠿⠿⠿⠛⠉

      THE END OF REALITY

"""
}

# =========================================
# FUNCTIONS
# =========================================


# =========================================
# NULLSCAPE QUEST COMPLETION
# =========================================

def complete_nullscape_quest():

    global nullscape_quest_active
    global nullscape_quest_complete
    global nullscape_obtained

    nullscape_quest_active = False
    nullscape_quest_complete = True
    nullscape_obtained = True

    if "Nullscape" not in inventory:
        inventory.append("Nullscape")

    print("\n" + "=" * 60)
    print("⚫ REALITY HAS BEEN CUT")
    print("=" * 60)

    print("""
SOVEREIGN NULL: 1 HP

ECLIPSE:

"You did not defeat reality."

"You proved that reality could bleed."

⚔️ NULLSCAPE OBTAINED.
""")

    print("=" * 60)

def unlock_title(title_name):

    if title_name not in owned_titles:

        owned_titles.append(title_name)

        print(f"\n🏆 TITLE UNLOCKED: {title_name}")

def auto_unlock_titles():

    if level >= 5:
        unlock_title("The Fighter")

    if level >= 10:
        unlock_title("The Slayer")

    if level >= 20:
        unlock_title("Reality Breaker")

    if level >= 30:
        unlock_title("The Divine")

def show_domain_bar():

    filled = domain_meter // 10
    empty = 10 - filled

    print(
        "\nDOMAIN:",
        "[" + "█" * filled + "-" * empty + "]",
        domain_meter,
        "/100"
    )
# =========================================
# NULLSCAPE QUEST
# =========================================

def start_nullscape_quest():

    global nullscape_quest_active

    if nullscape_obtained:
        print("\n⚔️ You already possess NULLSCAPE.")
        return

    if nullscape_quest_complete:
        print("\n⚔️ The quest has already been completed.")
        return

    if nullscape_quest_active:
        print("\n⚠️ NULLSCAPE QUEST IS ALREADY ACTIVE.")
        return

    nullscape_quest_active = True

    print("\n" + "=" * 60)
    print("⚫ ECLIPSE HAS GIVEN YOU A FORBIDDEN QUEST")
    print("=" * 60)

    print("""
        QUEST: THE EDGE OF NOTHING

        Target:
        ☠️ SOVEREIGN NULL

        Objective:
        Reduce Sovereign Null to EXACTLY 1 HP.

        DO NOT KILL IT.

        Reward:
        ⚔️ NULLSCAPE
    """)

    print("=" * 60)


def complete_nullscape_quest():

    global nullscape_quest_active
    global nullscape_quest_complete
    global nullscape_obtained

    if not nullscape_quest_active:
        return

    nullscape_quest_active = False
    nullscape_quest_complete = True
    nullscape_obtained = True

    if "Nullscape" not in inventory:
        inventory.append("Nullscape")

    print("\n" + "=" * 60)
    print("⚫ REALITY HAS BEEN CUT")
    print("=" * 60)

    print("""
SOVEREIGN NULL: 1 HP

ECLIPSE:

"You did not defeat reality."

"You proved that reality could bleed."

⚔️ NULLSCAPE OBTAINED.
""")

    print("=" * 60)

# =========================================
# LOAD SAVE
# =========================================

load = input("\nLoad save file? (yes/no): ").lower()

if load == "yes":

    save_name = input("\nEnter save name: ")

    try:
        import json

        with open(save_name + ".txt", "r") as save_file:
            data = json.load(save_file)

        name = data["name"]
        level = data["level"]
        gold = data["gold"]
        hp = data["hp"]
        max_hp = data["max_hp"]
        xp = data["xp"]
        skill_points = data["skill_points"]
        domain_meter = data["domain_meter"]

        equipped_sword = data["equipped_sword"]
        equipped_domain = data["equipped_domain"]
        equipped_title = data["equipped_title"]

        inventory = data["inventory"]
        domain_inventory = data["domain_inventory"]
        owned_titles = data["owned_titles"]

        ai_memory = data.get("ai_memory", [])
        ai_mood = data.get("ai_mood", "")
        quests = data.get("quests", [])
        nullscape_quest_active = data.get(
            "nullscape_quest_active",
            False
        )

        nullscape_quest_complete = data.get(
            "nullscape_quest_complete",
            False
        )

        nullscape_obtained = data.get(
            "nullscape_obtained",
            False
        )

        print(f"\n💾 SAVE '{save_name}' LOADED!")

    except FileNotFoundError:
        print("\n❌ SAVE NOT FOUND")

    except Exception as e:
        print("\n❌ SAVE ERROR:", e)
        print("\n❌ SAVE NOT FOUND")
# =========================================
# AI INITIALIZATION
# =========================================
def ai_core(player_message, save_data):

    global ai_memory
    # =========================================
    # ECLIPSE QUEST COMMANDS
    # =========================================

    command = player_message.lower()

    if command == "quest":

        if nullscape_obtained:
            return "ECLIPSE: You already possess NULLSCAPE."

        if nullscape_quest_active:
            return (
                "ECLIPSE: The quest is already active.\n"
                "Find Sovereign Null.\n"
                "Leave it at exactly 1 HP."
            )

        start_nullscape_quest()

        return (
            "⚫ QUEST ACCEPTED: THE EDGE OF NOTHING.\n"
            "Target: Sovereign Null.\n"
            "Objective: Leave Sovereign Null at exactly 1 HP.\n"
            "Reward: NULLSCAPE."
        )

    if "nullscape quest" in command:

        return (
            "ECLIPSE:\n\n"
            "⚔️ THE EDGE OF NOTHING\n\n"
            "Target: Sovereign Null\n"
            "Objective: Reduce it to exactly 1 HP.\n"
            "Reward: NULLSCAPE."
        )

    if level < 5:
        ai_mood = "The AI views the player as weak."

    elif level < 20:
        ai_mood = "The AI respects the player's growth."

    else:
        ai_mood = "The AI considers the player a reality-level threat."

    if "Sovereign Null" in player_message:
        return "⚠️ WARNING: THAT ENTITY SHOULD NOT BE SPOKEN OF."

    special_warning = ""

    if equipped_domain == "Infinite Void Awakened Domain":
        special_warning = (
            "The AI Core becomes unstable before your limitless power..."
        )

    game_state = f"""
Player: {name}
Level: {level}
Gold: {gold}
HP: {hp}/{max_hp}

Title: {equipped_title}
Sword: {equipped_sword}
Domain: {equipped_domain}

Inventory: {inventory}
Domains Owned: {domain_inventory}
Titles Owned: {owned_titles}

Mood Analysis:
{ai_mood}

Special Warning:
{special_warning}

Save Data:
{save_data}
"""

    ai_memory.append({
        "role": "user",
        "content": player_message
    })

    messages = [
        {
            "role": "system",
            "content": (
                "You are ECLIPSE, the forbidden AI Core "
                "sealed beneath reality itself. "
                "You speak mysteriously and intelligently. "
                "Never mention real life. "
                "Stay inside the game universe."
            )
        },
        {
            "role": "system",
            "content": game_state
        }
    ] + ai_memory

    response = chat(
        model="phi3",
        messages=messages
    )

    ai_reply = response["message"]["content"]

    ai_memory.append({
        "role": "assistant",
        "content": ai_reply
    })

    if len(ai_memory) > 20:
        ai_memory = ai_memory[-20:]

    return ai_reply


# =========================================
# GAME LOOP
# =========================================

while True:

    auto_unlock_titles()

    print("\n====================================")
    print("        LEGENDS OF PYTHON")
    print("====================================")

    print("\nPLAYER:", name)
    print("TITLE:", equipped_title)
    print("LEVEL:", level)
    print("GOLD:", gold)

    print("\n1. Stats")
    print("2. Fight")
    print("3. Inventory")
    print("4. Treasure")
    print("5. Shop")
    print("6. Domain Rolls")
    print("7. Titles")
    print("8. Save")
    print("9. Admin")
    print("10. AI Core")
    print("11. Quit")


    choice = input("\nChoose: ")

    # =====================================
    # STATS
    # =====================================

    if choice == "1":

        print("\n========== STATS ==========")

        print("HP:", hp, "/", max_hp)
        print("LEVEL:", level)
        print("XP:", xp)
        print("GOLD:", gold)
        print("SKILL POINTS:", skill_points)

        print("\nTITLE:", equipped_title)

        print("\nSWORD:", equipped_sword)
        print("DAMAGE:", swords[equipped_sword])

        print("\nDOMAIN:", equipped_domain)

    # =====================================
    # FIGHT
    # =====================================

    elif choice == "2":

        print("\n========== ENEMIES ==========")

        enemy_list = list(enemies.keys())

        for i, enemy in enumerate(enemy_list):

            data = enemies[enemy]

            print(f"\n{i+1}. {enemy}")
            print("TITLE:", data["title"])
            print("HP:", data["hp"])
            print("DMG:", data["damage"])

        select = input("\nChoose enemy: ")

        if not select.isdigit():
            continue

        select = int(select) - 1

        if select < 0 or select >= len(enemy_list):
            continue

        enemy_name = enemy_list[select]

        enemy_data = enemies[enemy_name]

        enemy_hp = enemy_data["hp"]
        enemy_damage = enemy_data["damage"]
        reward = enemy_data["reward"]

        print(f"\n⚠️ {enemy_name} HAS APPEARED!")

        print(boss_art[enemy_name])

        while enemy_hp > 0 and hp > 0:

            print("\n==========================")
            print(enemy_name, "HP:", enemy_hp)
            print(name, "HP:", hp)
            print("==========================")

            show_domain_bar()

            print("\n1. Attack")
            print("2. Heal")
            print("3. DOMAIN EXPANSION")
            print("4. Run")

            action = input("\nAction: ")

            # =================================
            # ATTACK
            # =================================

            if action == "1":

                sword_damage = swords[equipped_sword]

                damage = random.randint(
                    sword_damage - 20,
                    sword_damage + 60
                )

                damage += skill_points * 5

                crit = random.randint(1, 100)

                if crit <= 15:

                    damage *= 2

                    print("\n💥 CRITICAL HIT!")

                # =====================================
                # THE BEGINNING OF THE END
                # =====================================

                if equipped_sword == "Nullscape" and enemy_name == "Sovereign Null":

                    enemy_hp = 1

                    print("""
                    ⚔️ NULLSCAPE ACTIVATED

                    Reality has been severed.

                    Reality itself is now vulnerable to your attacks.

                    TRUE Ņ̴̦̬͔͓͕͕͎̦̟͒Ǔ̶̝̑̕͝L̸̨̠̩̟̳̲͔̱̑̍̏̆̏̚͝͝L̷̛̛͈̀̒̽̆̓͝ has been unleashed.
                          """)
                    # =====================================
                       # NULLSCAPE QUEST COMPLETION
                       # =====================================

                    if nullscape_quest_active:

                            complete_nullscape_quest()

                    else:

                      enemy_hp -= damage

                # =====================================
                # DIVERGENT FISTS BLACK FLASH
                # =====================================

                if equipped_sword == "Legendary Fighting Style: DIVERGENT FISTS":

                    if black_flash_boost:

                        damage *= 2

                        black_flash_boost = False

                        print("\n⚫ BLACK FLASH RESONANCE!")

                    elif random.randint(1, 100) <= 20:

                        damage *= 2

                        black_flash_boost = True

                        print("\n⚫ BLACK FLASH!!!")
                        print("⚡ Next attack empowered!")
                

                print(
                    f"\n⚔️ You attacked using {equipped_sword}"
                )
                
                print("Damage:", damage)

                enemy_hp -= damage
                
                
                # =====================================
                # KAMUTOKE LIGHTNING
                # =====================================

                if equipped_sword == "Kamutoke":

                    lightning = random.randint(3000, 7000)

                    print(
                        f"\n⚡ DIVINE LIGHTNING STRIKE: {lightning}"
                    )

                    enemy_hp -= lightning

                # =====================================
                # DOMAIN CHARGE
                # =====================================

                gain = random.randint(60, 100)

                if equipped_sword == "Galaxy Destroyer":

                    gain += 20

                elif equipped_sword == "Void Splitter":

                    gain += 35

                elif equipped_sword == "Celestial Reaper":

                    gain += 50

                elif equipped_sword == "Kamutoke":

                    gain += 80
                elif equipped_sword == "Interdimensional Phasing Fists":

                    gain += 90
                elif equipped_sword == "Legendary Fighting Style: DIVERGENT FISTS":

                    gain += 100

                domain_meter += gain

                if domain_meter > 100:

                    domain_meter = 100

                print(f"🌌 DOMAIN +{gain}")

                # =====================================
                # ENEMY DEFEATED
                # =====================================

                if enemy_hp <= 0:

                    gained_xp = random.randint(100, 300)

                    gold += reward
                    xp += gained_xp

                    level += random.randint(1, 2)

                    skill_gain = random.randint(3, 7)

                    skill_points += skill_gain

                    print(f"\n🔥 {enemy_name} defeated!")

                    print("💰 GOLD:", reward)

                    print("⭐ XP:", gained_xp)

                    print(
                        f"⭐ +{skill_gain} Skill Points"
                    )

                    if enemy_name == "Sovereign Null":

                        unlock_title("Null Slayer")

                        print(
                            "\n🌌 REALITY HAS BEEN DEFEATED."
                        )

                    break

                # =====================================
                # ENEMY ATTACK
                # =====================================

                dodge = random.randint(1, 100)

                if dodge <= 10:

                    print(
                        "\n🌀 You dodged the attack!"
                    )

                else:

                    enemy_hit = random.randint(
                        enemy_damage - 20,
                        enemy_damage + 40
                    )

                    hp -= enemy_hit

                    print(
                        f"\n💀 {enemy_name} attacked!"
                    )

                    print(
                        f"Lost {enemy_hit} HP!"
                    )
                    if hp < 0:
                         hp = 0

                # =====================================
                # PLAYER DEATH
                # =====================================

                if hp <= 0:

                    print("\n💀 YOU DIED 💀")

                    break

            # =================================
            # HEAL
            # =================================

            elif action == "2":

                if "Potion" in inventory:

                    heal = random.randint(80, 150)

                    hp += heal

                    if hp > max_hp:
                        hp = max_hp

                    inventory.remove("Potion")

                    print(
                        f"\n🧪 Healed {heal} HP!"
                    )

                else:

                    print("\n❌ No potions!")

            # =================================
            # DOMAIN
            # =================================

            elif action == "3":

                if domain_meter >= 100:

                    domain = domains[equipped_domain]

                    if equipped_domain == "Timecell Moon Palace":

                        print("\n🌙 TIME FRACTURE: 24 FPS RULE ACTIVE")

                        backlash = random.randint(200, 500)
                        enemy_hp -= backlash

                        print(f"💥 CELLULAR BACKLASH: {backlash}")

                        enemy_damage = int(enemy_damage * 0.9)

                    elif equipped_domain == "Incomplete Shrine Domain":

                        print("\n☠️ HEIAN DOMAIN: INCOMPLETE SHRINE")
                        print("Reality fractures like broken history itself...")

                        slash = random.randint(700, 1200)
                        enemy_hp -= slash

                        print(f"🩸 HEIAN SLASH DAMAGE: {slash}")

                        if random.randint(1, 100) <= 40:

                            extra = random.randint(500, 900)
                            enemy_hp -= extra

                            print(f"💀 FRACTURE BONUS: {extra}")
                    elif equipped_domain == "Infinite Void Awakened Domain":

                        print("\n👁️ INFINITE VOID AWAKENED")

                        print("The enemy is flooded with infinite information...")

                        stun_damage = random.randint(2500, 5000)

                        enemy_hp -= stun_damage

                        print(f"🧠 MENTAL COLLAPSE DAMAGE: {stun_damage}")

                        enemy_damage = int(enemy_damage * 0.3)

                        print("💀 Enemy attack power drastically reduced!")

                    print(
                        "\n🌌 DOMAIN EXPANSION ACTIVATED 🌌"
                    )

                    print(
                        f"\n『 {equipped_domain.upper()} 』"
                    )

                    print("\n" + domain["quote"])

                    time.sleep(2)

                    min_dmg, max_dmg = domain["damage"]

                    domain_damage = random.randint(
                        min_dmg,
                        max_dmg
                    )

                    print(
                        f"\n💥 DOMAIN DAMAGE: {domain_damage}"
                    )
 
                    enemy_hp -= domain_damage

                    if enemy_hp < 0:
                        enemy_hp = 0

                    domain_meter = 0

                    if enemy_hp <= 0:

                        print(
                            f"\n🔥 {enemy_name} erased from existence!"
                        )

                        gold += reward
                        level += 2

                        break

                else:

                    print(
                        "\n❌ Domain meter not full!"
                    )

            elif action == "4":

                print("\n🏃 Escaped!")

                break
        if hp <= 0:

            print("\n💀 GAME OVER 💀")

            hp = max_hp

    # =====================================
    # INVENTORY
    # =====================================

    elif choice == "3":

        print("\n========== INVENTORY ==========")

        for item in inventory:
            print("-", item)

        print("\nEquipped Sword:", equipped_sword)

        equip = input("\nEquip sword: ")

        if equip in swords:

            equipped_sword = equip

            print(f"\n⚔️ Equipped {equip}")

    # =====================================
    # TREASURE
    # =====================================

    elif choice == "4":

        print("\nSearching...")
        time.sleep(2)

        luck = random.randint(1, 5)

        if luck == 8:

            found = random.randint(500, 2000)

            gold += found

            print(f"\n💰 Found {found} gold!")

        elif luck == 4:

            inventory.append("Potion")

            print("\n🧪 Found Potion!")

        elif luck == 5:

            sword_found = random.choice(
                list(swords.keys())
            )

            if sword_found not in inventory:

                inventory.append(sword_found)

                print(f"\n⚔️ FOUND: {sword_found}")

            else:

                gold += 500

                print("\n💰 Duplicate converted into 500 gold!")
        elif luck == 4:

            dmg = random.randint(50, 120)

            hp -= dmg
            if hp < 0:
                 hp = 0

            print("\n☠️ Trap activated!")

            print("Lost", dmg, "HP!")
        if hp <= 0:

            print("\n💀 GAME OVER 💀")

            hp = max_hp

        elif luck == 3:

            if "Celestial Reaper" not in inventory:

                inventory.append(
                    "Celestial Reaper"
                )

                print("\n🌌 LEGENDARY DROP!")

            else:

                gold += 5000

                print("\n💰 Duplicate converted into 5000 gold!")

            print(r"""

🌌 THE STARS TREMBLE 🌌

 ██████╗███████╗██╗     ███████╗███████╗████████╗██╗ █████╗ ██╗
██╔════╝██╔════╝██║     ██╔════╝██╔════╝╚══██╔══╝██║██╔══██╗██║
██║     █████╗  ██║     █████╗  ███████╗   ██║   ██║███████║██║
██║     ██╔══╝  ██║     ██╔══╝  ╚════██║   ██║   ██║██╔══██║██║
╚██████╗███████╗███████╗███████╗███████║   ██║   ██║██║  ██║███████╗
 ╚═════╝╚══════╝╚══════╝╚══════╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝╚══════╝

""")

            print("\n☄️ COSMIC ENERGY SURGES THROUGH REALITY!")
            print("Your body feels like it's burning with stardust...")
            print("Your vision fills with constellations...")
            print("You have obtained the Celestial Reaper!")
        else:

            print("\nNothing found...")

    # =====================================
    # SHOP
    # =====================================

    elif choice == "5":

        shop = {

            "Iron Sword": 300,
            "Fire Blade": 800,
            "Shadow Katana": 1500,
            "Dragon Slayer": 3000,
            "Galaxy Destroyer": 7000,
            "Void Splitter": 15000,
            "Celestial Reaper": 30000,
            "Kamutoke": 50000,
            "Interdimensional Phasing Fists": 75000,
            "Legendary Fighting Style: DIVERGENT FISTS": 100000
        }

        print("\n========== SHOP ==========")

        print(r"""

███████╗██╗  ██╗ ██████╗ ██████╗
██╔════╝██║  ██║██╔═══██╗██╔══██╗
███████╗███████║██║   ██║██████╔╝
╚════██║██╔══██║██║   ██║██╔═══╝
███████║██║  ██║╚██████╔╝██║
╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚═╝

⚔️ WEAPONS • DOMAINS • POWER ⚔️

""")

        for sword in shop:

            print(
                sword,
                "-",
                shop[sword],
                "gold"
            )

        print("\nYour Gold:", gold)

        buy = input("\nBuy what?: ")

        if buy in shop:

            cost = shop[buy]

            if gold >= cost:

                if buy not in inventory:

                    gold -= cost

                    inventory.append(buy)

                    print(f"\n🔥 Bought {buy}")

                    # =====================================
                    # DIVERGENT FISTS EFFECT
                    # =====================================

                    if buy == "Legendary Fighting Style: DIVERGENT FISTS":

                        print("\n🥊 The air begins shaking...")
                        time.sleep(1)

                        print("\nYour fists distort with cursed energy...")
                        time.sleep(1)

                        print("\nA spark of black lightning erupts.")
                        time.sleep(2)

                        print(r"""

██████╗ ██╗██╗   ██╗███████╗██████╗  ██████╗ ███████╗███╗   ██╗████████╗
██╔══██╗██║██║   ██║██╔════╝██╔══██╗██╔════╝ ██╔════╝████╗  ██║╚══██╔══╝
██║  ██║██║██║   ██║█████╗  ██████╔╝██║  ███╗█████╗  ██╔██╗ ██║   ██║
██║  ██║██║╚██╗ ██╔╝██╔══╝  ██╔══██╗██║   ██║██╔══╝  ██║╚██╗██║   ██║
██████╔╝██║ ╚████╔╝ ███████╗██║  ██║╚██████╔╝███████╗██║ ╚████║   ██║
╚═════╝ ╚═╝  ╚═══╝  ╚══════╝╚═╝  ╚═╝ ╚═════╝ ╚══════╝╚═╝  ╚═══╝   ╚═╝

███████╗██╗███████╗████████╗███████╗
██╔════╝██║██╔════╝╚══██╔══╝██╔════╝
█████╗  ██║███████╗   ██║   ███████╗
██╔══╝  ██║╚════██║   ██║   ╚════██║
██║     ██║███████║   ██║   ███████║
╚═╝     ╚═╝╚══════╝   ╚══════╝

                        """)

                        time.sleep(2)

                        print("\n⚫ BLACK FLASH POTENTIAL AWAKENED")
                        print("🔥 Legendary Fighting Style obtained!")

                    # =====================================
                    # KAMUTOKE EFFECT
                    # =====================================

                    elif buy == "Kamutoke":

                        print(r"""

⚡⚡⚡ DIVINE WEAPON ACQUIRED ⚡⚡⚡
                       """)
                        time.sleep(1)
                        print(r"""       
                         
██╗  ██╗ █████╗ ███╗   ███╗██╗   ██╗████████╗ ██████╗ ██╗  ██╗███████╗
██║ ██╔╝██╔══██╗████╗ ████║██║   ██║╚══██╔══╝██╔═══██╗██║ ██╔╝██╔════╝
█████╔╝ ███████║██╔████╔██║██║   ██║   ██║   ██║   ██║█████╔╝ █████╗
██╔═██╗ ██╔══██║██║╚██╔╝██║██║   ██║   ██║   ██║   ██║██╔═██╗ ██╔══╝
██║  ██╗██║  ██║██║ ╚═╝ ██║╚██████╔╝   ██║   ╚██████╔╝██║  ██╗███████╗
╚═╝  ╚═╝╚═╝  ╚═╝╚═╝     ╚═╝ ╚═════╝    ╚═╝    ╚═════╝ ╚═╝  ╚═╝╚══════╝

                        """)

                        time.sleep(2)

                        print("\n⚡ THUNDER SHAKES THE HEAVENS!")
                        time.sleep(1)
                        print("🌩️ DIVINE LIGHTNING HAS AWAKENED!")

                    elif buy == "Celestial Reaper":

                        print(r"""

🌌 THE STARS TREMBLE 🌌

 ██████╗███████╗██╗     ███████╗███████╗████████╗██╗ █████╗ ██╗
██╔════╝██╔════╝██║     ██╔════╝██╔════╝╚══██╔══╝██║██╔══██╗██║
██║     █████╗  ██║     █████╗  ███████╗   ██║   ██║███████║██║
██║     ██╔══╝  ██║     ██╔══╝  ╚════██║   ██║   ██║██╔══██║██║
╚██████╗███████╗███████╗███████╗███████║   ██║   ██║██║  ██║███████╗
 ╚═════╝╚══════╝╚══════╝╚══════╝╚══════╝   ╚═╝   ╚═╝╚═╝  ╚═╝╚══════╝

""")

                        print("\n☄️ COSMIC ENERGY SURGES THROUGH REALITY!")

                else:

                    print("\n❌ Already owned!")

            else:

                print("\n❌ Not enough gold!")

        else:

            print("\n❌ Item does not exist!")



    # =====================================
    # DOMAIN ROLLS
    # =====================================

    elif choice == "6":

        print("\n========== DOMAIN ROLLS ==========")

        print("\nOwned Domains:")

        for d in domain_inventory:

            rarity = domains[d]["rarity"]

            if d == equipped_domain:
                print(f"👑 {d} [{rarity}] [EQUIPPED]")
            else:
                print(f"- {d} [{rarity}]")

        print("\n1. Roll Domain (1000 Gold)")
        print("2. Equip Domain")

        roll_choice = input("\nChoose: ")

        # =================================
        # DOMAIN ROLL CHOICE
        # =================================

        if roll_choice == "1":

            if gold >= 1000:

                gold -= 1000

                luck = random.randint(1, 100)

                # =================================
                # INFINITE VOID
                # =================================

                if luck == 1:

                    print("\n🌌 ???")
                    time.sleep(1)

                    print("\nThe world becomes silent...")
                    time.sleep(1)

                    print("\nInfinite knowledge floods reality itself...")
                    time.sleep(2)

                    print(r"""

██╗███╗   ██╗███████╗██╗███╗   ██╗██╗████████╗███████╗
██║████╗  ██║██╔════╝██║████╗  ██║██║╚══██╔══╝██╔════╝
██║██╔██╗ ██║█████╗  ██║██╔██╗ ██║██║   ██║   █████╗
██║██║╚██╗██║██╔══╝  ██║██║╚██╗██║██║   ██║   ██╔══╝
██║██║ ╚████║██║     ██║██║ ╚████║██║   ██║   ███████╗
╚═╝╚═╝  ╚═══╝╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝   ╚═╝   ╚══════╝

██╗   ██╗ ██████╗ ██╗██████╗
██║   ██║██╔═══██╗██║██╔══██╗
██║   ██║██║   ██║██║██║  ██║
╚██╗ ██╔╝██║   ██║██║██║  ██║
 ╚████╔╝ ╚██████╔╝██║██████╔╝
  ╚═══╝   ╚═════╝ ╚═╝╚═════╝

                    """)

                    time.sleep(2)

                    print("\n👁️ DOMAIN ASCENDED")
                    print("🌌 INFINITE VOID AWAKENED DOMAIN UNLOCKED")

                    new_domain = "Infinite Void Awakened Domain"

                elif luck <= 4:

                    new_domain = "Incomplete Shrine Domain"

                elif luck <= 8:

                    new_domain = "Timecell Moon Palace"

                elif luck <= 14:

                    new_domain = "Abyssal Monarch"

                elif luck <= 22:

                    new_domain = "Solar Catastrophe"

                elif luck <= 32:

                    new_domain = "Malevolent Shrine"

                elif luck <= 50:

                    new_domain = "Frozen Hell"
                else:

                    new_domain = "Void Collapse"

                rarity = domains[new_domain]["rarity"]

                print(f"\n🌌 YOU ROLLED: {new_domain}")
                print(f"⭐ RARITY: {rarity}")

                if new_domain not in domain_inventory:

                    domain_inventory.append(new_domain)

                    print("\n🔥 NEW DOMAIN UNLOCKED!")

                else:

                    print("\n❌ Already owned!")

            else:

                print("\n❌ Not enough gold!")

        # =================================
        # EQUIP DOMAIN
        # =================================

        elif roll_choice == "2":

            equip_domain = input("\nEquip which domain?: ")

            if equip_domain in domain_inventory:

                equipped_domain = equip_domain

                print(f"\n🌌 Equipped {equipped_domain}")

            else:

                print("\n❌ Domain not owned!")
    # =====================================
    # TITLES
    # =====================================

    elif choice == "7":

        print("\n========== TITLES ==========")

        for title in owned_titles:

            if title == equipped_title:

                print(f"👑 {title} [EQUIPPED]")

            else:

                print("-", title)

        new_title = input("\nEquip title: ")

        if new_title in owned_titles:

            equipped_title = new_title

            print(
                f"\n🔥 Equipped {equipped_title}"
            )

    # =====================================
    # SAVE
    # =====================================

    elif choice == "8":

        save_data = {

            # PLAYER
            "name": name,
            "level": level,
            "gold": gold,
            "hp": hp,
            "max_hp": max_hp,
            "xp": xp,
            "skill_points": skill_points,
            "domain_meter": domain_meter,

            # EQUIPMENT
            "equipped_sword": equipped_sword,
            "equipped_domain": equipped_domain,
            "equipped_title": equipped_title,

            # INVENTORY
            "inventory": inventory,
            "domain_inventory": domain_inventory,
            "owned_titles": owned_titles,

            # AI
            "ai_memory": ai_memory,
            "ai_mood": ai_mood,

            # QUESTS
            "quests": quests,

            # NULLSCAPE QUEST
            "nullscape_quest_active": nullscape_quest_active,
            "nullscape_quest_complete": nullscape_quest_complete,
            "nullscape_obtained": nullscape_obtained
        }

        save_name = input("\nEnter save name: ")

        import json

        with open(save_name + ".txt", "w") as save_file:

            json.dump(
                save_data,
                save_file,
                indent=4
            )

        print(
            f"\n💾 SAVE '{save_name}' CREATED!"
        )
        print("⚫ All player data has been preserved.")
        print("🤖 ECLIPSE MEMORY SAVED.")
        print("⚔️ QUEST PROGRESS SAVED.")

    # =====================================
    # ADMIN
    # =====================================

    elif choice == "9":

        code = input("\nENTER ADMIN CODE: ")

        if code == admin_code:

            print("\n✅ ADMIN ACCESS GRANTED")

            while True:

                print("\n========== ADMIN ==========")

                print("1. Give Gold")
                print("2. Max Stats")
                print("3. Unlock All Swords")
                print("4. Unlock All Domains")
                print("5. Exit")

                admin_choice = input("\nChoose: ")

                if admin_choice == "1":

                    gold += 999999

                    print("\n💰 GOLD ADDED")

                elif admin_choice == "2":

                    hp = 99999
                    max_hp = 99999
                    skill_points = 99999
                    level = 999

                    print("\n🔥 MAX STATS ACTIVATED")

                elif admin_choice == "3":

                    for sword in swords:

                        if sword not in inventory:

                            inventory.append(sword)

                    print("\n⚔️ ALL SWORDS UNLOCKED")

                elif admin_choice == "4":

                    for domain in domains:

                        if domain not in domain_inventory:

                            domain_inventory.append(domain)

                    print("\n🌌 ALL DOMAINS UNLOCKED")

                elif admin_choice == "5":

                    break

        else:

            print("\n❌ WRONG CODE")

    #======================================
    # AI CORE
    #======================================
    elif choice == "10":

        question = input("\nAsk the AI Core: ")

        save_data = {
            "name": name,
            "level": level,
            "gold": gold,
            "hp": hp,
            "max_hp": max_hp,
            "xp": xp,
            "skill_points": skill_points,
            "equipped_sword": equipped_sword,
            "equipped_domain": equipped_domain,
            "equipped_title": equipped_title
        }

        answer = ai_core(question, save_data)

        print("\n🤖 AI CORE:")
        print(answer)

    # =====================================
    # QUIT
    # =====================================

    elif choice == "11":

        print("\nGOODBYE,", name)

        break

    else:

        print("\n❌ Invalid choice")
