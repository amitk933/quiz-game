import tkinter as tk
from tkinter import messagebox
from quiz_logic import QuizLogic
import json

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Quiz App")
        self.root.geometry("600x500")
        self.root.resizable(False, False)

        self.logic = QuizLogic("quiz_data.json")
        self.user_name = ""
        
        self.setup_ui()

    def setup_ui(self):
        self.container = tk.Frame(self.root)
        self.container.pack(fill="both", expand=True)
        
        self.show_welcome_screen()

    def clear_screen(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_welcome_screen(self):
        self.clear_screen()
        
        tk.Label(self.container, text="Welcome to the Quiz App!", font=("Arial", 24, "bold"), pady=20).pack()
        
        tk.Label(self.container, text="Enter your name:", font=("Arial", 14)).pack(pady=10)
        self.name_entry = tk.Entry(self.container, font=("Arial", 14))
        self.name_entry.pack(pady=5)
        
        tk.Button(self.container, text="Start Quiz", command=self.start_quiz, font=("Arial", 14), bg="#4CAF50", fg="white", padx=20, pady=5).pack(pady=20)

    def start_quiz(self):
        name = self.name_entry.get().strip()
        if not name:
            messagebox.showwarning("Input Error", "Please enter your name to start.")
            return
        
        self.user_name = name
        self.score = 0
        self.logic = QuizLogic("quiz_data.json") # Reload/Reset logic
        if not self.logic.questions:
             messagebox.showerror("Error", "No questions found in quiz_data.json!")
             return

        self.show_question_screen()

    def show_question_screen(self):
        self.clear_screen()
        
        current_q = self.logic.get_question()
        if not current_q:
            self.show_result_screen()
            return
            
        # Question Number & Score
        header_frame = tk.Frame(self.container)
        header_frame.pack(fill="x", padx=20, pady=10)
        
        tk.Label(header_frame, text=f"Question {self.logic.current_question_index + 1}/{self.logic.get_total_questions()}", font=("Arial", 12, "bold")).pack(side="left")
        
        # Timer Label
        self.timer_label = tk.Label(header_frame, text="Time: 15", font=("Arial", 12, "bold"), fg="red")
        self.timer_label.pack(side="left", padx=20)
        
        tk.Label(header_frame, text=f"Score: {self.logic.get_score()}", font=("Arial", 12)).pack(side="right")

        # Question Text
        tk.Label(self.container, text=current_q['question'], font=("Arial", 16), wraplength=500, justify="center", pady=20).pack()

        # Options
        self.selected_option = tk.StringVar(value=None)
        options_frame = tk.Frame(self.container)
        options_frame.pack(pady=10)

        for option in current_q['options']:
            tk.Radiobutton(options_frame, text=option, variable=self.selected_option, value=option, font=("Arial", 14), indicatoron=0, width=40, selectcolor="#ADD8E6", pady=5).pack(pady=2)

        # Next Button
        tk.Button(self.container, text="Next", command=self.process_answer, font=("Arial", 14), bg="#2196F3", fg="white", padx=20).pack(pady=20)

        self.time_left = 15
        self.update_timer()

    def update_timer(self):
        if self.time_left > 0:
            self.timer_label.config(text=f"Time: {self.time_left}")
            self.time_left -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            self.process_answer(auto_submit=True)
            
    def process_answer(self, auto_submit=False):
        try:
            self.root.after_cancel(self.timer_id)
        except AttributeError:
             pass

        selected = self.selected_option.get()
        if not selected and not auto_submit:
            messagebox.showwarning("Selection Error", "Please select an answer.")
            # Restart timer if user just clicked next without selecting
            self.update_timer() 
            return

        if selected:
            is_correct = self.logic.check_answer(selected)
        
        if self.logic.next_question(): 
            self.show_question_screen()
        else: 
            self.show_result_screen()

    def show_result_screen(self):
        self.clear_screen()
        total = self.logic.get_total_questions()
        score = self.logic.get_score()
        
        tk.Label(self.container, text="Quiz Completed!", font=("Arial", 24, "bold"), pady=20).pack()
        tk.Label(self.container, text=f"Well done, {self.user_name}!", font=("Arial", 16)).pack(pady=10)
        
        tk.Label(self.container, text=f"Your Score: {score} / {total}", font=("Arial", 20, "bold"), fg="#4CAF50").pack(pady=20)
        
        tk.Label(self.container, text=f"Correct Answers: {score}", font=("Arial", 14)).pack()
        tk.Label(self.container, text=f"Wrong Answers: {total - score}", font=("Arial", 14)).pack()

        tk.Button(self.container, text="Play Again", command=self.show_welcome_screen, font=("Arial", 14), bg="#FF9800", fg="white", padx=20).pack(pady=30)

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()
