questions = [
    {
        "question": "What is the main currency in Hypixel SkyBlock?",
        "options": ["Coins", "Emeralds", "Diamonds", "Gold bars"],
        "answer": "A",
    },
    {
        "question": "Which island is known for its Endermen and dragons?",
        "options": ["The Park", "The End", "The Barn", "The Farming Islands"],
        "answer": "B",
    },
    {
        "question": "Which NPC gives players their first SkyBlock quest?",
        "options": ["Jerry", "Diana", "Kat", "Maddox"],
        "answer": "A",
    },
    {
        "question": "What can minions do on your private island?",
        "options": [
            "Automatically gather resources",
            "Build dungeons",
            "Fight dragons for you",
            "Change your username",
        ],
        "answer": "A",
    },
    {
        "question": "W4321`hich skill increases when you mine ores?",
        "options": ["Fishing", "Combat", "Mining", "Alchemy"],
        "answer": "C",
    },
    {
        "question": "What is the name of SkyBlock's dungeon?",
        "options": ["The Catacombs", "The Stronghold", "The Nether Fortress", "The Vault"],
        "answer": "A",
    },
    {
        "question": "Where can players buy and sell many resources with other players?",
        "options": ["The Bazaar", "The Museum", "The Colosseum", "The Library"],
        "answer": "A",
    },
    {
        "question": "Which boss is summoned using Summoning Eyes?",
        "options": ["A dragon", "A Wither", "A Sea Emperor", "A Revenant Horror"],
        "answer": "A",
    },
    {
        "question": "Which NPC starts Slayer quests?",
        "options": ["Maddox", "Jerry", "Kat", "The Blacksmith"],
        "answer": "A",
    },
    {
        "question": "What do pets provide to players?",
        "options": ["Stat boosts and abilities", "Creative mode", "Free ranks", "Extra accounts"],
        "answer": "A",
    },
]


def ask_question(question, options, answer):
    print("\n" + question)
    print("A.", options[0])
    print("B.", options[1])
    print("C.", options[2])
    print("D.", options[3])

    choice = input("Your answer (capital letter): ")

    if choice == answer:
        print("Correct!")
        return True
    else:
        print("Incorrect. The answer was", answer)
        return False



def calculate_score(total_questions, num_correct):
    if total_questions == 0:
        return 0
    return (num_correct / total_questions) * 100


def main():
    print("Welcome to the Hypixel SkyBlock Trivia Quiz!")
    user_name = input("Enter your name: ")
    if not user_name:
        user_name = "Player"

    print(f"\nGood luck, {user_name}!")
    num_correct = 0

    for item in questions:
        if ask_question(item["question"], item["options"], item["answer"]):
            num_correct += 1

    score = calculate_score(len(questions), num_correct)
    print(f"\n{user_name}, you got {num_correct} out of {len(questions)} correct.")
    print(f"Your score: {score:.1f}%")


if __name__ == "__main__":
    main()
