#!/usr/bin/env python3
"""
Offline AI Question Maker — Simple Chat + Dictionary Lookup

- GUI mode: python ai_question_maker.py --gui
- CLI count: python ai_question_maker.py --count 5
- CLI interactive: python ai_question_maker.py --interactive

Every reply is short and simple.
If you ask for a word meaning and the word is in the dictionary, a plain dictionary definition is returned.
"""
import os
import random
import argparse
import sys
import re
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

BUNDLED_DICT = "dictionary.txt"
APP_TITLE = "Offline AI Question Maker (Simple Chat)"

# Short plain definitions for many bundled words.
DEFINITIONS = {
    "banana": "A long yellow fruit with soft sweet flesh.",
    "unicorn": "A mythical horse-like creature with one horn.",
    "pickle": "A cucumber preserved in brine or vinegar.",
    "toaster": "A kitchen appliance for browning bread.",
    "robot": "A machine that can carry out tasks automatically.",
    "alien": "A being from another world or planet.",
    "socks": "Garments worn on the feet inside shoes.",
    "giraffe": "A very tall African mammal with a long neck.",
    "noodle": "A long thin strip of dough used in cooking.",
    "cow": "A large farm animal kept for milk and meat.",
    "pizza": "A flat baked dish topped with sauce and cheese.",
    "marshmallow": "A soft sweet treat that is spongy.",
    "dinosaur": "A large extinct reptile from prehistoric times.",
    "hippopotamus": "A very large heavy African river mammal.",
    "ladder": "A device with rungs for climbing up and down.",
    "window": "An opening in a wall for light and air.",
    "sparkle": "To shine with small bright flashes of light.",
    "bubble": "A small round pocket of air in liquid or soap film.",
    "penguin": "A flightless seabird that lives in cold regions.",
    "jellybean": "A small bean-shaped candy with a chewy center.",
    "octopus": "A sea animal with a soft body and eight arms.",
    "cactus": "A desert plant that stores water and has spines.",
    "pajamas": "Clothes worn for sleeping.",
    "muffin": "A small domed quick-bread, sweet or savory.",
    "umbrella": "A device for protection from rain or sun.",
    "walrus": "A large sea mammal with tusks and whiskers.",
    "squirrel": "A small tree-climbing rodent with a bushy tail.",
    "taco": "A folded tortilla filled with meat, cheese or veg.",
    "laptop": "A portable computer you can use on your lap.",
    "moon": "The natural satellite that orbits the Earth.",
    "starfish": "A star-shaped sea creature.",
    "engine": "A machine that converts energy into motion.",
    "lava": "Hot molten rock that flows from a volcano.",
    "pickleball": "A paddle sport played on a small court.",
    "yodel": "A rapid change of voice pitch in singing.",
    "snorkel": "A tube for breathing while swimming face-down.",
    "porcupine": "A rodent covered with sharp quills.",
    "cabbage": "A leafy green or purple vegetable.",
    "sausage": "Ground seasoned meat packed in a casing.",
    "igloo": "A dome-shaped snow house used by some Arctic people.",
    "beetle": "An insect with a hard shell-like back.",
    "carrot": "An orange root vegetable that is crunchy and sweet.",
    "zeppelin": "A large airship filled with gas for lift.",
    "kiwi": "A small brown fruit with green flesh, or a bird from New Zealand.",
    "pancake": "A flat cake cooked on a griddle and often served with syrup.",
    "marble": "A small glass toy ball or a polished stone.",
    "saxophone": "A brass instrument used in jazz and classical music.",
    "notebook": "A book of blank pages for writing notes.",
    "cucumber": "A long green salad vegetable with watery flesh.",
    "sloth": "A slow-moving tree-dwelling mammal.",
    "pogo": "A stick with a spring used to hop up and down."
}

DEFAULT_MIN_WORD_LEN = 2
DEFAULT_MAX_WORD_LEN = 18

