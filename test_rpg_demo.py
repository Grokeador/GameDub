"""
Interactive English RPG Dialogue Simulator — Built for Instant GameDub Live Testing
Zero UAC, zero 600MB download: click NEXT (or Space/Enter) to step through realistic RPG dialogues!
"""

import tkinter as tk

DIALOGUES = [
    ("ELDER VAREN", "Welcome, traveler. Dark storms have gathered over the Valley of Ash since the ancient seal broke."),
    ("LYRA THE SCOUT", "Careful! The eastern bridge is guarded by iron golems, and our torches will not last until dawn."),
    ("BLACKSMITH GORIN", "Take this tempered steel blade. It is light, sharp, and forged to pierce enchanted armor."),
    ("ELDER VAREN", "Find the three crystal shards hidden inside the sunken temple before the blood moon rises."),
    ("SHADOW KNIGHT", "You dare step into my fortress alone? Many brave heroes tried, and none ever returned!"),
    ("LYRA THE SCOUT", "Look at the glowing runes on the floor! Strike the crystal pillar when his shield drops!"),
    ("MERCHANT TOMAS", "Need healing potions or mana elixirs? I give a generous discount to anyone fighting the Shadow Knight."),
    ("ANCIENT ORACLE", "Remember this truth: strength without wisdom breaks like glass, while patience conquers every throne."),
    ("SHADOW KNIGHT", "Impossible! How did a mortal warrior learn the forgotten counter-strike of the Silver Order?"),
    ("ELDER VAREN", "Peace returns to the valley at last. Your legend will be sung in every tavern across the realm!"),
]


class TestRPGWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Chronicles of Ash — English RPG Test Game (for GameDub)")
        self.root.geometry("920x560+80+80")
        self.root.configure(bg="#0b1020")
        self.idx = 0

        # Atmospheric top scene canvas
        self.canvas = tk.Canvas(self.root, width=920, height=340, bg="#111827", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self._draw_scene()

        # Classic RPG dialogue box at the bottom (perfect target for GameDub Subtitle Box!)
        box = tk.Frame(self.root, bg="#0f172a", highlightbackground="#f59e0b", highlightthickness=3, padx=22, pady=16)
        box.pack(fill=tk.X, side=tk.BOTTOM, padx=18, pady=16)

        top_row = tk.Frame(box, bg="#0f172a")
        top_row.pack(fill=tk.X)
        self.speaker_lbl = tk.Label(top_row, text="", fg="#fbbf24", bg="#0f172a", font=("Segoe UI", 13, "bold"))
        self.speaker_lbl.pack(side=tk.LEFT)
        self.counter_lbl = tk.Label(top_row, text="", fg="#64748b", bg="#0f172a", font=("Consolas", 10))
        self.counter_lbl.pack(side=tk.RIGHT)

        self.dialogue_lbl = tk.Label(
            box,
            text="",
            fg="#ffffff",
            bg="#0f172a",
            font=("Segoe UI", 16, "bold"),
            wraplength=830,
            justify="left",
            anchor="w",
            height=3,
        )
        self.dialogue_lbl.pack(fill=tk.X, pady=(6, 10))

        ctrl = tk.Frame(box, bg="#0f172a")
        ctrl.pack(fill=tk.X)
        tk.Button(
            ctrl, text="◀ Previous", command=self.prev_line,
            bg="#334155", fg="#ffffff", font=("Segoe UI", 10, "bold"), relief=tk.FLAT, padx=16, pady=6, cursor="hand2"
        ).pack(side=tk.LEFT)
        tk.Label(
            ctrl, text="Drag GameDub's box over the white text above, then press NEXT (or Space)!",
            fg="#94a3b8", bg="#0f172a", font=("Segoe UI", 9)
        ).pack(side=tk.LEFT, padx=16)
        tk.Button(
            ctrl, text="Next Dialogue ▶", command=self.next_line,
            bg="#059669", fg="#ffffff", font=("Segoe UI", 10, "bold"), relief=tk.FLAT, padx=18, pady=6, cursor="hand2"
        ).pack(side=tk.RIGHT)

        self.root.bind("<space>", lambda _e: self.next_line())
        self.root.bind("<Return>", lambda _e: self.next_line())
        self.root.bind("<Right>", lambda _e: self.next_line())
        self.root.bind("<Left>", lambda _e: self.prev_line())
        self._render_line()

    def _draw_scene(self):
        c = self.canvas
        c.delete("all")
        # Starry sky + moon + distant dark castle silhouette
        c.create_rectangle(0, 0, 920, 340, fill="#0f172a", outline="")
        c.create_oval(740, 35, 825, 120, fill="#fef08a", outline="")
        c.create_polygon(0, 340, 140, 210, 310, 290, 480, 180, 680, 270, 920, 190, 920, 340, fill="#1e293b", outline="")
        c.create_rectangle(420, 150, 520, 270, fill="#020617", outline="#334155", width=2)
        c.create_rectangle(445, 110, 495, 155, fill="#020617", outline="#334155", width=2)
        c.create_oval(460, 180, 480, 200, fill="#f59e0b", outline="")
        c.create_text(460, 42, text="CHRONICLES OF ASH — LIVE RPG DIALOGUE TEST", fill="#34d399", font=("Segoe UI", 14, "bold"))

    def _render_line(self):
        spk, line = DIALOGUES[self.idx]
        self.speaker_lbl.config(text=f"⚔ {spk}")
        self.dialogue_lbl.config(text=line)
        self.counter_lbl.config(text=f"Dialogue {self.idx + 1} / {len(DIALOGUES)}")

    def next_line(self):
        self.idx = (self.idx + 1) % len(DIALOGUES)
        self._render_line()

    def prev_line(self):
        self.idx = (self.idx - 1) % len(DIALOGUES)
        self._render_line()

    def run(self):
        self.root.mainloop()


if __name__ == "__main__":
    TestRPGWindow().run()
