import random
import requests
import html

EDUCATION_CATEGORIEY_ID = 9
API_URL = f"https://opentdb.com/api.php?amount=10&category={EDUCATION_CATEGORIEY_ID}&type=multiple"


def get_quiz_questions():
    response = requests.get(API_URL)
    if response.status_code == 200:
        data = response.json()
        if data['response_code'] == 0 and data['results']:
            return data['results']
    
    return None


def run_quiz():
    questions = get_quiz_questions()
    if not questions:
        print("Failed to retrieve quiz questions.")
        return

    score = 0

    for idx, question_data in enumerate(questions, 1):
        
        question = html.unescape(question_data['question'])
        correct_answer = html.unescape(question_data['correct_answer'])
        incorrect_answers = [html.unescape(ans) for ans in question_data['incorrect_answers']]
        
        options = incorrect_answers + [correct_answer]
        random.shuffle(options)

        print(f"Question{idx}: {question}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")

        user_answer = input("Your answer (1-4): ")
        
        while True:
            try:
                user_choice = int(input("\nYour answer (1-4):"))
                if 1 <= user_choice <= 4:
                    break
            except ValueError:
                pass
            print("Invalid input! Please enter 1-4")
            
            
            if option[user_choice - 1] == correct_answer:
                print("Correct!\n")
                score += 1
            else:
                print(f"Wrong! Correct answer: {correct_answer}\n")
            
            print (f"Frinal Score: {score}/{len(questions)}")
            print(f"Percentage: {score/len(questions)*100:.1f}%")
        
        
        if __name__ == "__main__":
            run_quiz()