import random

data = [
    {
        "question": "Which of these is not a renewable energy source?",
        "options": ["Solar", "Wind", "Coal", "Hydroelectric"],
        "answer": "3"
    },
    {
        "question": "What is the largest planet in our solar system?",
        "options": ["Earth", "Jupiter", "Mars", "Saturn"],
        "answer": "2"
    },
    {
        "question": "Which country hosted the 2016 Summer Olympics?",
        "options": ["China", "Brazil", "United Kingdom", "Japan"],
        "answer": "2"
    },
    {
        "question": "What is the main gas found in the Earth's atmosphere?",
        "options": ["Oxygen", "Carbon Dioxide", "Nitrogen", "Helium"],
        "answer": "3"
    },
    {
        "question": "Who was the first President of the United States?",
        "options": ["Thomas Jefferson", "Abraham Lincoln", "George Washington", "John Adams"],
        "answer": "3"
    },
    {
        "question": "What is the chemical symbol for water?",
        "options": ["O2", "H2O", "CO2", "HO"],
        "answer": "2"
    },
    {
        "question": "Which planet is known as the Morning Star?",
        "options": ["Venus", "Mars", "Mercury", "Jupiter"],
        "answer": "1"
    },
    {
        "question": "What is the largest mammal in the world?",
        "options": ["Elephant", "Blue Whale", "Giraffe", "Great White Shark"],
        "answer": "2"
    },
    {
        "question": "Who wrote the play 'Hamlet'?",
        "options": ["William Shakespeare", "Charles Dickens", "Mark Twain", "Jane Austen"],
        "answer": "1"
    },
    {
        "question": "What is the capital city of Canada?",
        "options": ["Toronto", "Vancouver", "Ottawa", "Montreal"],
        "answer": "3"
    }
]

# Ask for player's name
player_name = input("Enter your name: ").strip().title()

# Randomize questions
random.shuffle(data)

score = 0

print("\n===== QUIZ START =====\n")

for question_data in data:

    print(question_data["question"])

    for index, option in enumerate(question_data["options"], start=1):
        print(f"{index}. {option}")

    while True:
        try:
            user_answer = int(input("Enter your answer: "))

            # Validate range
            if user_answer < 1 or user_answer > len(question_data["options"]):
                print(
                    f"Please enter a number between 1 and {len(question_data['options'])}."
                )
                continue

            break

        except ValueError:
            print("Invalid input. Please enter a whole number.")

    # Score increases only for correct answers
    if user_answer == int(question_data["answer"]):
        print("✅ Correct!\n")
        score += 1
    else:
        print("❌ Wrong!\n")

# Summary
percentage = (score / len(data)) * 100

print("\n===== QUIZ SUMMARY =====")
print(f"Player Name : {player_name}")
print(f"Score       : {score}/{len(data)}")
print(f"Percentage  : {percentage:.2f}%")

if score >= 7:
    print("🎉 Congratulations! You passed the quiz.")
else:
    print("😔 Sorry, you failed the quiz.")
    print("Better luck next time!")