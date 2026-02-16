# Hero Tracker

For keeping track of hero and monster health and stats in a TTRPG.

## Installation
- Requires Python 3.10 or higher
- Git clone the repository and cd into it
- Create a venv, for example: `python3 -m venv ~/.virtualenvs/djangodev`
- Activate it `source ~/.virtualenvs/djangodev/bin/activate`
- Install python packages `pip install -r requirements.txt`
- Create a .env file in the project root. Specify the SECRET_KEY and DEBUG setting you want to use, for example:
```
SECRET_KEY=my-secret-key
DEBUG=True
```

## Roadmap
- Display list of characters
- Make current HP editable in that view
- Split characters into players and monsters
- When character dies display differently e.g. greyed out
- GM view - can create monsters and add them to the main view
- Spell slot and ability tracker tracker, with "long rest" button to reset
