from tkinter import *
from quiz_brain import QuizBrain
THEME_COLOR = "#375362"

class QuizInterface(Tk):
    def __init__(self, quiz_brain: QuizBrain):
        super().__init__()
        self.quiz = quiz_brain
        self.title("Quizzler")
        self.config(padx = 20, pady = 20, bg = THEME_COLOR)

        self.canvas = Canvas(width = 300, height = 250, bg = "white", highlightthickness = 0)
        self.q_text = self.canvas.create_text(150, 125, width = 280, fill = "black", font = ("Arial", 20, "italic"))
        self.canvas.grid(row = 1, column = 0, columnspan = 2, pady = 20)

        self.score = Label(text = f"Score:{0}", bg = THEME_COLOR, fg = "white", highlightthickness = 0)
        self.score.grid(row = 0, column = 1)

        self.true_img = PhotoImage(file = "images/true.png")
        self.true_button = Button(image = self.true_img, bg = THEME_COLOR, highlightthickness = 0, command = self.true_pressed)
        self.true_button.grid(row = 2, column = 0)

        self.false_img = PhotoImage(file = "images/false.png")
        self.false_button = Button(image = self.false_img, bg = THEME_COLOR, highlightthickness = 0, command = self.false_pressed)
        self.false_button.grid(row = 2, column = 1)
        self.new_question()
        self.mainloop()

    def new_question(self):
        self.score.config(text = f"Score:{self.quiz.score}")
        if self.quiz.still_has_questions():
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.q_text, text = q_text)
        else:
            self.canvas.itemconfig(self.q_text, text = "You have reached the end of the quiz")
            self.true_button.config(state = DISABLED)
            self.false_button.config(state = DISABLED)

    def true_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))

    def false_pressed(self):
        is_right = self.quiz.check_answer("False")
        self.give_feedback(is_right)
    
    def give_feedback(self, is_right):
        if is_right:
            self.canvas.config(bg = "green")
            self.after(1000, self.reset_card)
        else:
            self.canvas.config(bg = "red")
            self.after(1000, self.reset_card)

    def reset_card(self):
        self.canvas.config(bg = "white")
        self.new_question()