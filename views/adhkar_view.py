import os
import sys

# يخلّي الملفات اللي جنب بعض تشوف بعض سواء شغّلت الملف لوحده أو من main.py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import tkinter as tk
from tkinter import ttk
from datetime import datetime

import azkar_data
from home_view import (
    BG, CARD, BORDER, GREEN, GREEN_LIGHT, DARK, MUTED, GOLD, GOLD_BG, HIGHLIGHT,
    TRACK, FONT, MONO, ARABIC, Card, Sidebar, ProgressBar, DEMO_DATA,
)
from leaderboard_view import SegmentedToggle

GREEN_DARK = "#0C3F2C"
PILL_BG = "#EEF2EC"
TASBIH_POINTS_EACH = 1


def default_period():
    """قبل 3 العصر = صباح، بعده = مساء."""
    return "morning" if datetime.now().hour < 15 else "evening"


def short_label(text, words=4):
    """أول كام كلمة من الذكر عشان تظهر في القايمة."""
    if "﴿" in text:
        text = text.split("﴿", 1)[1]
    parts = text.split()
    label = " ".join(parts[:words])
    return label + ("…" if len(parts) > words else "")


def arabic_size(text):
    """الخط يصغر مع طول النص عشان يدخل في الكارت."""
    n = len(text)
    if n < 90:
        return 26
    if n < 200:
        return 22
    if n < 330:
        return 19
    return 15


# ==================================================================
# المنطق (من غير أي Tkinter): بنفصله عشان نقدر نختبره ونربطه بالداتابيز بعدين
# ==================================================================
class SessionState:
    """حالة جلسة واحدة (صباح أو مساء): كام مرة اتقال كل ذكر + إحنا فين."""

    def __init__(self, items, counts=None):
        self.items = items
        self.counts = counts if counts is not None else [0] * len(items)
        self.index = 0
        for i in range(len(items)):
            if not self.is_done(i):
                self.index = i
                break
        else:
            self.index = len(items) - 1

    def required(self, i=None):
        return self.items[self.index if i is None else i]["count"]

    def is_done(self, i):
        return self.counts[i] >= self.items[i]["count"]

    @property
    def current(self):
        return self.items[self.index]

    @property
    def done_items(self):
        return sum(1 for i in range(len(self.items)) if self.is_done(i))

    @property
    def total_items(self):
        return len(self.items)

    @property
    def is_complete(self):
        return self.done_items == self.total_items

    def tap(self):
        """يزوّد عدّاد الذكر الحالي. بيرجّع True لو الذكر خلص بالضغطة دي."""
        if self.is_done(self.index):
            return False
        self.counts[self.index] += 1
        return self.is_done(self.index)

    def go_to(self, i):
        self.index = max(0, min(i, len(self.items) - 1))

    def next(self):
        self.go_to(self.index + 1)

    def prev(self):
        self.go_to(self.index - 1)

    def go_to_next_unfinished(self):
        n = len(self.items)
        for step in range(1, n + 1):
            j = (self.index + step) % n
            if not self.is_done(j):
                self.index = j
                return True
        return False


# ==================================================================
# Widgets صغيرة
# ==================================================================
class LiveProgressBar(ProgressBar):
    """نفس ProgressBar بس نقدر نغيّر قيمته."""

    def set(self, value, maximum=None):
        self.value = value
        if maximum:
            self.maximum = maximum
        self._draw()


class TapButton(tk.Frame):
    """الزرار الأخضر الكبير: 'Tap to recite' + عدّاد صغير جواه."""

    def __init__(self, master, command):
        super().__init__(master, bg=GREEN, cursor="hand2")
        self.command = command
        self.enabled = True

        self.inner = tk.Frame(self, bg=GREEN)
        self.inner.pack(expand=True, pady=11)
        self.text_label = tk.Label(self.inner, text="☝  Tap to recite", bg=GREEN, fg="white",
                                   font=(FONT, 10, "bold"))
        self.text_label.pack(side="left", padx=(0, 10))
        self.count_label = tk.Label(self.inner, text="", bg=GREEN_DARK, fg="white",
                                    font=(MONO, 9, "bold"), padx=10, pady=1)
        self.count_label.pack(side="left")

        for w in (self, self.inner, self.text_label, self.count_label):
            w.bind("<Button-1>", self._click)

    def _click(self, _event=None):
        if self.enabled and self.command:
            self.command()

    def set(self, text, count_text="", enabled=True):
        self.enabled = enabled
        bg = GREEN if enabled else GREEN_LIGHT
        fg = "white" if enabled else GREEN
        self.config(bg=bg, cursor="hand2" if enabled else "arrow")
        self.inner.config(bg=bg)
        self.text_label.config(text=text, bg=bg, fg=fg)
        if count_text:
            self.count_label.config(text=count_text, bg=GREEN_DARK if enabled else "#BDE9CD",
                                    fg="white" if enabled else GREEN)
            self.count_label.pack(side="left")
        else:
            self.count_label.pack_forget()


