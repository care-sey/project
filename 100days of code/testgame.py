import random

q_and_a = {
    "questions": {
        1: {
            "question": "What is the largest planet in our Solar System?",
            "choices": [
                "A. Earth",
                "B. Mars",
                "C. Jupiter",
                "D. Saturn"
            ],
            "answer": "c"
        },

        2: {
            "question": "Which country is known as the “Land of the Rising Sun”?",
            "choices": [
                "A. China",
                "B. Japan",
                "C. South Korea",
                "D. Thailand"
            ],
            "answer": "b"
        },

        3: {
            "question": "What is the chemical symbol for gold?",
            "choices": [
                "A. Ag",
                "B. Au",
                "C. Gd",
                "D. Go"
            ],
            "answer": "b"
        },

        4: {
            "question": "Which is the largest ocean on Earth?",
            "choices": [
                "A. Atlantic Ocean",
                "B. Indian Ocean",
                "C. Pacific Ocean",
                "D. Arctic Ocean"
            ],
            "answer": "c"
        },

        5: {
            "question": "Who painted the Mona Lisa?",
            "choices": [
                "A. Vincent van Gogh",
                "B. Leonardo da Vinci",
                "C. Pablo Picasso",
                "D. Michelangelo"
            ],
            "answer": "b"
        },

        6: {
            "question": "What is the fastest land animal?",
            "choices": [
                "A. Lion",
                "B. Horse",
                "C. Cheetah",
                "D. Leopard"
            ],
            "answer": "c"
        },

        7: {
            "question": "How many bones does a typical adult human have?",
            "choices": [
                "A. 186",
                "B. 196",
                "C. 206",
                "D. 216"
            ],
            "answer": "c"
        },

        8: {
            "question": "Which gas do plants primarily absorb from the atmosphere for photosynthesis?",
            "choices": [
                "A. Oxygen",
                "B. Carbon dioxide",
                "C. Nitrogen",
                "D. Hydrogen"
            ],
            "answer": "b"
        },

        9: {
            "question": "What is the smallest country in the world by area?",
            "choices": [
                "A. Monaco",
                "B. Malta",
                "C. San Marino",
                "D. Vatican City"
            ],
            "answer": "d"
        },

        10: {
            "question": "Which planet is known as the Red Planet?",
            "choices": [
                "A. Venus",
                "B. Mars",
                "C. Mercury",
                "D. Neptune"
            ],
            "answer": "b"
        }
    }
}

correct_answer = 0
wrong_answer = 0


question_numbers = list(q_and_a["questions"].keys())

random.shuffle(question_numbers)

for number in question_numbers:
    question = q_and_a["questions"][number]

    print(question["question"])

    for choice in question["choices"]:
        print(choice)

    user_answer = input("What is your answer?: ").lower()

    if user_answer == question["answer"]:
        print("Correct!")
        correct_answer += 1
    else:
        print("Wrong!")
        print(f"The correct answer is", question["answer"] )
        wrong_answer += 1


print(f"Your score is {correct_answer} / 10")