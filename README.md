# Typing tutor

A simple web-application using Django framework for teaching you how to become a typing 10-fingered
overlord.

## Installation

### Clone the repository

```bash
git clone https://github.com/KetchuppOfficial/TypingTutor.git
```

### Create a virtual environment and install dependencies

Make user you've changed the current directory to the one of the project.

```bash
python3 -m venv .venv
.venv/bin/pip3 install -r requirements.txt
```

### Some necessary preliminary actions

```bash
.venv/bin/python3 manage.py makemigrations
.venv/bin/python3 manage.py migrate
.venv/bin/python3 manage.py loaddata lessons/fixtures/initial_lessons.json
```

### Actually run the application

```bash
.venv/bin/python3 manage.py runserver
```

## Some pictures

![frontal](/images/frontal.png)
![list](/images/lessons_list.png)