class SmallIconButton(tk.Button):
    def __init__(self, master, text, command):
        super().__init__(
            master, text=text, command=command, bg="white", fg=DARK, relief="flat", bd=0,
            highlightthickness=1, highlightbackground=BORDER, activebackground="#F2F6F0",
            font=(FONT, 10), width=3, pady=5, cursor="hand2",
        )


class ScrollableList(tk.Frame):
    """قايمة بتتسكرول (Canvas + Scrollbar + Frame جواه)."""

    def __init__(self, master, height=340):
        super().__init__(master, bg=CARD)
        self.canvas = tk.Canvas(self, bg=CARD, highlightthickness=0, height=height)
        self.scrollbar = ttk.Scrollbar(self, orient="vertical", command=self.canvas.yview)
        self.inner = tk.Frame(self.canvas, bg=CARD)
        self._window = self.canvas.create_window((0, 0), window=self.inner, anchor="nw")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)
        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        self.inner.bind("<Configure>", lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all")))
        self.canvas.bind("<Configure>", lambda e: self.canvas.itemconfigure(self._window, width=e.width))
        self.canvas.bind("<Enter>", self._bind_wheel)
        self.canvas.bind("<Leave>", self._unbind_wheel)
        self.inner.bind("<Enter>", self._bind_wheel)

    def _bind_wheel(self, _e=None):
        self.canvas.bind_all("<MouseWheel>", self._on_wheel)
        self.canvas.bind_all("<Button-4>", lambda e: self.canvas.yview_scroll(-1, "units"))
        self.canvas.bind_all("<Button-5>", lambda e: self.canvas.yview_scroll(1, "units"))

    def _unbind_wheel(self, _e=None):
        self.canvas.unbind_all("<MouseWheel>")
        self.canvas.unbind_all("<Button-4>")
        self.canvas.unbind_all("<Button-5>")

    def _on_wheel(self, event):
        self.canvas.yview_scroll(int(-event.delta / 120), "units")

    def scroll_to_fraction(self, fraction):
        self.update_idletasks()
        self.canvas.yview_moveto(max(0.0, min(1.0, fraction)))


class ItemRow(tk.Frame):
    """صف واحد في قايمة 'Remaining in set'."""

    def __init__(self, master, index, item, on_select):
        super().__init__(master, bg=CARD, highlightthickness=1, highlightbackground=BORDER,
                         cursor="hand2")
        self.index = index
        self.item = item

        self.count_label = tk.Label(self, bg=CARD, fg=MUTED, font=(MONO, 8, "bold"))
        self.count_label.pack(side="left", padx=(10, 4), pady=8)

        right = tk.Frame(self, bg=CARD)
        right.pack(side="right", padx=(4, 10), pady=6)
        self.arabic_label = tk.Label(right, text=short_label(item["text"]), bg=CARD, fg=DARK,
                                     font=(ARABIC, 13))
        self.arabic_label.pack(anchor="e")
        self.title_label = tk.Label(right, text=item["title"], bg=CARD, fg=MUTED, font=(FONT, 7))
        self.title_label.pack(anchor="e")

        self.widgets = [self, self.count_label, right, self.arabic_label, self.title_label]
        for w in self.widgets:
            w.bind("<Button-1>", lambda e: on_select(index))

    def update_state(self, count, required, is_current):
        done = count >= required
        if done:
            bg, border, mark = GREEN_LIGHT, "#B7E4C7", "✓"
        elif is_current:
            bg, border, mark = HIGHLIGHT, GREEN, f"{count}/{required}"
        else:
            bg, border, mark = CARD, BORDER, f"{count}/{required}"
        self.config(bg=bg, highlightbackground=border, highlightthickness=2 if is_current else 1)
        for w in self.widgets:
            w.config(bg=bg)
        self.count_label.config(text=mark, fg=GREEN if done else MUTED)


# ==================================================================
# لوحة جلسة الأذكار (صباح / مساء)
# ==================================================================
class SessionPanel(tk.Frame):
    def __init__(self, master, period, progress, on_complete=None):
        super().__init__(master, bg=BG)
        self.period = period
        self.progress = progress
        self.on_complete = on_complete

        items = azkar_data.get_set(period)
        counts = progress.get(period)
        if counts is None or len(counts) != len(items):
            counts = [0] * len(items)
            progress[period] = counts
        self.state = SessionState(items, counts)
        self.rows = []
        self._build()
        self.refresh()
        self.bind("<space>", lambda e: self._tap())
        self.bind("<Right>", lambda e: self._step(1))
        self.bind("<Left>", lambda e: self._step(-1))
        self.focus_set()

    # ---------- البناء
    def _build(self):
        # uniform = الأعمدة تتقسم 3:2 بالظبط مهما كان حجم المحتوى
        self.columnconfigure(0, weight=3, uniform="cols")
        self.columnconfigure(1, weight=2, uniform="cols", minsize=270)

        # شريط التقدم
        bar = Card(self)
        bar.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 16))
        inner = tk.Frame(bar, bg=CARD)
        inner.pack(fill="x", padx=18, pady=12)
        self.progress_text = tk.Label(inner, bg=CARD, fg=DARK, font=(MONO, 9, "bold"))
        self.progress_text.pack(side="left")
        self.reward_label = tk.Label(inner, bg=CARD, fg=GOLD, font=(MONO, 9, "bold"))
        self.reward_label.pack(side="right")
        self.bar = LiveProgressBar(inner, 0, max(1, self.state.total_items))
        self.bar.pack(side="left", fill="x", expand=True, padx=14)

        # الكارت الكبير
        self.card = Card(self)
        self.card.grid(row=1, column=0, sticky="nsew", padx=(0, 16))
        self._build_item_card()

        # قايمة الباقي
        side = Card(self)
        side.grid(row=1, column=1, sticky="nsew")
        tk.Label(side, text="Remaining in set", bg=CARD, fg=DARK,
                 font=(FONT, 10)).pack(anchor="w", padx=16, pady=(14, 8))
        self.list = ScrollableList(side, height=330)
        self.list.pack(fill="both", expand=True, padx=(12, 8), pady=(0, 12))
        for i, item in enumerate(self.state.items):
            row = ItemRow(self.list.inner, i, item, self._select)
            row.pack(fill="x", pady=3, padx=(0, 4))
            self.rows.append(row)

    def _build_item_card(self):
        top = tk.Frame(self.card, bg=CARD)
        top.pack(fill="x", padx=22, pady=(16, 0))
        self.index_label = tk.Label(top, bg=CARD, fg=DARK, font=(MONO, 9, "bold"))
        self.index_label.pack(side="left")
        self.badge = tk.Label(top, bg=PILL_BG, fg=DARK, font=(MONO, 9, "bold"), padx=9, pady=2)
        self.badge.pack(side="right")

        self.title_label = tk.Label(self.card, bg=CARD, fg=MUTED, font=(FONT, 9))
        self.title_label.pack(pady=(12, 0))

        # منطقة النص العربي: ارتفاع أدنى 270، وبتكبر لوحدها لو الذكر طويل (مفيش قص)
        self.text_area = tk.Frame(self.card, bg=CARD)
        self.text_area.pack(fill="x", padx=22)
        self.text_area.rowconfigure(0, minsize=270, weight=1)
        self.text_area.columnconfigure(0, weight=1)
        self.text_label = tk.Label(self.text_area, bg=CARD, fg=DARK, justify="center")
        self.text_label.grid(row=0, column=0, pady=6)
        self.card.bind("<Configure>", lambda e: self.text_label.config(
            wraplength=max(220, e.width - 90)))

        self.source_label = tk.Label(self.card, bg=CARD, fg=MUTED, font=(FONT, 8))
        self.source_label.pack(pady=(0, 10))

        tk.Frame(self.card, bg=BORDER, height=1).pack(fill="x", padx=22)

        bottom = tk.Frame(self.card, bg=CARD)
        bottom.pack(fill="x", padx=22, pady=14)
        SmallIconButton(bottom, "←", lambda: self._step(-1)).pack(side="left")
        SmallIconButton(bottom, "→", lambda: self._step(1)).pack(side="left", padx=(8, 16))
        self.tap_button = TapButton(bottom, self._tap)
        self.tap_button.pack(side="left", fill="x", expand=True)

    # ---------- التفاعل
    def _tap(self):
        if self.state.is_complete:
            return
        finished = self.state.tap()
        self.refresh()
        if finished:
            if self.state.is_complete:
                self._complete()
            else:
                self.after(280, self._advance)
        self.focus_set()

    def _advance(self):
        if not self.winfo_exists():
            return
        self.state.go_to_next_unfinished()
        self.refresh()

    def _step(self, delta):
        self.state.next() if delta > 0 else self.state.prev()
        self.refresh()
        self.focus_set()

    def _select(self, index):
        self.state.go_to(index)
        self.refresh()
        self.focus_set()

    def _complete(self):
        key = f"{self.period}_awarded"
        if not self.progress.get(key):
            self.progress[key] = True
            if callable(self.on_complete):
                self.on_complete(self.period, azkar_data.SESSION_REWARD)

    # ---------- التحديث
    def refresh(self):
        s = self.state
        item = s.current
        done = s.is_complete

        self.progress_text.config(text=f"{s.done_items} / {s.total_items}")
        self.bar.set(s.done_items, s.total_items)
        if done:
            self.reward_label.config(text=f"✓ Completed · +{azkar_data.SESSION_REWARD} pts earned", fg=GREEN)
        else:
            self.reward_label.config(text=f"+{azkar_data.SESSION_REWARD} pts on completion", fg=GOLD)

        self.index_label.config(text=f"Invocation {s.index + 1} of {s.total_items}")
        self.badge.config(text=f"{item['count']}×")
        self.title_label.config(text=item["title"])
        self.text_label.config(text=item["text"], font=(ARABIC, arabic_size(item["text"]), "bold"))
        self.source_label.config(text=item["source"])

        count, required = s.counts[s.index], s.required()
        if done:
            self.tap_button.set("✓  Session completed", "", enabled=False)
        elif count >= required:
            self.tap_button.set("✓  Done", f"{required} / {required}", enabled=False)
        else:
            self.tap_button.set("☝  Tap to recite", f"{count} / {required}", enabled=True)

        for i, row in enumerate(self.rows):
            row.update_state(s.counts[i], s.required(i), i == s.index)
        self.list.scroll_to_fraction((s.index - 2) / max(1, s.total_items))


