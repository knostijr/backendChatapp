import json
from django.http import JsonResponse
from .models import Chat

def chat_view(request):
    if request.method == "GET":
        chats = Chat.objects.all().order_by("-created_at")
        data = [
            {"name": c.name, "message": c.message, "created_at": c.created_at}
            
            for c in chats
        ]
        return JsonResponse(data, safe=False)

    elif request.method == "POST":
        try:
            body = json.loads(request.body)
            name = body.get("name")
            message = body.get("message")

            new_chat = Chat.objects.create(name=name, message=message)

            return JsonResponse(
                {"status": "success", "id": new_chat.id},
                status=201
            )
        except:
            return JsonResponse({"status": "error"}, status=400)
