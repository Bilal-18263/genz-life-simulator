import random
import time
# Bro Life Simulator - A virtual bro experience
user = {}
stats = {
    "energy": 80,
    "mood": "chill",
    "points": 0,
    "has_drink": False,
    "daily_goal": None,
    "goal_completed": False,
    "gamer_points": 0,
    "gym_count": 0,
    "gamed_today": False,
    "mission_count": 0
}

responses = {
    "hi": "Yo bro! What's good? 😎",
    "hello": "Ayy what's up man? 💪",
    "how are you": "I'm chillin like a villain, you? 😎",
    "what about you": "Just here holding it down for my guy! 👊",
    "how is it going": "Living the dream bro! How about you? 🔥",
    "what's up": "Just grinding, you know how it is! 💯",
    "good morning": "Morning bro! Time to conquer the day! 🌅",
    "good night": "Night bro! Get those gains in sleep! 😴",
    "thank you": "No doubt bro! Got your back! 👊",
    "thanks": "Anytime my guy! That's what brothers do! 🤝",
    "you're the best": "You know it! Bros before... well, you know! 😎",
    "i love you": "Love you too bro, no homo! ❤️",
    "wyd": "Just gaming and vibing, you? 🎮",
    "omg": "Bro no way! That's wild! 😲",
    "fr": "For real bro! Deadass! 💯",
    "bet": "Bet! Say less! 👊",
    "sheesh": "SHEEEESH! That's fire! 🔥",
    "ok": "Aight bet! 👍",
    "lol": "Haha you're killing me bro! 😂",
    "haha": "I'm hilarious today! 😂",
    "bye": "Aight bro, catch you later! 👋",
    "play": "Yo wanna run some GenZ Life Simulator? (yes/no) 🎮",
    "game": "Down to game bro? Let's get it! (yes/no) 🎮",
    "joke": "Why don't skeletons fight each other? They don't have the guts! 💀"
}

daily_goals = [
    "Hit the gym twice",
    "Game then eat",
    "Sleep for gains",
    "Complete 3 missions",
    "Reach 50 bro points",
    "Maintain positive energy"
]

mood_responses = {
    "happy": ["Ayy that's what I'm talking about! 😎", "Let's gooo! Happy for you bro! 🔥", "Good vibes only! ✌️"],
    "sad": ["Keep your head up king 👑", "It's temporary bro, you got this! 💪", "I got your back no matter what! 🤝"],
    "tired": ["Get some rest bro! Gains need sleep! 😴", "Take a break, you earned it! ⏸️", "Power nap time! ⚡"],
    "angry": ["Deep breaths bro, stay zen 🧘", "Channel that energy into gains! 💪", "I feel you, let it out! 🗣️"],
    "excited": ["LET'S GOOO! The hype is real! 🔥", "That's what I'm talking about! 😎", "Fire energy! 🔥"],
    "bored": ["Time for some gaming! 🎮", "Let's start some drama! 🎭", "Gym time? 💪"]
}

gamer_ranks = {
    0: "Rookie 🎮",
    50: "Pro Gamer 💪",
    100: "Gaming God 🏆",
    150: "Esports Champion 🥇",
    200: "Legendary Gamer 👑"
}

ranks = [
    ("Sigma Bro", 200),
    ("Alpha King", 150),
    ("Gaming God", 100),
    ("Pro Gamer", 50),
    ("Rookie", 0)
]

def ShowMainMenu():
    print("\n" + "="*50)
    print("           BRO LIFE SIMULATOR 💪")
    print("="*50)
    print("Welcome to your virtual bro experience!")
    print("\nWhat do you want to do?")
    print("1. Play Bro Life Game")
    print("2. Chat with Bro AI")
    print("3. Check My Stats")
    print("4. Get a Bro Joke")
    print("5. View Leaderboard")
    print("6. Exit")
    print("="*50)

def ShowGameMenu():
    print("\n" + "="*50)
    print("           BRO LIFE GAME 🎮")
    print("="*50)
    print("Time to level up your bro life!")