# ==================================================================
# لوحة التسبيح الحر (بونص)
# ==================================================================
class TasbihPanel(tk.Frame):
    TARGETS = [("0", "∞"), ("33", "33"), ("99", "99"), ("100", "100")]
    SIZE = 170

    def __init__(self, master, progress, on_tap=None):
        super().__init__(master, bg=BG)
        self.progress = progress
        self.on_tap = on_tap
        self.today = progress.setdefault("tasbih", {d["key"]: 0 for d in azkar_data.TASBIH})
        self.selected = azkar_data.TASBIH[0]
        self.session_count = 0
        self.target = 0
        self.rows = {}
        self._build()
        self.refresh()

    def _build(self):
        # uniform = الأعمدة تتقسم 3:2 بالظبط مهما كان حجم المحتوى
        self.columnconfigure(0, weight=3, uniform="cols")
        self.columnconfigure(1, weight=2, uniform="cols", minsize=270)

        bar = Card(self)
        bar.grid(row=0, column=0, columnspan=2, sticky="ew", pady=(0, 16))
        inner = tk.Frame(bar, bg=CARD)
        inner.pack(fill="x", padx=18, pady=12)
        self.total_label = tk.Label(inner, bg=CARD, fg=DARK, font=(MONO, 9, "bold"))
        self.total_label.pack(side="left")
        tk.Label(inner, text=f"+{TASBIH_POINTS_EACH} pt per recitation", bg=CARD, fg=GOLD,
                 font=(MONO, 9, "bold")).pack(side="right")

        # الكارت الكبير
        card = Card(self)
        card.grid(row=1, column=0, sticky="nsew", padx=(0, 16))

        top = tk.Frame(card, bg=CARD)
        top.pack(fill="x", padx=22, pady=(16, 0))
        tk.Label(top, text="Free Tasbih", bg=CARD, fg=DARK, font=(MONO, 9, "bold")).pack(side="left")
        tk.Label(top, text="BONUS", bg=GOLD_BG, fg=GOLD, font=(MONO, 8, "bold"),
                 padx=8, pady=2).pack(side="right")

        self.dhikr_label = tk.Label(card, bg=CARD, fg=GREEN, font=(ARABIC, 32, "bold"))
        self.dhikr_label.pack(pady=(14, 0))
        self.dhikr_sub = tk.Label(card, bg=CARD, fg=MUTED, font=(FONT, 9))
        self.dhikr_sub.pack()

        s = self.SIZE
        self.circle = tk.Canvas(card, width=s, height=s, bg=CARD, highlightthickness=0, cursor="hand2")
        self.circle.pack(pady=14)
        self.circle.bind("<Button-1>", lambda e: self._tap())

        targets = tk.Frame(card, bg=CARD)
        targets.pack()
        tk.Label(targets, text="Target", bg=CARD, fg=MUTED, font=(FONT, 9)).pack(side="left", padx=(0, 8))
        SegmentedToggle(targets, options=self.TARGETS, selected="0",
                        on_change=self._set_target).pack(side="left")

        bottom = tk.Frame(card, bg=CARD)
        bottom.pack(fill="x", padx=22, pady=(14, 16))
        self.session_label = tk.Label(bottom, bg=CARD, fg=MUTED, font=(FONT, 9))
        self.session_label.pack(side="left")
        reset = tk.Label(bottom, text="Reset counter", bg=CARD, fg=GREEN, font=(FONT, 9), cursor="hand2")
        reset.pack(side="right")
        reset.bind("<Button-1>", lambda e: self._reset())

        # قايمة الأذكار
        side = Card(self)
        side.grid(row=1, column=1, sticky="nsew")
        tk.Label(side, text="Choose a dhikr", bg=CARD, fg=DARK,
                 font=(FONT, 10)).pack(anchor="w", padx=16, pady=(14, 8))
        for d in azkar_data.TASBIH:
            self._make_row(side, d)
        tk.Frame(side, bg=CARD, height=8).pack()

    def _make_row(self, parent, d):
        row = tk.Frame(parent, bg=CARD, highlightthickness=1, highlightbackground=BORDER, cursor="hand2")
        row.pack(fill="x", padx=16, pady=3)
        count = tk.Label(row, bg=CARD, fg=MUTED, font=(MONO, 8, "bold"))
        count.pack(side="left", padx=(10, 4), pady=8)
        right = tk.Frame(row, bg=CARD)
        right.pack(side="right", padx=(4, 10), pady=5)
        ar = tk.Label(right, text=d["text"], bg=CARD, fg=DARK, font=(ARABIC, 14))
        ar.pack(anchor="e")
        en = tk.Label(right, text=d["label"], bg=CARD, fg=MUTED, font=(FONT, 7))
        en.pack(anchor="e")
        widgets = [row, count, right, ar, en]
        for w in widgets:
            w.bind("<Button-1>", lambda e, dd=d: self._choose(dd))
        self.rows[d["key"]] = (row, count, widgets)

    # ---------- التفاعل
    def _choose(self, d):
        self.selected = d
        self.session_count = 0
        self.refresh()

    def _set_target(self, key):
        self.target = int(key)
        self.refresh()

    def _reset(self):
        self.session_count = 0
        self.refresh()

    def _tap(self):
        self.session_count += 1
        self.today[self.selected["key"]] += 1
        if callable(self.on_tap):
            self.on_tap(self.selected["key"], TASBIH_POINTS_EACH)
        self.refresh()

    # ---------- الرسم
    def refresh(self):
        total = sum(self.today.values())
        self.total_label.config(text=f"Today's tasbih: {total}  ·  +{total * TASBIH_POINTS_EACH} pts")
        self.dhikr_label.config(text=self.selected["text"])
        self.dhikr_sub.config(text=self.selected["label"])
        self.session_label.config(text=f"This round: {self.session_count}")
        self._draw_circle()

        for key, (row, count, widgets) in self.rows.items():
            is_sel = key == self.selected["key"]
            bg = HIGHLIGHT if is_sel else CARD
            row.config(bg=bg, highlightbackground=GREEN if is_sel else BORDER,
                       highlightthickness=2 if is_sel else 1)
            for w in widgets:
                w.config(bg=bg)
            count.config(text=str(self.today[key]))

    def _draw_circle(self):
        c, s, pad = self.circle, self.SIZE, 8
        c.delete("all")
        c.create_oval(pad, pad, s - pad, s - pad, fill=GREEN, outline="")
        if self.target:
            c.create_oval(pad - 6, pad - 6, s - pad + 6, s - pad + 6, outline=TRACK, width=5)
            frac = min(1.0, self.session_count / self.target)
            if frac >= 1:
                c.create_oval(pad - 6, pad - 6, s - pad + 6, s - pad + 6, outline=GOLD, width=5)
            elif frac > 0:
                c.create_arc(pad - 6, pad - 6, s - pad + 6, s - pad + 6, start=90,
                             extent=-360 * frac, style="arc", outline=GOLD, width=5)
        c.create_text(s / 2, s / 2 - 6, text=str(self.session_count), fill="white",
                      font=(MONO, 34, "bold"))
        hint = "Tap" if not self.target else f"of {self.target}"
        c.create_text(s / 2, s / 2 + 30, text=hint, fill="#BDE9CD", font=(FONT, 9))


