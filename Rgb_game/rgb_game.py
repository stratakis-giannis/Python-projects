import tkinter as tk
from tkinter import messagebox
import random
from utils import *

class RGBGame:
    def __init__(self, master):
        self.master = master
        self.master.title("Guess my RGB")
        self.target_color = self.generate_random_color()
        self.guess_count = 0
        self.closest_distance = 442
        self.create_widgets()

    def create_widgets(self):

        self.target_frame = tk.Frame(self.master, width=500, height=350, bg=self.rgb_to_hex(self.target_color))
        self.target_frame.grid(row=0, column=0,columnspan=1, padx=5, pady=0)

        self.guess_frame = tk.Frame(self.master, width=500, height=350, bg="white")
        self.guess_frame.grid(row=0, column=1, columnspan=4, padx=5, pady=0)

        self.sliders = []
        for i, color in enumerate(["red", "green", "blue"]):
            slider = tk.Scale(self.master, from_=0, to=255, orient="horizontal", label=color.capitalize(), command=self.update_guess)
            slider.grid(row=2, column=i+1, columnspan=1, padx=0, pady=0)
            self.sliders.append(slider)

        self.info_label = tk.Label(self.master, text="Guess the color by adjusting the sliders", font=("Arial", 10))
        self.info_label.grid(row=1, column=2, columnspan=1, pady=0)

        self.info_label = tk.Label(self.master, text="Number of guesses:{}/5".format(self.guess_count), font=("Arial", 10))
        self.info_label.grid(row=1, column=0, columnspan=1, pady=0)

        self.info_label = tk.Label(self.master, text="Closest guess:", font=("Arial", 10))
        self.info_label.grid(row=2, column=0, columnspan=1, pady=5)

        self.guess_button = tk.Button(self.master, text="Guess", command=self.make_guess)
        self.guess_button.grid(row=3, column=2, columnspan=1, pady=0)

        self.restart_button = tk.Button(self.master, text="Restart", command=self.restart_game)
        self.restart_button.grid(row=3, column=0, columnspan=1, pady=10)

    def generate_random_color(self):
        random_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))
        return random_color

    def rgb_to_hex(self, rgb):
        return "#%02x%02x%02x" % rgb

    def update_guess(self, _):
        guess_color = tuple(map(lambda x: int(x.get()), self.sliders))
        distance = color_distance(guess_color, self.target_color)
        self.guess_frame.config(bg=self.rgb_to_hex(guess_color))
        
    def make_guess(self):
        self.guess_count += 1
        self.info_label = tk.Label(self.master, text="Number of guesses:{}/5".format(self.guess_count), font=("Arial", 10))
        self.info_label.grid(row=1, column=0, columnspan=1, pady=0)
        guess_color = tuple(map(lambda x: int(x.get()), self.sliders))
        distance = color_distance(guess_color, self.target_color)
        self.guess_frame.config(bg=self.rgb_to_hex(guess_color))
        percent = percentage_(distance)
        if distance < self.closest_distance:
            self.info_label = tk.Label(self.master, text="Closest guess:{}% {}".format(percent,guess_color), font=("Arial", 10))
            self.info_label.grid(row=2, column=0, columnspan=1, pady=5)
            self.closest_distance = distance
        if distance <= 44.2 and self.guess_count <= 5:
            if self.guess_count == 1:
                messagebox.showinfo("Congratulations!", "You guessed the correct color on your first try.")
            else:
                messagebox.showinfo("Congratulations!", "You guessed the color in {} guesses!".format(self.guess_count))
            self.restart_game()
        elif self.guess_count > 5:
            messagebox.showinfo("Game Over", "You couldn't guess the color in 5 guesses.")
            self.restart_game()

    def restart_game(self):
        self.closest_distance = 442
        self.guess_count = 0
        self.info_label = tk.Label(self.master, text="Number of guesses:{}/5".format(self.guess_count), font=("Arial", 10))
        self.info_label.grid(row=1, column=0, columnspan=1, pady=0)
        self.target_color = self.generate_random_color()
        self.target_frame.config(bg=self.rgb_to_hex(self.target_color))
        self.guess_frame.config(bg='white')
        for slider in self.sliders:
            slider.set(0)

def main():
    root = tk.Tk()
    app = RGBGame(root)
    root.mainloop()

if __name__ == "__main__":
    main()
