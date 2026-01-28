import json
import random

class QuizLogic:
    def __init__(self, data_file):
        self.questions = self.load_questions(data_file)
        self.score = 0
        self.current_question_index = 0
        
    def load_questions(self, data_file):
        try:
            with open(data_file, 'r') as f:
                questions = json.load(f)
                random.shuffle(questions)
                return questions
        except FileNotFoundError:
            return []

    def get_question(self):
        if self.current_question_index < len(self.questions):
            return self.questions[self.current_question_index]
        return None

    def check_answer(self, selected_option):
        question = self.questions[self.current_question_index]
        if question['answer'] == selected_option:
            self.score += 1
            return True
        return False

    def next_question(self):
        self.current_question_index += 1
        return self.has_more_questions()

    def has_more_questions(self):
        return self.current_question_index < len(self.questions)

    def get_score(self):
        return self.score

    def get_total_questions(self):
        return len(self.questions)
