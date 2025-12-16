import tkinter as tk
import random
import os
import winsound
from threading import Thread

# -------------------- CENTER WINDOW --------------------
def center_window(window, width, height):
    window.update_idletasks()
    sw = window.winfo_screenwidth()
    sh = window.winfo_screenheight()
    x = int((sw - width) / 2)
    y = int((sh - height) / 2)
    window.geometry(f"{width}x{height}+{x}+{y}")

# -------------------- SAFE SOUND --------------------
def play_music():
    if os.path.exists("musicbg.wav"):
        try:
            winsound.PlaySound("musicbg.wav", winsound.SND_LOOP | winsound.SND_ASYNC)
        except:
            pass

def stop_music():
    winsound.PlaySound(None, winsound.SND_PURGE)

# ✅ CLICK SOUND (DINAGDAG LANG)
def play_click():
    if os.path.exists("click.wav"):
        winsound.PlaySound("click.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)

# -------------------- TRIVIA QUESTIONS --------------------
questions_list = [
    {"question": "Python is a programming language.", "answer": True},
    {"question": "The Earth is flat.", "answer": False},
    {"question": "Water boils at 100°C at sea level.", "answer": True},
    {"question": "Humans can breathe underwater naturally.", "answer": False},
    {"question": "Dogs have four legs.", "answer": True},
    {"question": "Humans have three lungs.", "answer": False},
    {"question": "The sun rises in the east.", "answer": True},
    {"question": "Bats are blind.", "answer": False},
    {"question": "Sharks are mammals.", "answer": False},
    {"question": "The Great Wall of China is visible from space.", "answer": False},
    {"question": "Lightning is hotter than the sun's surface.", "answer": True},
    {"question": "Goldfish only have a 3-second memory.", "answer": False},
    {"question": "Bananas grow on trees.", "answer": False},
    {"question": "A day on Venus is longer than a year on Venus.", "answer": True},
    {"question": "Humans share 50% of their DNA with bananas.", "answer": True},
    {"question": "Octopuses have three hearts.", "answer": True},
    {"question": "The speed of sound is faster than light.", "answer": False},
    {"question": "The human body has 206 bones.", "answer": True},
    {"question": "There are 1000 meters in a kilometer.", "answer": True},
    {"question": "Mount Everest is the closest point to space.", "answer": False},
    {"question": "Penguins can fly.", "answer": False},
    {"question": "The moon is a planet.", "answer": False},
    {"question": "Humans can distinguish over a million colors.", "answer": True},
    {"question": "Water is composed of H2O.", "answer": True},
    {"question": "The Earth revolves around the Moon.", "answer": False},
    {"question": "There are 24 hours in a day.", "answer": True},
    {"question": "The Pacific Ocean is the largest ocean.", "answer": True},
    {"question": "Cows can climb trees.", "answer": False},
    {"question": "Sound travels faster than light.", "answer": False},
    {"question": "The human body has four lungs.", "answer": False},
    {"question": "Elephants are the largest land animals.", "answer": True},
    {"question": "The sun is a star.", "answer": True},
    {"question": "Spiders are insects.", "answer": False},
    {"question": "Lightning never strikes the same place twice.", "answer": False},
    {"question": "Venus is the hottest planet.", "answer": True},
    {"question": "Sharks have no bones.", "answer": True},
    {"question": "There are 7 continents.", "answer": True},
    {"question": "Humans have more than one heart.", "answer": False},
    {"question": "An octopus has five hearts.", "answer": False},
    {"question": "The Nile is the longest river.", "answer": True},
    {"question": "The human skeleton has 200 bones.", "answer": False},
    {"question": "The Sahara is the largest desert.", "answer": True},
    {"question": "Jupiter is the largest planet.", "answer": True},
    {"question": "Gold is a metal.", "answer": True},
    {"question": "The Great Wall is in Japan.", "answer": False},
    {"question": "Mercury is closest to the Sun.", "answer": True},
    {"question": "The human brain is larger than an elephant's.", "answer": False},
    {"question": "Cats are mammals.", "answer": True},
    {"question": "Pluto is still a planet.", "answer": False},
    {"question": "The Amazon is the largest rainforest.", "answer": True},
    {"question": "Water freezes at 0°C.", "answer": True},
    {"question": "Humans can survive 10 minutes without oxygen.", "answer": False},
    {"question": "Saturn has rings.", "answer": True},
    {"question": "Venus is closest to Earth.", "answer": False},
    {"question": "Humans can see ultraviolet light.", "answer": False},
    {"question": "Dolphins are mammals.", "answer": True},
    {"question": "Bamboo is a grass.", "answer": True},
    {"question": "Atlantic Ocean is larger than Pacific.", "answer": False},
    {"question": "Speed of light is 300,000 km/s.", "answer": True},
    {"question": "A leap year has 366 days.", "answer": True},
    {"question": "Earth is the 3rd planet.", "answer": True},
    {"question": "Koalas are marsupials.", "answer": True},
    {"question": "Whales are fish.", "answer": False},
    {"question": "The moon emits its own light.", "answer": False},
    {"question": "Sound cannot travel through vacuum.", "answer": True},
    {"question": "Penguins live in the North Pole.", "answer": False},
    {"question": "The heart has 4 chambers.", "answer": True},
    {"question": "The Eiffel Tower is in London.", "answer": False},
]

# -------------------- START PAGE --------------------
class StartPage:
    def __init__(self, root, bg_image):
        self.root = root
        self.root.title("Mind Quest")
        center_window(self.root, 500, 550)

        if bg_image:
            tk.Label(root, image=bg_image).place(x=0, y=0, relwidth=1, relheight=1)

        tk.Label(root, text="Mind Quest!", font=("Comic Sans MS", 30, "bold"),
                 bg="#FFD6E7", fg="#C2185B").pack(pady=20)

        tk.Label(root,
                 text="Challenge your brain with this fun True or False quiz\n"
                      "packed with surprising facts from science,\n"
                      "animals, geography, and more!",
                 font=("Bahnschrift", 14, "bold"), bg="#FFD6E7", fg="#6A1B9A").pack(pady=11)

        # ✅ CLICK SOUND SA START QUIZ LANG
        tk.Button(root, text="START QUIZ", width=18, height=2,
                  font=("Bahnschrift", 14, "bold"), bg="#D81B60", fg="white",
                  command=lambda: (play_click(), self.start_quiz())
                  ).pack(pady=40)

        # ✅ CLICK SOUND SA HOW TO PLAY LANG
        tk.Button(root, text="HOW TO PLAY", width=18, height=2,
                  font=("Bahnschrift", 14, "bold"), bg="#8E24AA", fg="white",
                  command=lambda: (play_click(), self.show_how_to_play())
                  ).pack(pady=10)

    def show_how_to_play(self):
        win = tk.Toplevel(self.root)
        win.title("How to Play")
        center_window(win, 450, 300)

        tk.Label(win, text="How to Play", font=("Comic Sans MS", 20, "bold"),
                 bg="#F8EAF6").pack(pady=15)

        tk.Label(win,
                 text="You will get 20 random True/False questions.\n"
                      "Tap TRUE if the statement is correct.\n"
                      "Tap FALSE if it's wrong.\n"
                      "Try to beat your High Score!",
                 font=("Comic Sans MS", 11, "bold"),
                 bg="#F8EAF6").pack()

        tk.Button(win, text="CLOSE",
                  bg="#D81B60", fg="white",
                  font=("Bahnschrift", 12, "bold"),
                  command=win.destroy).pack(pady=15)

    def start_quiz(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        RandomQuiz(self.root, bg_image)

# -------------------- MAIN QUIZ --------------------
class RandomQuiz:
    def __init__(self, root, bg_image):
        self.root = root
        center_window(self.root, 500, 520)

        Thread(target=play_music, daemon=True).start()

        if bg_image:
            tk.Label(root, image=bg_image).place(x=0, y=0, relwidth=1, relheight=1)

        self.questions = random.sample(questions_list, 20)
        self.current = 0
        self.score = 0

        self.high = 0
        if os.path.exists("highscore.txt"):
            with open("highscore.txt", "r") as f:
                saved = f.read().strip()
                if saved.isdigit():
                    self.high = int(saved)

        tk.Label(root, text="Mind Quest", font=("Arial", 22, "bold"),
                 bg="#FFD6E7", fg="#8E24AA").pack(pady=5)

        self.high_label = tk.Label(root,
                                   text=f"High Score: {self.high}",
                                   font=("Arial", 12, "bold"),
                                   bg="#FFD6E7")
        self.high_label.pack()

        self.qnum = tk.Label(root, text="", font=("Arial", 12, "italic"), bg="#FFD6E7")
        self.qnum.pack()

        self.qlabel = tk.Label(root, text="", wraplength=450,
                               font=("Comic Sans MS", 20, "bold italic"),
                               bg="#FFD6E7", height=2)
        self.qlabel.pack(pady=5)

        frame = tk.Frame(root, bg="#FFD6E7")
        frame.pack()

        self.true_btn = tk.Button(frame, text="TRUE", font=("Arial", 14, "bold"),
                                  width=10, bg="#00CC25", fg="white",
                                  command=lambda: self.check(True))
        self.true_btn.pack(side=tk.LEFT, padx=20)

        self.false_btn = tk.Button(frame, text="FALSE", font=("Arial", 14, "bold"),
                                   width=10, bg="#F25E31", fg="white",
                                   command=lambda: self.check(False))
        self.false_btn.pack(side=tk.RIGHT, padx=20)

        self.score_label = tk.Label(root, text="Score: 0",
                                    font=("Arial", 18, "bold"), bg="#FFD6E7")
        self.score_label.pack()

        self.result = tk.Label(root, text="", font=("Arial", 16, "bold"),
                               bg="#FFD6E7")
        self.result.pack(pady=3)

        self.next_btn = tk.Button(root, text="Next Question",
                                  font=("Arial", 14, "bold"),
                                  width=20, bg="#2196F3",
                                  fg="white", state=tk.DISABLED,
                                  command=self.next)
        self.next_btn.pack(pady=10)

        self.show_question()

    def show_question(self):
        if self.current < len(self.questions):
            q = self.questions[self.current]["question"]
            self.qlabel.config(text=q)
            self.qnum.config(text=f"Question {self.current+1} of 20")
            self.result.config(text="")
            self.next_btn.config(state=tk.DISABLED)
            self.true_btn.config(state=tk.NORMAL)
            self.false_btn.config(state=tk.NORMAL)

            if self.current == len(self.questions) - 1:
                self.next_btn.config(text="View Results")
            else:
                self.next_btn.config(text="Next Question")
        else:
            self.end()

    def check(self, ans):
        correct = self.questions[self.current]["answer"]

        if ans == correct:
            self.score += 1
            self.result.config(text="✔ Correct!", fg="#2E7D32")
            winsound.Beep(2000, 500)
        else:
            self.result.config(text="❌ Incorrect!", fg="#C62828")
            winsound.Beep(500, 500)

        self.score_label.config(text=f"Score: {self.score}")

        if self.score > self.high:
            self.high = self.score
            self.high_label.config(text=f"High Score: {self.high}")
            with open("highscore.txt", "w") as f:
                f.write(str(self.high))

        self.true_btn.config(state=tk.DISABLED)
        self.false_btn.config(state=tk.DISABLED)
        self.next_btn.config(state=tk.NORMAL)

    def next(self):
        self.current += 1
        self.show_question()

    def end(self):
        stop_music()
        self.qlabel.config(text="🎉 Quiz Complete!", fg="black")
        self.qnum.config(text="")

        # -------------------- FEEDBACK BASED ON SCORE --------------------
        if self.score == 0 and os.path.exists("fail_sound.wav"):
            winsound.PlaySound("fail_sound.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
            msg = "💀 Oh no! You scored 0! Time to train your brain!"
        elif self.score <= 9 and os.path.exists("sad_sound.wav"):
            winsound.PlaySound("sad_sound.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
            msg = "😢 Better luck next time!"
        elif 10 <= self.score <= 19 and os.path.exists("medium_sound.wav"):
            winsound.PlaySound("medium_sound.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
            msg = "🧠 You are brainy!"
        else:
            if os.path.exists("celebration.wav"):
                winsound.PlaySound("celebration.wav", winsound.SND_FILENAME | winsound.SND_ASYNC)
            msg = "🌟 Oh! You are a genius!"

        self.result.config(
            text=f"Your Final Score: {self.score}\nHigh Score: {self.high}\n{msg}",
            fg="#1565C0"
        )

        self.true_btn.pack_forget()
        self.false_btn.pack_forget()
        self.next_btn.pack_forget()

        # -------------------- UNIFIED BUTTON SIZE --------------------
        button_font = ("Arial", 14, "bold")
        button_width = 25

        tk.Button(self.root, text="Play Again",
                  font=button_font, width=button_width,
                  bg="#8E24AA", fg="white",
                  command=self.restart).pack(pady=5)

        tk.Button(self.root, text="Back to Home",
                  font=button_font, width=button_width,
                  bg="#3949AB", fg="white",
                  command=self.go_home).pack(pady=5)

        tk.Button(self.root, text="Reset High Score",
                  font=button_font, width=button_width,
                  bg="#AD1457", fg="white",
                  command=self.reset_high).pack(pady=5)

    def go_home(self):
        stop_music()
        for widget in self.root.winfo_children():
            widget.destroy()
        StartPage(self.root, bg_image)

    def reset_high(self):
        with open("highscore.txt", "w") as f:
            f.write("0")
        self.high = 0
        self.high_label.config(text="High Score: 0")

    def restart(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        RandomQuiz(self.root, bg_image)

# -------------------- RUN APP --------------------
root = tk.Tk()

bg_image = None
if os.path.exists("uisix08.png"):
    bg_image = tk.PhotoImage(file="uisix08.png")

StartPage(root, bg_image)
root.mainloop()