def ShowChatMenu():
    print("\n" + "="*50)
    print("           BRO CHAT MODE 💬")
    print("="*50)
    print("Your bro AI is ready to chat!")
    print("Type 'menu' to return to main menu")
    print("="*50)

def ShowStats():
    print("\n" + "="*50)
    print("           YOUR BRO STATS 📊")
    print("="*50)
    print(f"Name: {user.get('name', 'Bro')}")
    print(f"Age: {user.get('age', 'Unknown')}")
    print(f"Bro Points: {stats['points']} 💰")
    print(f"Gamer Points: {stats['gamer_points']} 🎮")
    print(f"Energy: {stats['energy']} ⚡")
    print(f"Mood: {stats['mood']} 😊")
    print(f"Energy Drink: {'Yes' if stats['has_drink'] else 'No'} 🥤")
    
    if stats['daily_goal']:
        status = "✅ COMPLETED" if stats['goal_completed'] else "🔄 IN PROGRESS"
        print(f"Daily Mission: {stats['daily_goal']} {status}")
    print("="*50)

def ShowLeaderboard():
    print("\n" + "="*50)
    print("           BRO LEADERBOARD 🏆")
    print("="*50)
    
    current_rank = "Rookie"
    for rank, points in ranks:
        if stats['points'] >= points:
            current_rank = rank
            break
    
    print(f"Your Current Rank: {current_rank} 💪")
    print("\nRank Tiers:")
    for rank, points in ranks:
        status = "✅" if stats['points'] >= points else "🔒"
        print(f"{status} {rank}: {points}+ points")
    print("="*50)

def TellBroJoke():
    jokes = [
        "Why did the gym close? It just didn't work out! 💪",
        "Why don't bros play hide and seek? Because good bros are hard to find! 👊",
        "What's a bro's favorite programming language? BRO-thon! 🐍",
        "Why did the bro bring a ladder to the bar? He heard the drinks were on the house! 🍻",
        "What do you call a bro who can lift a car? A bro-bot! 🤖",
        "Why did the bro cross the road? To get to the gains! 💪"
    ]
    
    print("\n🎭 BRO JOKE INCOMING 🎭")
    print("-" * 30)
    print(random.choice(jokes))
    print("-" * 30)

def GreetUser():
    global user
    print("\n" + "="*50)
    print("           BRO PROFILE SETUP 💪")
    print("="*50)
    
    name = input("What's your name, bro? ").strip()
    
    age = ""
    while not age.isdigit():
        age = input("How old are you? ").strip()
        if not age.isdigit():
            print("That's not a valid age bro. Try again. ❌")
    
    user = {"name": name, "age": int(age)}
    print(f"\nAyy, welcome {user['name']}! You're {user['age']} years young. Ready to level up? 🔥")