class OfflineAIQuestionMaker:
    def __init__(self, dict_path=None, seed=None, mode="mix", min_len=DEFAULT_MIN_WORD_LEN, max_len=DEFAULT_MAX_WORD_LEN):
        if seed is not None:
            random.seed(seed)
        self.mode = mode
        self.min_len = min_len
        self.max_len = max_len
        self.words = self._load_dictionary(dict_path)
        if not self.words:
            self.words = list(DEFINITIONS.keys())
        self.templates = self._build_templates()

    def _load_dictionary(self, dict_path):
        candidates = []
        if dict_path:
            candidates.append(dict_path)
        candidates += ["/usr/share/dict/words", "/usr/dict/words"]
        here = os.path.dirname(__file__)
        bundled = os.path.join(here, BUNDLED_DICT)
        candidates.append(bundled)

        for path in candidates:
            try:
                if path and os.path.exists(path):
                    with open(path, "r", encoding="utf-8", errors="ignore") as f:
                        words = []
                        for raw in f:
                            w = raw.strip()
                            if not w:
                                continue
                            # Allow simple words (letters, hyphen, apostrophe)
                            if not w.replace("-", "").replace("'", "").isalpha():
                                continue
                            w = w.lower()
                            if self.min_len <= len(w) <= self.max_len:
                                words.append(w)
                        # preserve order and dedupe
                        seen = set(); uniq = []
                        for w in words:
                            if w not in seen:
                                seen.add(w); uniq.append(w)
                        if uniq:
                            return uniq
            except Exception:
                continue
        return []

    def _build_templates(self):
        return [
            "If a {w1} could time travel, would it bring snacks for the {w2}?",
            "What's the etiquette for borrowing a {w1} from a {w2} that doesn't exist?",
            "How many {w1}s does it take to confuse a {w2}?",
            "Do {w1}s prefer jazz or {w2} for their breakfast ritual?",
            "Would you rather fight one {w1}-sized {w2} or {w2}-sized {w1}?"
        ]

    def _pick(self):
        return random.choice(self.words)

    def make_question(self, style=None):
        mode = style or self.mode
        t = random.choice(self.templates)
        needed = [p for p in ("w1", "w2", "w3", "w4") if "{" + p + "}" in t]
        # pick distinct when possible
        if len(self.words) >= len(needed):
            picks = random.sample(self.words, k=len(needed))
        else:
            picks = [self._pick() for _ in needed]
        mapping = {}
        for k, w in zip(needed, picks):
            mapping[k] = w.capitalize() if random.random() < 0.05 else w
        q = t.format(**mapping)
        if mode == "dumb" and random.random() < 0.45:
            q = "Stupid question: " + q
        elif mode == "funny" and random.random() < 0.45:
            q = q + " (Please answer with interpretive dance.)"
        q = q.strip()
        if not q.endswith("?"):
            q = q.rstrip(".") + "?"
        return q

    def has_word(self, word):
        return word.lower() in self.words

    def definition_for(self, word):
        w = word.lower()
        if w in DEFINITIONS:
            return DEFINITIONS[w]
        return None

# -----------------------
# Simple Chat UI (Tkinter)
# -----------------------
class SimpleChatUI:
    def __init__(self, master, ai: OfflineAIQuestionMaker):
        self.master = master
        self.ai = ai
        master.title(APP_TITLE)
        master.geometry("640x480")
        master.minsize(520, 360)

        self.frame = ttk.Frame(master, padding=8)
        self.frame.pack(fill="both", expand=True)

        self.chat = tk.Text(self.frame, height=18, wrap="word", state="disabled", font=("Segoe UI", 11))
        self.chat.pack(fill="both", expand=True, padx=4, pady=(0,6))

        bottom = ttk.Frame(self.frame)
        bottom.pack(fill="x")

        self.entry_var = tk.StringVar()
        self.entry = ttk.Entry(bottom, textvariable=self.entry_var)
        self.entry.pack(side="left", fill="x", expand=True, padx=(0,6))
        self.entry.bind("<Return>", lambda e: self.on_send())

        send_btn = ttk.Button(bottom, text="Send", command=self.on_send)
        send_btn.pack(side="left")

        gen_btn = ttk.Button(bottom, text="Ask", command=self.on_ask)
        gen_btn.pack(side="left", padx=(6,0))

        self.status = tk.StringVar(value=f"Words loaded: {len(self.ai.words)}")
        status_bar = ttk.Label(master, textvariable=self.status, relief="sunken", anchor="w")
        status_bar.pack(side="bottom", fill="x")

        # Greet
        self._append_bot("Hi. Type 'ask' for a question or 'define <word>' for a meaning.", simple=True)

    def _append_bot(self, text, simple=True):
        # simple flag keeps message short if needed; here we ensure messages are short
        self.chat.configure(state="normal")
        self.chat.insert("end", "AI: " + text.strip() + "\n\n")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def _append_user(self, text):
        self.chat.configure(state="normal")
        self.chat.insert("end", "You: " + text.strip() + "\n")
        self.chat.configure(state="disabled")
        self.chat.see("end")

    def on_send(self):
        msg = self.entry_var.get().strip()
        if not msg:
            return
        self.entry_var.set("")
        self._append_user(msg)
        resp = self.handle_message(msg)
        self._append_bot(resp)

    def on_ask(self):
        q = self.ai.make_question()
        self._append_user("ask")
        self._append_bot(q)

    def handle_message(self, msg):
        m = msg.strip()
        low = m.lower()

        # Detect explicit definition requests
        # Patterns: define X, definition of X, what does X mean, meaning of X
        define_match = re.search(r"\bdefine\s+([a-zA-Z'-]+)\b", low)
        if not define_match:
            define_match = re.search(r"\bdefinition of\s+([a-zA-Z'-]+)\b", low)
        if not define_match:
            define_match = re.search(r"\bwhat does\s+([a-zA-Z'-]+)\s+mean\b", low)
        if not define_match:
            define_match = re.search(r"\bmeaning of\s+([a-zA-Z'-]+)\b", low)

        if define_match:
            word = define_match.group(1).lower()
            if self.ai.has_word(word):
                d = self.ai.definition_for(word)
                if d:
                    return d  # simple plain definition
                return f"I don't have a definition for '{word}'."
            return f"'{word}' is not in my dictionary."

        # Single word: treat as definition request if word exists in dictionary
        if re.fullmatch(r"[a-zA-Z'-]+", low):
            word = low
            if self.ai.has_word(word):
                d = self.ai.definition_for(word)
                if d:
                    return d
                return f"I don't have a definition for '{word}'."
            # otherwise treat as a normal short response
            return "I don't know that word."

        # Ask for question
        if any(k in low for k in ("ask", "question", "give me a question")):
            return self.ai.make_question()

        # style requests
        if "funny" in low:
            return self.ai.make_question(style="funny")
        if "dumb" in low or "stupid" in low:
            return self.ai.make_question(style="dumb")

        # Simple fallback help message (short)
        return "I can ask a question or give a word meaning. Type 'ask' or 'define banana'."

