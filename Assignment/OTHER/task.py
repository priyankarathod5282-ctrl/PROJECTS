# 1. Store questions and answers
def load_data():
    questions = [
        "1. National animal of India?",
        "2. Smallest state in India?",
        "3. National flower of India?"
    ]
    answers = ["Tiger", "Goa", "Lotus"]
    return questions, answers

# 2. Take exam
def take_exam(questions):
    user_answers = []
    for q in questions:
        print(q)
        ans = input("Your Answer: ").strip().lower()
        user_answers.append(ans)
    return user_answers

# 3. Check answers and calculate
def check(answers, user_answers):
    correct = 0
    for i in range(len(answers)):
        if answers[i].lower() == user_answers[i]:
            correct += 1
        else:
            print(f"Q{i+1} Wrong. Correct: {answers[i]}")
    return correct

# 4. Grade and Pass/Fail
def result(correct, total):
    marks = correct
    percentage = (correct / total) * 100

    if percentage >= 90: grade = "A"
    elif percentage >= 70: grade = "B"
    elif percentage >= 50: grade = "C"
    else: grade = "F"

    status = "PASS" if percentage >= 40 else "FAIL"

    print("\n----- RESULT -----")
    print(f"Marks: {marks}/{total}")
    print(f"Percentage: {percentage:.2f}%")
    print(f"Grade: {grade}")
    print(f"Status: {status}")

# Main function
def main():
    questions, answers = load_data()
    user_answers = take_exam(questions)
    correct = check(answers, user_answers)
    result(correct, len(questions))

main()