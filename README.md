# Customer Support Chatbot (Django)

This is a minimal Django project that demonstrates a simple customer support chatbot.
The chatbot is rule-based and intended as a starting point you can extend with ML or API integrations.

## Quickstart (development)
1. Create a virtualenv and activate it:
   python -m venv venv
   source venv/bin/activate   # On Windows use `venv\Scripts\activate`

2. Install dependencies:
   pip install -r requirements.txt

3. Run migrations and start the server:
   python manage.py migrate
   python manage.py runserver

4. Open http://127.0.0.1:8000/ to access the chat UI.

## What is included
- A Django app `chatbot` with a simple AJAX chat UI.
- `/api/chat/` endpoint that accepts POST JSON `{{"message":"..."}}` and returns a JSON reply.
- Rule-based response logic in `chatbot/views.py` you can extend.

## Extend ideas
- Integrate with OpenAI or another LLM for smarter replies (store API keys securely).
- Add authentication and conversation history.
- Connect to a FAQ or Knowledge Base (search or embeddings).
