# Trivia-master
An interactive, topic-based trivia quiz app built with Python and Tkinter.
Choose your favorite topics, race the clock, and rack up streak bonuses as you answer questions across Politics, Mythology, Sports, Current Affairs, and History.

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-green)

##  Features

- **5 quiz topics** — Politics, Mythology, Sports, Current Affairs, History
- **Custom topic selection** — pick any combination of topics before starting
- **Live countdown timer** — animated circular timer for each question (20s)
- **Streak-based scoring** — bonus points for consecutive correct answers, plus time-based bonus
- **Instant visual feedback** — correct/wrong answers highlighted in real time
- **Results screen** — final score, percentage, and performance grade
- **Dark, color-coded UI** — each topic has its own accent color theme

##  Screenshots

| Splash Screen | Topic Selection | Quiz | Results |
|---|---|---|---|
| Landing page with quiz overview | Choose which topics to play | Question with live timer | Final score & grade |
<img width="1232" height="724" alt="image" src="https://github.com/user-attachments/assets/34b27606-9ab3-4912-a8f8-bc3deaad8f06" />
<img width="1241" height="756" alt="image" src="https://github.com/user-attachments/assets/7dc32330-6991-463a-8018-95fb76f35b6c" />
<img width="1147" height="669" alt="image" src="https://github.com/user-attachments/assets/5b5fe1d9-bede-4326-a216-9b534d0097f6" />
<img width="1148" height="674" alt="image" src="https://github.com/user-attachments/assets/4beaafce-6689-47cc-8081-187ae683fc6d" />



##  Tech Stack

- **Language:** Python 3
- **GUI Framework:** Tkinter
- **Concepts used:** Object-Oriented Programming, control flow, list/dictionary-based data structures, event-driven timers (`after()`)

##  How to Run

```bash
# Clone the repo
git clone https://github.com/<your-username>/trivia-master.git
cd trivia-master

# Run the app (no extra dependencies — uses Python's built-in Tkinter)
python Trivia_code.py
```

**Requirements:** Python 3.x with Tkinter (included by default on most systems)

##  How It Works

1. Splash screen → user starts the quiz
2. User selects one or more topics to include
3. Questions are filtered based on selected topics
4. Each question has a 20-second timer with real-time visual countdown
5. User selects an answer (or time runs out) → instant feedback shown
6. Score updates with streak and time bonuses
7. After the last question, results screen shows final score, percentage, and grade

##  Scoring System

- **Base points:** 100 per correct answer
- **Streak bonus:** +25 points per consecutive correct answer (after the first)
- **Time bonus:** +2 points per second remaining when answered correctly

##  Project Background

Built as part of the Advanced Python course (Silver Oak University, BCA 4th Semester) to apply OOP, control-flow, and data-structure concepts in a real, interactive GUI application.

##  Author

**Manvi Raneja**
 manviraneja@gmail.com
 Ahmedabad, Gujarat

---
*Built with Python & Tkinter*