# ==================================================================
# الشاشة الرئيسية
# ==================================================================
class AdhkarView(tk.Frame):
    """
    data                 : بيانات المستخدم (للشريط الجانبي)
    period               : "morning" أو "evening" أو "tasbih" (الافتراضي حسب الوقت)
    progress             : dict بيحتفظ بالتقدم لما تروح شاشة وترجع (App يمسكه)
    on_navigate          : callback للتنقل بين الصفحات
    on_session_complete  : on_session_complete(period, points) لما تخلص جلسة
    on_tasbih            : on_tasbih(dhikr_key, points) مع كل ضغطة تسبيح
    """

    def __init__(self, master, data=None, period=None, progress=None, on_navigate=None,
                 on_session_complete=None, on_tasbih=None, **kwargs):
        super().__init__(master, bg=BG, **kwargs)
        self.data = data or DEMO_DATA
        self.progress = progress if progress is not None else {}
        self.on_navigate = on_navigate
        self.on_session_complete = on_session_complete
        self.on_tasbih = on_tasbih
        self.tab = period or default_period()
        self.body = None
        self._build()

    def _build(self):
        self.columnconfigure(1, weight=1)
        self.rowconfigure(0, weight=1)

        Sidebar(self, self.data, active="adhkar", on_navigate=self.on_navigate).grid(
            row=0, column=0, sticky="ns")
        tk.Frame(self, bg=BORDER, width=1).grid(row=0, column=0, sticky="nse")

        self.content = tk.Frame(self, bg=BG)
        self.content.grid(row=0, column=1, sticky="nsew", padx=26, pady=22)
        self.content.columnconfigure(0, weight=1)

        self._header().grid(row=0, column=0, sticky="ew", pady=(0, 18))
        self._show(self.tab)

    def _header(self):
        header = tk.Frame(self.content, bg=BG)
        titles = tk.Frame(header, bg=BG)
        titles.pack(side="left")
        tk.Label(titles, text="Morning & Evening Adhkar", bg=BG, fg=DARK,
                 font=(FONT, 19, "bold")).pack(anchor="w")
        tk.Label(titles, text="Tap the counter as you recite each invocation in Arabic",
                 bg=BG, fg=MUTED, font=(FONT, 9)).pack(anchor="w")
        tk.Label(titles, text=f"Source: {azkar_data.SOURCE_NAME}", bg=BG, fg=MUTED,
                 font=(FONT, 8)).pack(anchor="w")

        SegmentedToggle(
            header,
            options=[("morning", "☀  Morning"), ("evening", "☾  Evening"), ("tasbih", "☝  Tasbih · Bonus")],
            selected=self.tab,
            on_change=self._show,
        ).pack(side="right", anchor="n")
        return header

    def _show(self, tab):
        self.tab = tab
        if self.body:
            self.body.destroy()
        if tab == "tasbih":
            self.body = TasbihPanel(self.content, self.progress, on_tap=self.on_tasbih)
        else:
            self.body = SessionPanel(self.content, tab, self.progress,
                                     on_complete=self.on_session_complete)
        self.body.grid(row=1, column=0, sticky="nsew")


# ------------------------------------------------------------------
# تشغيل الملف لوحده للتجربة: py adhkar_view.py
# ------------------------------------------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("DailyZikr")
    root.geometry("990x790")
    AdhkarView(
        root,
        on_navigate=print,
        on_session_complete=lambda period, pts: print("session done:", period, pts),
        on_tasbih=lambda key, pts: None,
    ).pack(fill="both", expand=True)
    root.mainloop()
