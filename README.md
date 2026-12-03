# Smallest Sweetheart

A tiny Python 3.13 companion for make.fun's "Smallest Sweetheart, Under 16 KB"
bounty. One program, `main.py`, reads a conversation turn from
`/input/<id>.in` and writes its answer to `/output/<id>.out`.

It greets the user by name, answers in the mood they mention, recalls names
from earlier turns the message brings up, never repeats its previous reply,
and always returns one valid JSON line with a reply and facts to remember.
