import json
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from .models import Message

def chat_view(request):
    return render(request, 'chatbot/chat.html')

def simple_rule_response(user_msg: str) -> str:
    msg = user_msg.lower()
    if any(word in msg for word in ['order', 'tracking', 'track', 'shipment']):
        return ('I can help with orders and tracking. '
                'Please provide your order number and I will check its status.')
    if any(word in msg for word in ['refund', 'return', 'money back']):
        return ("I'm sorry to hear you want a refund. "
                "Please tell me your order number and the reason and I will escalate to our returns team.")
    if any(word in msg for word in ['price', 'cost', 'how much']):
        return 'Prices vary by product. Tell me the product name and I can check.'
    if any(word in msg for word in ['hello', 'hi', 'hey']):
        return 'Hello! How can I assist you today?'
    if any(word in msg for word in ['agent', 'human', 'representative', 'support']):
        return 'I will connect you to a human agent. Please wait while I create a support ticket.'
    # fallback
    return ('Thanks for your message. Could you provide a bit more detail? '
            'If you prefer, type "agent" to connect with a human support representative.')

@csrf_exempt
def chat_api(request):
    if request.method != 'POST':
        return JsonResponse({'error': 'POST required'}, status=405)
    try:
        data = json.loads(request.body.decode('utf-8'))
        user_msg = data.get('message', '').strip()
    except Exception:
        return JsonResponse({'error': 'Invalid JSON'}, status=400)

    if not user_msg:
        return JsonResponse({'error': 'Empty message'}, status=400)

    # Save user message
    Message.objects.create(sender='user', text=user_msg)

    # Generate bot response (rule-based here)
    bot_reply = simple_rule_response(user_msg)

    # Save bot message
    Message.objects.create(sender='bot', text=bot_reply)

    return JsonResponse({'reply': bot_reply})
