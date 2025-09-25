### clone repo

`git clone git@github.com:bigit22/TestTaskTODOBot.git`

---

### create virtual environment

`python -m venv venv`

---

### make it active

`.\venv\Scripts\activate` or `source \venv\bin\activate` (not sure about linux-like)

---

### install the reqs

`pip install -r requirements.txt`

---

### configure environment

- create .env
- then define it with db url and bot token (check `.env.example`)

note: i use mysql but i'm almost sure it works with postgresql 

---

### run it finally

`python main.py`
`python3 main.py`

---

if u get an error - make sure your .env is utf-8 formatted

