from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Message
from django.db.models import Q
from django.utils.dateformat import DateFormat
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
import json
# Create your views here.
# @login_required
# def ChatRoom(request, username):
#     r = User.objects.filter(username = username).first()
#     messages = Message.objects.filter(
#         (Q(sender = request.user) & Q(receiver=r)) |
#         (Q(sender = r) & Q(receiver= request.user))
#     ).order_by("timestamp")

#     if request.method == 'POST':
#         msg = request.POST.get('msg')
#         if msg:
#             Message.objects.create(
#                 sender = request.user,
#                 receiver = r,
#                 content = msg,
#                 is_seen=False
#             )

#     return render(request, "chat/chat.html",{"r":r, "messages":messages})
@login_required
def ChatRoom(request, username):
    r = User.objects.filter(username=username).first()

    # 👇 unseen messages ko seen karo
    Message.objects.filter(
        sender=r,
        receiver=request.user,
        is_seen=False
    ).update(is_seen=True)

    messages = Message.objects.filter(
        (Q(sender=request.user) & Q(receiver=r)) |
        (Q(sender=r) & Q(receiver=request.user))
    ).order_by("timestamp")

    if request.method == 'POST':
        msg = request.POST.get('msg')
        if msg:
            Message.objects.create(
                sender=request.user,
                receiver=r,
                content=msg,
                is_seen=False
            )

    return render(request, "chat/chat.html", {"r": r, "messages": messages})
@login_required
def get_messages(request, username):
    r = User.objects.filter(username = username).first()

    messages = Message.objects.filter(
        (Q(sender = request.user) & Q(receiver=r)) |
        (Q(sender = r) & Q(receiver= request.user))
    ).order_by("timestamp")

    messages_data = [
        {
        "sender" : message.sender.username,
        "content" : message.content,
        "timestamp": DateFormat(message.timestamp).format('H:i'),
         "is_seen": message.is_seen
        }
        for message in messages
    ]
    return JsonResponse({"messages":messages_data})

@login_required
def edit_message(request, msg_id):
    if request.method == 'POST':
        msg = get_object_or_404(Message, id=msg_id, sender=request.user)
        data = json.loads(request.body)
        msg.content = data.get('content', '').strip()
        msg.save()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=405)

@login_required
def delete_message(request, msg_id):
    if request.method == 'POST':
        msg = get_object_or_404(Message, id=msg_id, sender=request.user)
        msg.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False}, status=405)