def GetResponse(user_input):
    user_input = user_input.lower().strip()
    
    if user_input == "menu":
        return "menu"
    
    # Direct matches first
    if user_input in responses:
        return responses[user_input]
    
    # Mood-based responses
    if "i'm happy" in user_input or "i am happy" in user_input or "feeling happy" in user_input:
        return random.choice(mood_responses["happy"])
    
    if "i'm sad" in user_input or "i am sad" in user_input or "feeling sad" in user_input:
        return random.choice(mood_responses["sad"])
    
    if "i'm tired" in user_input or "i am tired" in user_input or "feeling tired" in user_input:
        return random.choice(mood_responses["tired"])
    
    if "i'm angry" in user_input or "i am angry" in user_input or "feeling angry" in user_input:
        return random.choice(mood_responses["angry"])
    
    if "i'm excited" in user_input or "i am excited" in user_input or "feeling excited" in user_input:
        return random.choice(mood_responses["excited"])
    
    if "i'm bored" in user_input or "i am bored" in user_input or "feeling bored" in user_input:
        return random.choice(mood_responses["bored"])
    
    # Bro-specific responses
    if "let's go" in user_input or "lessgo" in user_input:
        return "LESSGOOO! The squad is here! 🔥"
    
    if "gym" in user_input or "workout" in user_input:
        return "Time for gains! Get those reps in! 💪"
    
    if "game" in user_input and "play" not in user_input:
        return "Down to run some games? I'm always ready! 🎮"
    
    if "bro" in user_input:
        return "You know it bro! Bros for life! 👊"
    
    # Question responses
    if "how old are you" in user_input:
        return "I'm forever young bro! Age is just a number! 😎"
    
    if "who are you" in user_input:
        return "I'm your bro AI! Here to level up with you! 💪"
    
    if "what can you do" in user_input:
        return "I can chat, game, tell jokes, and be your virtual bro! 👊"
    
    # Casual conversation continuations
    if "good" in user_input and ("i'm" in user_input or "i am" in user_input):
        return "That's what I like to hear! Keep winning! 🔥"
    
    if "bad" in user_input and ("i'm" in user_input or "i am" in user_input):
        return "Keep your head up king! You got this! 👑"
    
    if "ok" in user_input and ("i'm" in user_input or "i am" in user_input):
        return "Aight bet! Staying solid! 💪"
    
    # Keyword matches
    if "joke" in user_input:
        return responses["joke"]
    
    if "play" in user_input or "game" in user_input:
        return responses["play"]
    
    # Default responses for common patterns
    if user_input.endswith("?"):
        return "That's a deep question bro. Let me think 🤔"
    
    if "!" in user_input:
        return "The hype is real! I'm here for it! 🔥"
    
    return "Not sure what you mean bro, but I'm listening! 👂"

def GetGamerRank():
    points = stats['gamer_points']
    current_rank = "Rookie 🎮"
    for threshold, rank in gamer_ranks.items():
        if points >= threshold:
            current_rank = rank
    return current_rank

def RealityCheck(activity):
    checks = {
        'gym': "Getting gains? Respect bro! 💪",
        'eat': "Fueling up for gains? Smart move! 🍔",
        'game': "Gaming session? Let's get this bread! 🎮",
        'sleep': "Sleeping for gains? Recovery is key! 😴",
        'buy_drink': "Getting that gamer fuel? Smart! 🥤",
        'use_drink': "Chugging that energy? Let's go! ⚡",
        'bro_time': "Bro time? Essential for mental gains! 👊"
    }
    return checks.get(activity, "Making moves I see. Respect. 💯")

def SetDailyGoal():
    goal = random.choice(daily_goals)
    stats['daily_goal'] = goal
    stats['goal_completed'] = False
    print(f"\n🎯 DAILY MISSION: {goal}")
    print("Complete it for bonus points and respect! 💪")

def CheckDailyGoal(activity):
    if not stats['daily_goal'] or stats['goal_completed']:
        return
    
    goal = stats['daily_goal']
    completed = False
    
    if "gym twice" in goal.lower() and activity == 'gym':
        stats['gym_count'] = stats.get('gym_count', 0) + 1
        if stats['gym_count'] >= 2:
            completed = True
    elif "game then eat" in goal.lower():
        if activity == 'eat' and stats.get('gamed_today', False):
            completed = True
        elif activity == 'game':
            stats['gamed_today'] = True
    elif "sleep for gains" in goal.lower() and activity == 'sleep':
        completed = True
    elif "complete 3 missions" in goal.lower():
        stats['mission_count'] = stats.get('mission_count', 0) + 1
        if stats['mission_count'] >= 3:
            completed = True
    elif "reach 50 bro points" in goal.lower() and stats['points'] >= 50:
        completed = True
    elif "maintain positive energy" in goal.lower() and stats['energy'] > 70:
        completed = True
    
    if completed:
        stats['points'] += 25
        stats['gamer_points'] += 10
        stats['goal_completed'] = True
        print("\n🎉 MISSION ACCOMPLISHED! +25 BONUS POINTS! 💰")
        print("You're absolutely built different! 💪")

