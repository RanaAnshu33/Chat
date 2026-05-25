
from django.urls import path
from . import views

urlpatterns = [
    path('<str:username>/', views.ChatRoom, name="chat"),
    path('<str:username>/get_messages/', views.get_messages, name="get_messages"),
    path('chat/message/<int:msg_id>/edit/',   views.edit_message,   name='edit_message'),
    path('chat/message/<int:msg_id>/delete/', views.delete_message, name='delete_message'),
]