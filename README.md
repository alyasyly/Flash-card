# Flashy - French Flashcard Learning App 🇫🇷🇬🇧

A desktop application built with Python and Tkinter designed to help users efficiently memorize French vocabulary using a digital flashcard system with spaced repetition mechanics.

---

## 🌟 Features

* **Interactive Flashcards:** Displays French words on the front and automatically flips after 3 seconds to reveal the English translation.
* **Progress Tracking:** Automatically tracks learned words and saves progress so you can pick up right where you left off.
* **Dynamic CSV Management:** Uses `pandas` to manage word lists and update remaining words (`words_to_learn.csv`).
* **Clean GUI:** Built with Tkinter, featuring custom buttons and canvas graphics for an intuitive user experience.

---

## 🛠️ Built With

* **Python 3.x**
* **Tkinter** (GUI Framework)
* **Pandas** (Data Manipulation & CSV Handling)

---

## 📂 Project Structure

```text
flashy/
│
├── main.py                 # Main application script
├── data/
│   ├── french_words.csv    # Original dataset of French-English words
│   └── words_to_learn.csv  # Dynamic progress file (generated automatically)
└── images/
    ├── card_front.png      # Front background of the flashcard
    ├── card_back.png       # Back background of the flashcard
    ├── right.png           # Check button icon (known word)
    └── wrong.png           # Cross button icon (unknown word)
```

---

## 🚀 Getting Started

### Prerequisites

Make sure you have Python installed along with the `pandas` library. If you don't have pandas installed, you can install it via pip:

```bash
pip install pandas
```

### Installation & Running

1. Clone this repository or download the source code:
   ```bash
   git clone https://github.com/your-username/flashy-flashcard-app.git
   cd flashy-flashcard-app
   ```
2. Ensure your directory contains the `data/` and `images/` folders with the required assets.
3. Run the application:
   ```bash
   python main.py
   ```

---

## 💡 How to Use

1. Launch the app. A French word will appear on the card.
2. Try to recall the English translation before the 3-second timer runs out (the card will flip automatically to show the answer).
3. Click the **Check (✔)** button if you know the word (it will be removed from your active learning queue).
4. Click the **Cross (❌)** button if you don't know it (it will remain in rotation for future sessions).
5. Once all words are mastered, a congratulatory message will appear!

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).