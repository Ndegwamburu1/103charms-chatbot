from django.http import JsonResponse
from django.shortcuts import render
import json
from .chatbot import get_bot_response

def index(request):
    return render(request, "home/index.html")

def chat(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            message = data.get("message", "")

            reply = get_bot_response(message, user_id="web_user")

            return JsonResponse({"reply": reply})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"error": "Invalid request"}, status=400)
