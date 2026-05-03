# Daily Tools CLI

Personal CLI toolkit using Typer + Rich.

##

🚀 Install (via pipx)

```bash
pipx install -e .
```

##

🧪 Usage

```bash
ktools hello Kristian
ktools today
ktools count-lines file.txt
ktools make-note "Remember to check logs"
```

##

📦 Commands

- hello → greet
- today → show datetime
- count-lines → count lines in a file
- make-note → append to ~/notes.txt

##

🧠 Why this setup?

- Typer → clean CLI
- Rich → nice output
- pipx → isolated install (no global pollution)