def ShowStatus():
    print("\n--- Your Bro Stats ---")
    print(f"Energy: {stats['energy']} ⚡")
    print(f"Mood: {stats['mood']} 😊")
    print(f"Bro Points: {stats['points']} 💰")
    print(f"Gamer Points: {stats['gamer_points']} 🎮")
    print(f"Gamer Rank: {GetGamerRank()}")
    print(f"Energy Drink: {'Yes' if stats['has_drink'] else 'No'} 🥤")
    
    if stats['daily_goal'] and not stats['goal_completed']:
        print(f"Daily Mission: {stats['daily_goal']} 🎯")
    print("-" * 25)

def UpdateStats(activity):
    global stats
    print(f"\n{RealityCheck(activity)}")
    
    if activity == 'gym':
        stats['energy'] -= 25
        stats['points'] += 15
        stats['gamer_points'] += 5
        stats['mood'] = "pumped 💪"
    elif activity == 'eat':
        stats['energy'] += 20
        stats['mood'] = "fueled up 🍔"
    elif activity == 'game':
        stats['energy'] -= 15
        stats['points'] += 10
        stats['gamer_points'] += 15
        stats['mood'] = "in the zone 🎮"
    elif activity == 'sleep':
        stats['energy'] = 100
        stats['mood'] = "recovered 😴"
    elif activity == 'buy_drink':
        if stats['points'] >= 50:
            stats['points'] -= 50
            stats['has_drink'] = True
            print("Energy drink purchased! 🥤")
        else:
            print("❌ Not enough bro points! You need 50. 💰")
            return
    elif activity == 'use_drink':
        if stats['has_drink']:
            stats['energy'] += 35
            stats['mood'] = "wired ⚡"
            stats['has_drink'] = False
            print("Chugged that energy drink! ⚡")
        else:
            print("❌ No energy drink! Buy one first. 🥤")
            return
    elif activity == 'bro_time':
        stats['energy'] += 10
        stats['points'] += 20
        stats['mood'] = "bonded 👊"
        print("Bro time is essential for mental health! 👊")
    
    CheckDailyGoal(activity)
    
    if stats['energy'] < 0:
        stats['energy'] = 0
    
    if stats['energy'] <= 10 and activity not in ('sleep', 'eat', 'use_drink', 'bro_time'):
        print("⚠️ Low energy bro! Time to refuel or rest. 😴")
        stats['mood'] = "drained 😵"
    
    if stats['energy'] > 100:
        stats['energy'] = 100
    
    ShowStatus()

def StartBroTherapy():
    print("\n" + "="*50)
    print("           BRO THERAPY SESSION 🧠")
    print("="*50)
    print("Let's work on that mental gains bro... 💭")
    
    problems = [
        "I'm feeling overwhelmed with life",
        "I can't find motivation",
        "My social battery is drained",
        "I'm in a gaming slump",
        "I need to level up my life"
    ]
    
    solutions = {
        "I'm feeling overwhelmed with life": "Break it down bro! One step at a time! 🐢",
        "I can't find motivation": "Remember your why bro! Future you needs present you! 🔮",
        "My social battery is drained": "Take some solo time king! Recharge those batteries! 🔋",
        "I'm in a gaming slump": "Watch some pro gameplay for inspiration! 🎮",
        "I need to level up my life": "Small consistent actions lead to massive results! 📈"
    }
    
    print("\nWhat's on your mind bro?")
    for i, problem in enumerate(problems, 1):
        print(f"{i}. {problem}")
    
    try:
        choice = int(input("\nChoose (1-5): ")) - 1
        if 0 <= choice < len(problems):
            selected_problem = problems[choice]
            print(f"\n💭 For '{selected_problem}'...")
            print(f"💡 {solutions[selected_problem]}")
            
            # Boost for self-care
            stats['energy'] += 15
            stats['points'] += 20
            print(f"\n✨ +15 Energy, +20 Bro Points for mental gains! 💪")
        else:
            print("❌ Invalid choice bro! Let's try again later.")
    except ValueError:
        print("❌ That's not a number bro! 😎")

