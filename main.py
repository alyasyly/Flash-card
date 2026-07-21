import tkinter as tk
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn = []

try:
    data = pd.read_csv('data/words_to_learn.csv')
except (FileNotFoundError, pd.errors.EmptyDataError):
    original_data = pd.read_csv('data/french_words.csv')
    to_learn = original_data.to_dict(orient='records')
else:
    if data.empty:
        original_data = pd.read_csv('data/french_words.csv')
        to_learn = original_data.to_dict(orient='records')
    else:
        to_learn = data.to_dict(orient='records')


def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    
    if not to_learn:
        canvas.itemconfig(card_title, text="تبریک!", fill="black")
        canvas.itemconfig(card_word, text="همه لغات را یاد گرفتید", fill="black")
        canvas.itemconfig(card_background, image=card_front_img)
        return

    current_card = random.choice(to_learn)
    canvas.itemconfig(card_title, text='French', fill='black')
    canvas.itemconfig(card_word, text=current_card['French'], fill='black')
    canvas.itemconfig(card_background, image=card_front_img)
    flip_timer = window.after(3000, func=card_flip)


def is_known():
    if current_card in to_learn:
        to_learn.remove(current_card)
        data = pd.DataFrame(to_learn)
        data.to_csv('data/words_to_learn.csv', index=False)
    next_card()


def card_flip():
    if current_card and 'English' in current_card:
        canvas.itemconfig(card_background, image=card_back_img)
        canvas.itemconfig(card_title, text='English', fill='white')
        canvas.itemconfig(card_word, text=current_card['English'], fill='white')


# ساخت رابط کاربری (GUI)
window = tk.Tk()
window.title('Flashy')
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip_timer = window.after(3000, func=card_flip)

canvas = tk.Canvas(width=800, height=526)
card_front_img = tk.PhotoImage(file='images/card_front.png')
card_back_img = tk.PhotoImage(file='images/card_back.png')
card_background = canvas.create_image(400, 263, image=card_front_img)
card_title = canvas.create_text(400, 150, text='', font=("Ariel", 40, 'italic'))
card_word = canvas.create_text(400, 263, text='', font=("Ariel", 60, 'bold'))
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=2)

cross_img = tk.PhotoImage(file='images/wrong.png')
unknown_button = tk.Button(image=cross_img, highlightthickness=0, command=next_card)
unknown_button.grid(row=1, column=0)

check_img = tk.PhotoImage(file='images/right.png')
check_button = tk.Button(image=check_img, highlightthickness=0, command=is_known)
check_button.grid(row=1, column=1)

next_card()

window.mainloop()