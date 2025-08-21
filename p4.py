from abc import ABC, abstractmethod

# Abstract User class
class User(ABC):
    def __init__(self, username):
        self.username = username

    @abstractmethod
    def get_role(self):
        pass


# Admin class (inherits User)
class Admin(User):
    def __init__(self, username):
        super().__init__(username)

    def get_role(self):
        return "Admin"

    def create_exam(self, title):
        return Exam(title)

    def add_question(self, exam, question_text, options, correct_option_index):
        q = Question(question_text, options, correct_option_index)
        exam.questions.append(q)
        return f"Question added to '{exam.title}'."


# Student class (inherits User)
class Student(User):
    def __init__(self, username):
        super().__init__(username)
        self.results = {}

    def get_role(self):
        return "Student"

    def take_exam(self, exam):
        score = 0
        for idx, question in enumerate(exam.questions, 1):
            print(f"\nQ{idx}: {question.text}")
            for i, option in enumerate(question.options):
                print(f"  {i + 1}. {option}")
            try:
                choice = int(input("Your answer (1-4): ")) - 1
                if question.check_answer(choice):
                    score += 1
            except:
                print("Invalid input. Skipping question.")

        self.results[exam.title] = {
            "score": score,
            "total": len(exam.questions)
        }
        return f"\nExam completed! Score: {score}/{len(exam.questions)}"

    def view_results(self):
        if not self.results:
            return "No exams taken yet."
        output = "Exam Results:\n"
        for title, result in self.results.items():
            output += f"  {title}: {result['score']} / {result['total']}\n"
        return output.strip()


# Question class (with private answer)
class Question:
    def __init__(self, text, options, correct_option_index):
        self.text = text
        self.options = options
        self.__answer = correct_option_index  # private variable

    def check_answer(self, selected_index):
        return selected_index == self.__answer


# Exam class
class Exam:
    def __init__(self, title):
        self.title = title
        self.questions = []
