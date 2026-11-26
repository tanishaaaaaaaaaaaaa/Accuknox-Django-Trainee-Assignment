# Accuknox Django Trainee Assignment

## Setup
pip install django
python manage.py migrate
python manage.py runserver

## Endpoints
- /q1/ - Signals are synchronous (caller blocks until receiver finishes)
- /q2/ - Signals run in the same thread as the caller
- /q3/ - Signals run in the same DB transaction (receiver's write is rolled back with the caller's)
- /rectangle/ - Rectangle class iteration demo

## Answers
**Q1:** Synchronous. Receiver sleeps 3s; caller's "after send" log appears only after it finishes.
**Q2:** Same thread. Thread names match in caller and receiver.
**Q3:** Same transaction. After forcing a rollback, both the Note and the receiver's AuditLog are gone.
