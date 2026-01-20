# Offline AI Question Maker — Simple Chat + Dictionary Lookup

A small offline "AI" question maker with a simple chat interface (Tkinter). Every reply is short and simple. If you ask for the meaning of any word that exists in the bundled dictionary, the program returns a plain dictionary definition (no AI generation).

Features
- Simple chat-style UI: type messages and get short replies.
- Generate dumb/funny questions with "ask" or "question".
- Ask for word meanings: "define banana", "what does toaster mean", or just type a single word that exists in the dictionary.
- Local, offline dictionary lookup — no network, no external libraries.
- CLI support for quick generation or starting the REPL mode.

Files
- `ai_question_maker.py` — main script (GUI + CLI)
- `dictionary.txt` — bundled fallback word list (also used to detect which words are allowed for definition lookup)
- `README.md` — this file

Quick start — GUI (recommended)
- Run:
  ```
  python ai_question_maker.py --gui
  ```
- Chat examples:
  - "ask"
  - "funny"
  - "define banana"
  - "what does toaster mean"
  - "banana" (single word, returns definition if banana is in dictionary)

CLI
- Print 3 questions:
  ```
  python ai_question_maker.py --count 3
  ```
- Start simple interactive REPL:
  ```
  python ai_question_maker.py --interactive
  ```

Notes
- Definitions are simple, short, and come from the built-in definitions dictionary. If a word appears in `dictionary.txt` but has no stored definition, the app will respond "I don't have a definition for 'word'."
- If you want more definitions added, tell me which words and I will add them.