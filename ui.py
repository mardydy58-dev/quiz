from tkinter import *
from quiz_brain import Quiz_Brain
THEME_COLOR = "#375362"
class QuizInterface:
    def __init__(self,quiz_brain:Quiz_Brain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)
        self.window.minsize(300, 250)

        self.label = Label(text="score:0",font=("Arial", 20,"italic"),fg = "white",bg=THEME_COLOR)
        self.label.grid(row=0, column=1)
        self.canvas = Canvas(width=603, height=291, bg="white")

        self.image = PhotoImage(file="card_font.png.png")
        self.canvas.create_image(301,147,image=self.image)
        self.question_text = self.canvas.create_text(301, 147, text="Some Question Text",width=280, fill=THEME_COLOR,
                                                     font=("Arial", 20, "italic"))
        self.canvas.grid(row=1, column=0, columnspan=2,pady=50)
        self.true_imag = PhotoImage(file="w.png.png")
        self.true_button = Button(image=self.true_imag,highlightthickness=0,command=self.true_pressed)
        self.true_button.grid(row=2,column=0)
        self.false_imag = PhotoImage(file="r.png.png")
        self.false_button = Button(image=self.false_imag,highlightthickness=0,command=self.false_pressed)
        self.false_button.grid(row=2,column=1)
        self.get_next_question()



        self.window.mainloop()
    def get_next_question(self):
        self.canvas.config(bg="white")
        self.label.config(text=f"Score: {self.quiz.score} ")
        q_text = self.quiz.next_question()
        self.canvas.itemconfig(self.question_text, text=q_text)
    def true_pressed(self):
        self.give_feedback(self.quiz.check_answer("True"))
    def false_pressed(self):
        self.give_feedback(self.quiz.check_answer("False"))
    def give_feedback(self,is_right):
        if is_right:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_next_question)
