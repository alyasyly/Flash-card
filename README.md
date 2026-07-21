<div align="center">

  # 🇫🇷 Flashy — Smart French Flashcards 🇬🇧

  **Learn French vocabulary quickly and efficiently with this smart Python tool!**

  [![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
  [![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas)](https://pandas.pydata.org/)
  [![Tkinter](https://img.shields.io/badge/Tkinter-GUI-FF6F00?style=for-the-badge)](https://docs.python.org/3/library/tkinter.html)
  [![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

  <br />

  <img src="images/card_front.png" alt="Flashy Front Card" width="380"/>
  &nbsp;&nbsp;
  <img src="images/card_back.png" alt="Flashy Back Card" width="380"/>

</div>

---

## 🎯 About The Project

**Flashy** is a desktop application built with Python and **Tkinter** that uses focused learning concepts to help you memorize French vocabulary alongside their English translations.

When you know a word, simply click the 🟢 **Check (Right)** button. The app intelligently removes that word from your future study sessions and saves your progress in a newly generated CSV file (`words_to_learn.csv`), ensuring you don't waste time on words you have already mastered!

---

## ✨ Key Features

- ⏱️ **Auto-Flip:** After 3 seconds, the card automatically flips to reveal the English translation.
- 💾 **Smart Progress Tracking:** Learned words are saved and will not reappear in your next run of the application.
- 🛡️ **Robust Error Handling:** 
  - Automatically loads the original word list if your progress file is missing.
  - Gracefully handles empty databases or completion of all words without crashing (No `IndexError`!).
- 🎨 **Modern UI:** Features a custom `#B1DDC6` background, highly readable fonts, and clean graphic icons.

---

## 📂 Project Structure

```text
flashy/
├── main.py                  # Main Python application source code
├── README.md                # Complete project documentation
├── data/
│   ├── french_words.csv     # Original database of common French words
│   └── words_to_learn.csv   # User progress file (auto-generated)
└── images/
    ├── card_front.png       # Front of the card (French)
    ├── card_back.png        # Back of the card (English)
    ├── right.png            # Checkmark button (I know it)
    └── wrong.png            # Cross button (I don't know it)