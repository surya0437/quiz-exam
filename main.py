import json
import random
import os

def load_questions():
    try:
        with open("questions.json", "r") as file:
            questions = json.load(file)

        if not questions:
            print("No questions found.")
            return []

        return questions

    except FileNotFoundError:
        print("No questions found.")
        return []


    except json.JSONDecodeError:
        print("No questions found.")
        return []


def get_user_name():
    while True:
        name = input("\nEnter your name: ").strip()

        if not name:
            print("Name cannot be empty.")
            continue

        if not all(char.isalpha() or char.isspace() for char in name):
            print("Name should contain only letters and spaces.")
            continue

        return name.title()


def get_question_count(total_questions):
    while True:
        try:
            count = int(input("How many questions do you want to answer? "))

            if count < 1:
                print("Please enter a number greater than 0.")
            elif count > total_questions:
                print(f"You can choose a maximum of {total_questions} questions.")
            else:
                return count

        except ValueError:
            print("Please enter a valid number.")


def get_random_questions(questions, count):
    return random.sample(questions, count)


def ask_questions(questions):
    score = 0

    print("\n===== Quiz Started =====")

    for index, item in enumerate(questions, start=1):
        print(f"\nQuestion {index}")
        print(item["question"])

        while True:
            answer = input("Your answer: ").strip()

            if answer:
                break

            print("Answer cannot be empty.")

        if answer.lower() == item["answer"].lower():
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! Correct answer: {item['answer']}")

    return score


def calculate_percentage(score, total_questions):
    return (score / total_questions) * 100


def display_result(name, score, total_questions):
    percentage = calculate_percentage(score, total_questions)

    print("\n===== Result =====")
    print(f"Name       : {name}")
    print(f"Score      : {score}/{total_questions}")
    print(f"Percentage : {percentage:.2f}%")

    return percentage


def save_result(name, score, total_questions):
    percentage = calculate_percentage(score, total_questions)

    result = {
        "name": name,
        "total_questions": total_questions,
        "correct_answers": score,
        "wrong_answers": total_questions - score,
        "percentage": round(percentage, 2)
    }

    results = []

    if os.path.exists("results.json"):
        try:
            with open("results.json", "r") as file:
                results = json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            results = []

    results.append(result)

    with open("results.json", "w") as file:
        json.dump(results, file, indent=4)


def display_summary(results):
    print("\n========== FINAL SUMMARY ==========")

    print("\nAll Users:")

    for user in results:
        print(f"{user['name']} - {user['score']}/{user['total']}")

    highest = max(results, key=lambda user: user["score"])

    average = sum(user["score"] for user in results) / len(results)

    print("\nHighest Score")
    print(f"{highest['name']} - {highest['score']}/{highest['total']}")

    print(f"\nAverage Score: {average:.2f}")


def another_user():
    while True:
        choice = input("\nDoes another user want to take the quiz? (Y/N): ").strip().upper()

        if choice in ["Y", "N"]:
            return choice == "Y"

        print("Please enter Y or N.")


def main():
    questions = load_questions()

    if not questions:
        return

    results = []

    while True:
        name = get_user_name()

        question_count = get_question_count(len(questions))

        selected_questions = get_random_questions(questions, question_count)
        
        score = ask_questions(selected_questions)

        display_result(name, score, question_count)

        save_result(name, score, question_count)

        results.append({
            "name": name,
            "score": score,
            "total": question_count
        })

        if not another_user():
            break

    display_summary(results)


if __name__ == "__main__":
    main()