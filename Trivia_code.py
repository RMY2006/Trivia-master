import tkinter as tk
from tkinter import font as tkfont
import time

# ── Questions organized by topic (5 each, in order) ──────────────────────────
QUESTIONS = [
    # ── POLITICS ────────────────────────────────────────────────────────
    {
        "topic": "Politics",
        "q": "Who was the first Prime Minister of independent India?",
        "options": ["Sardar Patel", "Jawaharlal Nehru", "Dr. Rajendra Prasad", "B. R. Ambedkar"],
        "answer": 1,
    },
    {
        "topic": "Politics",
        "q": "In which year did India become a Republic?",
        "options": ["1947", "1948", "1950", "1952"],
        "answer": 2,
    },

    # ── MYTHOLOGY ────────────────────────────────────────────────────────
    {
        "topic": "Mythology",
        "q": "According to Hindu mythology, who is the god of death?",
        "options": ["Indra", "Varuna", "Yama", "Kubera"],
        "answer": 2,
    },
    {
        "topic": "Mythology",
        "q": "The Ramayana was originally composed by which sage?",
        "options": ["Vyasa", "Valmiki", "Narada", "Vishwamitra"],
        "answer": 1,
    },

    # ── SPORTS ──────────────────────────────────────────────────────────
    {
        "topic": "Sports",
        "q": "India won its first Cricket World Cup in which year?",
        "options": ["1975", "1979", "1983", "1987"],
        "answer": 2,
    },
    {
        "topic": "Sports",
        "q": "Who is known as the 'Flying Sikh' of India?",
        "options": ["Ajmer Singh", "Milkha Singh", "Gurdev Singh", "Kartar Singh"],
        "answer": 1,
    },

    # ── CURRENT AFFAIRS ─────────────────────────────────────────────────
    {
        "topic": "Current Affairs",
        "q": "India's Chandrayaan-3 successfully landed near the Moon's south pole in which year?",
        "options": ["2021", "2022", "2023", "2024"],
        "answer": 2,
    },
    {
        "topic": "Current Affairs",
        "q": "Which city hosted the G20 Summit in India in 2023?",
        "options": ["Mumbai", "Chennai", "Kolkata", "New Delhi"],
        "answer": 3,
    },

    # ── HISTORY ─────────────────────────────────────────────────────────
    {
        "topic": "History",
        "q": "The Battle of Plassey in 1757 was fought between the British East India Company and the Nawab of which region?",
        "options": ["Mysore", "Bengal", "Hyderabad", "Maratha"],
        "answer": 1,
    },
    {
        "topic": "History",
        "q": "Who launched the Dandi March (Salt March) in 1930?",
        "options": ["Bal Gangadhar Tilak", "Subhas Chandra Bose", "Jawaharlal Nehru", "Mahatma Gandhi"],
        "answer": 3,
    },
]


# ── Colour palette per topic ──────────────────────────────────────────────────
TOPIC_COLORS = {
    "Politics":       {"bg": "#0d1b2a", "accent": "#4fc3f7", "badge": "#1565c0"},
    "Mythology":      {"bg": "#1a0a2e", "accent": "#ce93d8", "badge": "#6a1b9a"},
    "Sports":         {"bg": "#0a1f0a", "accent": "#a5d6a7", "badge": "#1b5e20"},
    "Current Affairs":{"bg": "#1a1200", "accent": "#ffe082", "badge": "#f57f17"},
    "History":        {"bg": "#1a0a00", "accent": "#ffab91", "badge": "#bf360c"},
}

POINTS_PER_QUESTION = 100
TIME_LIMIT = 20   # seconds per question

ALL_TOPICS = ["Politics", "Mythology", "Sports", "Current Affairs", "History"]


class QuizApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Trivia Master  ·  10 Questions")
        self.geometry("900x800")
        self.resizable(False, False)
        self.configure(bg="#0a0a0a")

        # state
        self.current_q = 0
        self.score = 0
        self.answered = False
        self.timer_id = None
        self.time_left = TIME_LIMIT
        self.streak = 0
        self.selected_topics = {t: True for t in ALL_TOPICS}  # all selected by default
        self.active_questions = []

        self._load_fonts()
        self._show_splash()

    # ── Fonts ─────────────────────────────────────────────────────────────────
    def _load_fonts(self):
        self.f_title   = tkfont.Font(family="Georgia",        size=28, weight="bold")
        self.f_topic   = tkfont.Font(family="Georgia",        size=13, slant="italic")
        self.f_q       = tkfont.Font(family="Georgia",        size=16, weight="bold")
        self.f_opt     = tkfont.Font(family="Courier New",    size=13)
        self.f_small   = tkfont.Font(family="Courier New",    size=11)
        self.f_score   = tkfont.Font(family="Georgia",        size=14, weight="bold")
        self.f_big     = tkfont.Font(family="Georgia",        size=42, weight="bold")
        self.f_med     = tkfont.Font(family="Georgia",        size=20, weight="bold")

    # ── Splash screen ─────────────────────────────────────────────────────────
    def _show_splash(self):
        self._clear()
        self.configure(bg="#0a0a0a")

        canvas = tk.Canvas(self, bg="#0a0a0a", highlightthickness=0, width=900, height=650)
        canvas.pack(fill="both", expand=True)

        canvas.create_text(450, 170, text="TRIVIA", font=("Georgia", 80, "bold"),
                           fill="#ffffff")
        canvas.create_text(450, 255, text="M A S T E R", font=("Courier New", 22, "bold"),
                           fill="#888888")

        canvas.create_line(200, 290, 700, 290, fill="#333333", width=1)

        topics = ["Politics", "Mythology", "Sports", "Current Affairs", "History"]
        colors = ["#4fc3f7", "#ce93d8", "#a5d6a7", "#ffe082", "#ffab91"]
        for i, (t, c) in enumerate(zip(topics, colors)):
            x = 90 + i * 175
            canvas.create_rectangle(x-60, 315, x+60, 345, fill=c, outline="", width=0)
            canvas.create_text(x, 330, text=t, font=("Courier New", 9, "bold"), fill="#000000")

        canvas.create_text(450, 395, text="25 Questions  ·  5 Topics  ·  20s per Question",
                           font=("Courier New", 12), fill="#666666")
        canvas.create_text(450, 425, text=f"{POINTS_PER_QUESTION} pts per correct answer  ·  Streak bonuses",
                           font=("Courier New", 12), fill="#555555")

        # Buttons row
        btn_frame = tk.Frame(canvas, bg="#0a0a0a")
        canvas.create_window(450, 510, window=btn_frame)

        tk.Button(
            btn_frame, text="  START QUIZ  ",
            font=("Courier New", 14, "bold"),
            bg="#ffffff", fg="#000000",
            activebackground="#cccccc",
            relief="flat", padx=20, pady=12,
            command=self._show_topic_select, cursor="hand2"
        ).pack(side="left", padx=8)

        canvas.create_text(450, 600, text="Built with Python & Tkinter",
                           font=("Courier New", 9), fill="#333333")

    # ── Topic Selection Screen ────────────────────────────────────────────────
    def _show_topic_select(self):
        self._clear()
        self.configure(bg="#0a0a0a")

        canvas = tk.Canvas(self, bg="#0a0a0a", highlightthickness=0, width=900, height=650)
        canvas.pack(fill="both", expand=True)

        canvas.create_text(450, 70, text="SELECT TOPICS", font=("Georgia", 36, "bold"),
                           fill="#ffffff")
        canvas.create_text(450, 115, text="Choose which topics to include in your quiz",
                           font=("Courier New", 13), fill="#666666")
        canvas.create_line(200, 140, 700, 140, fill="#222222", width=1)

        topics_info = [
            ("Politics",       "#4fc3f7", "#1565c0", "🏛"),
            ("Mythology",      "#ce93d8", "#6a1b9a", "🔱"),
            ("Sports",         "#a5d6a7", "#1b5e20", "🏆"),
            ("Current Affairs","#ffe082", "#f57f17", "📰"),
            ("History",        "#ffab91", "#bf360c", "📜"),
        ]

        # Store checkboxes & variables
        self.topic_vars = {}
        check_buttons = {}

        inner = tk.Frame(canvas, bg="#0a0a0a")
        canvas.create_window(450, 340, window=inner)

        for i, (topic, accent, badge, icon) in enumerate(topics_info):
            var = tk.BooleanVar(value=self.selected_topics.get(topic, True))
            self.topic_vars[topic] = var

            row_frame = tk.Frame(inner, bg="#111111", cursor="hand2")
            row_frame.grid(row=i, column=0, sticky="ew", pady=5, padx=0, ipadx=10, ipady=10)
            inner.columnconfigure(0, weight=1, minsize=560)

            # Color bar on left
            bar = tk.Frame(row_frame, bg=badge, width=6)
            bar.pack(side="left", fill="y")

            # Icon + topic name
            tk.Label(row_frame, text=f"  {icon}  {topic}",
                     font=("Courier New", 14, "bold"),
                     bg="#111111", fg=accent,
                     width=22, anchor="w").pack(side="left", padx=(10, 0))

            tk.Label(row_frame, text="5 questions",
                     font=("Courier New", 10),
                     bg="#111111", fg="#555555").pack(side="left", padx=20)

            # Checkbox styled as toggle
            def make_toggle(f=row_frame, v=var, a=accent, b=badge, t=topic):
                chk = tk.Checkbutton(
                    f, variable=v,
                    bg="#111111",
                    activebackground="#111111",
                    selectcolor="#1e1e1e",
                    fg=a, activeforeground=a,
                    cursor="hand2",
                    font=("Courier New", 12),
                    text="✓ Include",
                    onvalue=True, offvalue=False,
                )
                chk.pack(side="right", padx=14)
                return chk

            chk = make_toggle()
            check_buttons[topic] = chk

            # Clicking row also toggles
            def toggle_var(e, v=var):
                v.set(not v.get())

            for widget in [row_frame, bar]:
                widget.bind("<Button-1>", toggle_var)

        # Warning label
        warn_lbl = tk.Label(canvas, text="", font=("Courier New", 11),
                            bg="#0a0a0a", fg="#ff5252")
        canvas.create_window(450, 490, window=warn_lbl)

        def start_with_topics():
            selected = [t for t, v in self.topic_vars.items() if v.get()]
            if not selected:
                warn_lbl.configure(text="⚠  Please select at least one topic!")
                return
            self.selected_topics = {t: self.topic_vars[t].get() for t in ALL_TOPICS}
            self.active_questions = [q for q in QUESTIONS if self.selected_topics.get(q["topic"], False)]
            self.current_q = 0
            self.score = 0
            self.streak = 0
            self._show_question()

        btn_frame = tk.Frame(canvas, bg="#0a0a0a")
        canvas.create_window(450, 580, window=btn_frame)

        tk.Button(btn_frame, text="  ← BACK  ",
                  font=("Courier New", 12, "bold"),
                  bg="#222222", fg="#ffffff",
                  activebackground="#444444",
                  relief="flat", padx=16, pady=10,
                  cursor="hand2", command=self._show_splash).pack(side="left", padx=8)

        tk.Button(btn_frame, text="  START →  ",
                  font=("Courier New", 13, "bold"),
                  bg="#ffffff", fg="#000000",
                  activebackground="#cccccc",
                  relief="flat", padx=20, pady=10,
                  cursor="hand2", command=start_with_topics).pack(side="left", padx=8)

    # ── Clear window ─────────────────────────────────────────────────────────
    def _clear(self):
        if self.timer_id:
            self.after_cancel(self.timer_id)
            self.timer_id = None
        for w in self.winfo_children():
            w.destroy()

    # ── Question screen ───────────────────────────────────────────────────────
    def _show_question(self):
        self._clear()
        self.answered = False
        self.time_left = TIME_LIMIT

        q_data = self.active_questions[self.current_q]
        topic  = q_data["topic"]
        colors = TOPIC_COLORS[topic]
        bg     = colors["bg"]
        accent = colors["accent"]
        badge  = colors["badge"]

        self.configure(bg=bg)

        # ── Header bar ────────────────────────────────────────────────────────
        header = tk.Frame(self, bg=badge, height=54)
        header.pack(fill="x")
        header.pack_propagate(False)

        tk.Label(header, text=topic.upper(), font=self.f_topic,
                 bg=badge, fg="#ffffff").pack(side="left", padx=18, pady=14)

        q_num_txt = f"Q {self.current_q + 1} / {len(self.active_questions)}"
        tk.Label(header, text=q_num_txt, font=self.f_small,
                 bg=badge, fg="#ffffff").pack(side="right", padx=18)

        # Score display
        tk.Label(header, text=f"★ {self.score:,}", font=self.f_score,
                 bg=badge, fg="#ffd54f").pack(side="right", padx=4)

        if self.streak >= 2:
            tk.Label(header, text=f"🔥 ×{self.streak}", font=self.f_small,
                     bg=badge, fg="#ff8a65").pack(side="right", padx=4)

        # ── Progress bar ──────────────────────────────────────────────────────
        prog_bg = tk.Frame(self, bg="#1a1a1a", height=5)
        prog_bg.pack(fill="x")
        prog_fill_w = int(900 * (self.current_q / len(self.active_questions)))
        tk.Frame(self, bg=accent, height=5, width=prog_fill_w).place(x=0, y=54)

        # ── Timer ring area ───────────────────────────────────────────────────
        timer_frame = tk.Frame(self, bg=bg)
        timer_frame.pack(pady=(22, 0))

        self.timer_canvas = tk.Canvas(timer_frame, width=70, height=70,
                                      bg=bg, highlightthickness=0)
        self.timer_canvas.pack()
        self._draw_timer_arc(self.time_left)

        # ── Question text ─────────────────────────────────────────────────────
        q_frame = tk.Frame(self, bg=bg, padx=60)
        q_frame.pack(fill="x", pady=(10, 22))

        tk.Label(q_frame, text=q_data["q"],
                 font=self.f_q, bg=bg, fg="#ffffff",
                 wraplength=780, justify="center").pack()

        # ── Options ───────────────────────────────────────────────────────────
        opts_frame = tk.Frame(self, bg=bg)
        opts_frame.pack(fill="x", padx=70)

        self.opt_btns = []
        labels = ["A", "B", "C", "D"]

        for i, opt_text in enumerate(q_data["options"]):
            row = i // 2
            col = i % 2

            btn = tk.Button(
                opts_frame,
                text=f"  {labels[i]}.  {opt_text}",
                font=self.f_opt,
                bg="#1e1e1e", fg="#dddddd",          # bright white-grey — clearly readable
                activebackground=accent, activeforeground="#000000",
                relief="flat",
                anchor="w",
                padx=18, pady=14,
                cursor="hand2",
                command=lambda idx=i: self._select_answer(idx)
            )
            btn.grid(row=row, column=col, padx=8, pady=8, sticky="ew")
            opts_frame.columnconfigure(col, weight=1)
            self.opt_btns.append(btn)

        # ── Next button (hidden until answered) ───────────────────────────────
        self.next_btn = tk.Button(
            self, text="NEXT  →",
            font=("Courier New", 12, "bold"),
            bg=accent, fg="#000000",
            activebackground="#ffffff",
            relief="flat", padx=26, pady=10,
            cursor="hand2",
            command=self._next_question,
            state="disabled"
        )
        self.next_btn.pack(pady=20)

        # ── Feedback label ────────────────────────────────────────────────────
        self.feedback_lbl = tk.Label(self, text="", font=self.f_score, bg=bg)
        self.feedback_lbl.pack()

        self._tick_timer()

    # ── Timer arc ─────────────────────────────────────────────────────────────
    def _draw_timer_arc(self, seconds_left):
        c = self.timer_canvas
        c.delete("all")
        pct = seconds_left / TIME_LIMIT
        topic  = self.active_questions[self.current_q]["topic"]
        accent = TOPIC_COLORS[topic]["accent"]
        grey   = "#333333"
        c.create_oval(5, 5, 65, 65, outline=grey, width=5)
        if pct > 0:
            extent = -pct * 360
            c.create_arc(5, 5, 65, 65, start=90, extent=extent,
                         outline=accent, width=5, style="arc")
        color = "#ff5252" if seconds_left <= 5 else "#ffffff"
        c.create_text(35, 35, text=str(seconds_left), font=("Courier New", 16, "bold"),
                      fill=color)

    # ── Countdown tick ────────────────────────────────────────────────────────
    def _tick_timer(self):
        if self.answered:
            return
        self._draw_timer_arc(self.time_left)
        if self.time_left <= 0:
            self._select_answer(-1, timeout=True)
            return
        self.time_left -= 1
        self.timer_id = self.after(1000, self._tick_timer)

    # ── Answer selection ──────────────────────────────────────────────────────
    def _select_answer(self, idx, timeout=False):
        if self.answered:
            return
        self.answered = True
        if self.timer_id:
            self.after_cancel(self.timer_id)

        q_data  = self.active_questions[self.current_q]
        correct = q_data["answer"]
        topic   = q_data["topic"]
        colors  = TOPIC_COLORS[topic]
        accent  = colors["accent"]

        # ── Colour buttons based on correct / wrong ───────────────────────────
        for i, btn in enumerate(self.opt_btns):
            if i == correct:
                btn.configure(bg="#2e7d32", fg="#ffffff", disabledforeground="#ffffff")
            elif i == idx and idx != correct:
                btn.configure(bg="#c62828", fg="#ffffff", disabledforeground="#ffffff")
            else:
                btn.configure(bg="#111111", fg="#888888", disabledforeground="#888888")
            btn.configure(state="disabled")

        if idx == correct:
            bonus  = max(0, self.streak - 1) * 25
            earned = POINTS_PER_QUESTION + bonus + self.time_left * 2
            self.score += earned
            self.streak += 1
            txt = f"✓  Correct!   +{earned} pts"
            fg  = "#69f0ae"
        elif timeout:
            self.streak = 0
            txt = "⏱  Time's up!"
            fg  = "#ff8a65"
        else:
            self.streak = 0
            txt = f"✗  Wrong!  Answer: {q_data['options'][correct]}"
            fg  = "#ff5252"

        self.feedback_lbl.configure(text=txt, fg=fg, bg=colors["bg"])
        self.next_btn.configure(state="normal")

    # ── Next question ─────────────────────────────────────────────────────────
    def _next_question(self):
        self.current_q += 1
        if self.current_q >= len(self.active_questions):
            self._show_results()
        else:
            self._show_question()

    # ── Results screen ────────────────────────────────────────────────────────
    def _show_results(self):
        self._clear()
        self.configure(bg="#0a0a0a")

        canvas = tk.Canvas(self, bg="#0a0a0a", highlightthickness=0, width=900, height=650)
        canvas.pack(fill="both", expand=True)

        total_q   = len(self.active_questions)
        max_score = total_q * (POINTS_PER_QUESTION + TIME_LIMIT * 2)
        pct = (self.score / max_score * 100) if max_score > 0 else 0

        if pct >= 80:
            grade, color, msg = "EXCELLENT!", "#ffd700", "You're a Trivia Master! 🏆"
        elif pct >= 60:
            grade, color, msg = "GREAT JOB!", "#69f0ae", "Solid knowledge across topics!"
        elif pct >= 40:
            grade, color, msg = "GOOD TRY!", "#4fc3f7", "Keep practising!"
        else:
            grade, color, msg = "KEEP GOING!", "#ff8a65", "Every expert was once a beginner."

        canvas.create_text(450, 110, text="QUIZ COMPLETE", font=("Courier New", 18, "bold"),
                           fill="#555555")
        canvas.create_text(450, 195, text=grade, font=("Georgia", 54, "bold"), fill=color)
        canvas.create_text(450, 265, text=msg, font=("Georgia", 16), fill="#cccccc")

        canvas.create_line(200, 300, 700, 300, fill="#222222", width=1)

        canvas.create_text(450, 350, text=f"{self.score:,}", font=("Georgia", 48, "bold"),
                           fill="#ffffff")
        canvas.create_text(450, 400, text=f"out of ~{max_score:,} possible points  ({pct:.1f}%)",
                           font=("Courier New", 12), fill="#666666")

        y = 450
        canvas.create_text(450, y, text="TOPICS PLAYED", font=("Courier New", 11, "bold"),
                           fill="#444444")

        active_topics = [t for t in ALL_TOPICS if self.selected_topics.get(t, False)]
        colors_list   = [TOPIC_COLORS[t]["accent"] for t in active_topics]
        n = len(active_topics)
        spacing = 700 // max(n, 1)

        for i, (t, c) in enumerate(zip(active_topics, colors_list)):
            x = 100 + i * spacing + spacing // 2 - 60
            canvas.create_rectangle(x, 475, x + 120, 495, fill="#1a1a1a", outline="")
            fill_w = int(120 * (pct / 100))
            canvas.create_rectangle(x, 475, x + fill_w, 495, fill=c, outline="")
            canvas.create_text(x + 60, 510, text=t, font=("Courier New", 8), fill="#888888")

        btn_frame = tk.Frame(self, bg="#0a0a0a")
        btn_window = canvas.create_window(450, 580, window=btn_frame)

        tk.Button(btn_frame, text="  CHOOSE TOPICS  ",
                  font=("Courier New", 13, "bold"),
                  bg="#333333", fg="#ffffff",
                  activebackground="#555555",
                  relief="flat", padx=14, pady=10,
                  cursor="hand2", command=self._show_topic_select).pack(side="left", padx=6)

        tk.Button(btn_frame, text="  PLAY AGAIN  ",
                  font=("Courier New", 13, "bold"),
                  bg="#ffffff", fg="#000000",
                  activebackground="#cccccc",
                  relief="flat", padx=18, pady=10,
                  cursor="hand2", command=self._show_splash).pack(side="left", padx=6)

        tk.Button(btn_frame, text="  QUIT  ",
                  font=("Courier New", 13, "bold"),
                  bg="#222222", fg="#ffffff",
                  activebackground="#444444",
                  relief="flat", padx=18, pady=10,
                  cursor="hand2", command=self.destroy).pack(side="left", padx=6)


if __name__ == "__main__":
    app = QuizApp()
    app.mainloop()

