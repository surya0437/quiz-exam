import json
import os

def get_questions():
    if os.path.exists("questions.json"):
        try:
            with open("questions.json", "r") as file:
                questions = json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            questions = []
    else:
        questions = []

    while True:
        try:
            total_questions = int(input("Enter the number of questions to add: "))

            if total_questions <= 0:
                print("Please enter a number greater than 0.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    for i in range(total_questions):
        print(f"\nQuestion {i + 1}")

        while True:
            question = input("Enter question: ").strip()

            if question:
                break

            print("Question cannot be empty.")

        while True:
            answer = input("Enter correct answer: ").strip()

            if answer:
                break

            print("Answer cannot be empty.")

        questions.append({
            "question": question,
            "answer": answer
        })

    with open("questions.json", "w") as file:
        json.dump(questions, file, indent=4)

    print(f"\nSuccessfully saved! Total questions: {len(questions)}")


def main():
    get_questions()


if __name__ == "__main__":
    main()