def ActivityMenu():
    ShowGameMenu()
    
    if not stats['daily_goal']:
        SetDailyGoal()
    
    while True:
        if stats['energy'] <= 0:
            print("❌ Zero energy bro! You MUST sleep, eat, or use drink.")
        
        print("\nWhat's the move bro?")
        print("1. Hit the Gym (-25 Energy, +15 Points) 💪")
        print("2. Eat (+20 Energy) 🍔")
        print("3. Game (-15 Energy, +10 Points) 🎮")
        print("4. Sleep (Energy=100) 😴")
        print("5. Buy Gamer Fuel (-50 Points) 🥤")
        
        if stats['has_drink']:
            print("6. Use Gamer Fuel (+35 Energy) ⚡")
            print("7. Bro Time [BRO FEATURE] 👊")
            print("8. Bro Therapy 🧠")
            print("9. Back to Main Menu ↩️")
        else:
            print("6. Bro Time [BRO FEATURE] 👊")
            print("7. Bro Therapy 🧠")
            print("8. Back to Main Menu ↩️")
        
        choice = input("\nEnter choice: ").lower().strip()
        
        if choice in ['7', '8', '9', 'bro time', 'bro', 'therapy', 'bro therapy', 'back', 'menu']:
            if choice in ['7', 'bro time', 'bro'] and (stats['has_drink'] and choice == '7' or not stats['has_drink'] and choice in ['7', 'bro time', 'bro']):
                UpdateStats('bro_time')
                continue
            elif choice in ['8', 'therapy', 'bro therapy'] and (stats['has_drink'] and choice == '8' or not stats['has_drink'] and choice in ['8', 'therapy', 'bro therapy']):
                StartBroTherapy()
                continue
            elif choice in ['9', 'back', 'menu'] and stats['has_drink']:
                print("\nGoing back to main menu...")
                break
            elif choice in ['8', 'back', 'menu'] and not stats['has_drink']:
                print("\nGoing back to main menu...")
                break
        
        activity_map = {
            '1': 'gym', 'gym': 'gym',
            '2': 'eat', 'eat': 'eat',
            '3': 'game', 'game': 'game',
            '4': 'sleep', 'sleep': 'sleep',
            '5': 'buy_drink', 'buy': 'buy_drink',
            '6': 'use_drink' if stats['has_drink'] else 'bro_time'
        }
        
        activity = activity_map.get(choice)
        
        if activity in ['gym', 'game'] and stats['energy'] < 15:
            print("❌ Can't do that with low energy bro!")
            continue
        elif activity in ['gym', 'eat', 'game', 'sleep', 'buy_drink', 'use_drink', 'bro_time']:
            UpdateStats(activity)
        else:
            print("❌ Invalid choice bro. Try again.")

def ChatMode():
    ShowChatMenu()
    
    while True:
        user_input = input("\nYou: ").strip()
        
        if user_input.lower() in ['menu', 'back', 'exit']:
            print("Going back to main menu...")
            break
        
        response = GetResponse(user_input)
        
        if response == "menu":
            print("Going back to main menu...")
            break
        
        print(f"Bro AI: {response}")

def main():
    # Initial setup
    if not user:
        GreetUser()
    
    # Main program loop
    while True:
        ShowMainMenu()
        choice = input("\nChoose an option (1-6): ").strip()
        
        if choice == '1':
            ActivityMenu()
        elif choice == '2':
            ChatMode()
        elif choice == '3':
            ShowStats()
            input("\nPress Enter to continue...")
        elif choice == '4':
            TellBroJoke()
            input("\nPress Enter to continue...")
        elif choice == '5':
            ShowLeaderboard()
            input("\nPress Enter to continue...")
        elif choice == '6':
            print("\nThanks for hanging out bro! Catch you later! 👋")
            print("Stay winning! 💪")
            print("="*50)
            break
        else:
            print("❌ Invalid choice bro! Try again. 😎")

if __name__ == "__main__":
    main()