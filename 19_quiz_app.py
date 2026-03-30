# Quiz Application
class Quiz:
    def __init__(self):
        self.questions = [
            {
                'question': 'What is the capital of France?',
                'options': ['London', 'Berlin', 'Paris', 'Madrid'],
                'answer': 'Paris'
            },
            {
                'question': 'What is 2 + 2?',
                'options': ['3', '4', '5', '6'],
                'answer': '4'
            },
            {
                'question': 'Which planet is closest to the Sun?',
                'options': ['Venus', 'Mercury', 'Earth', 'Mars'],
                'answer': 'Mercury'
            },
            {
                'question': 'What is the largest ocean?',
                'options': ['Atlantic', 'Indian', 'Arctic', 'Pacific'],
                'answer': 'Pacific'
            }
        ]
        self.score = 0
    
    def run_quiz(self):
        """Run the quiz"""
        for i, q in enumerate(self.questions, 1):
            print(f"\nQuestion {i}: {q['question']}")
            for j, option in enumerate(q['options'], 1):
                print(f"{j}. {option}")
            
            answer = input("Your answer (1-4): ")
            try:
                idx = int(answer) - 1
                if 0 <= idx < len(q['options']) and q['options'][idx] == q['answer']:
                    print("Correct!")
                    self.score += 1
                else:
                    print(f"Wrong! Correct answer: {q['answer']}")
            except (ValueError, IndexError):
                print("Invalid input!")
        
        print(f"\n\nQuiz finished! Your score: {self.score}/{len(self.questions)}")

if __name__ == "__main__":
    quiz = Quiz()
    quiz.run_quiz()
