# making a quiz game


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


questions = []
answers = []
for i in data:
    questions.append(i["question"])
    answers.append(i["answer"])
score = 0
for i in range(len(questions)):
    print(questions[i])
    for j in range(len(data[i]["options"])):
        print(f"{j+1}. {data[i]['options'][j]}")
    try:
        user_answer = int(input("Enter your answer: "))
    except ValueError:
        print("Invalid input. Please enter a number.")
        continue
    if user_answer == int(answers[i]):
        score += 1
print(f"Your score is {score} out of {len(questions)}")
print(f"Your percentage is {score/len(questions)*100}%")
if score >= 7:
    print("Congratulations! You passed the quiz.")
else:
    print("Sorry, you failed the quiz.")
    print("Better luck next time!")