# -----------------------
# CLI simple REPL
# -----------------------
def interactive_mode(ai):
    print("Simple chat. Type 'help' for commands.")
    while True:
        try:
            msg = input("You> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break
        if not msg:
            continue
        low = msg.lower().strip()
        if low in ("help", "?"):
            print("Commands: ask, define <word>, <word>, funny, dumb, exit")
            continue
        if low in ("exit", "quit"):
            print("Goodbye.")
            break
        # definition detection (same logic as GUI)
        define_match = re.search(r"\bdefine\s+([a-zA-Z'-]+)\b", low)
        if not define_match:
            define_match = re.search(r"\bdefinition of\s+([a-zA-Z'-]+)\b", low)
        if not define_match:
            define_match = re.search(r"\bwhat does\s+([a-zA-Z'-]+)\s+mean\b", low)
        if not define_match:
            define_match = re.search(r"\bmeaning of\s+([a-zA-Z'-]+)\b", low)
        if define_match:
            word = define_match.group(1).lower()
            if ai.has_word(word):
                d = ai.definition_for(word)
                if d:
                    print(d)
                else:
                    print(f"I don't have a definition for '{word}'.")
            else:
                print(f"'{word}' is not in my dictionary.")
            continue
        if re.fullmatch(r"[a-zA-Z'-]+", low):
            if ai.has_word(low):
                d = ai.definition_for(low)
                if d:
                    print(d)
                else:
                    print(f"I don't have a definition for '{low}'.")
            else:
                print("I don't know that word.")
            continue
        if any(k in low for k in ("ask", "question")):
            print(ai.make_question())
            continue
        if "funny" in low:
            print(ai.make_question(style="funny"))
            continue
        if "dumb" in low or "stupid" in low:
            print(ai.make_question(style="dumb"))
            continue
        print("I can ask a question or give a word meaning. Type 'ask' or 'define banana'.")

# -----------------------
# Main
# -----------------------
def main(argv=None):
    parser = argparse.ArgumentParser(description="Offline AI Question Maker — Simple Chat")
    parser.add_argument("--dict", dest="dict_path", help="Path to a local wordlist (one word per line).")
    parser.add_argument("--count", type=int, default=0, help="Print this many questions and exit.")
    parser.add_argument("--interactive", action="store_true", help="Start simple CLI chat.")
    parser.add_argument("--gui", action="store_true", help="Start the simple GUI chat.")
    parser.add_argument("--seed", type=int, help="Random seed for reproducible output.")
    args = parser.parse_args(argv)

    ai = OfflineAIQuestionMaker(dict_path=args.dict_path, seed=args.seed)

    if args.gui:
        try:
            root = tk.Tk()
        except Exception as e:
            print("Unable to start GUI:", e)
            sys.exit(1)
        app = SimpleChatUI(root, ai)
        root.mainloop()
        return

    if args.interactive:
        interactive_mode(ai)
        return

    if args.count and args.count > 0:
        for _ in range(args.count):
            print(ai.make_question())
        return

    # default: one simple question
    print(ai.make_question())

if __name__ == "__main__":
    main()