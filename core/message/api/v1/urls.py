from django.urls import path
from . import views

app_name = 'message-api-v1'

urlpatterns = [
    path('conversations/', views.ConversationsListApiView.as_view(), name='conversation-list'),
    path('conversations/add/', views.ConversationCreateApiView.as_view(), name='conversation-create'),
    path('conversations/<int:pk>/', views.ConversationsDetailApiView.as_view(), name='conversation-detail'),
    path('conversations/<int:conv_id>/messages/', views.MessageApiView.as_view(), name='message'),
    path('conversations/<int:conv_id>/messages/<int:pk>/', views.MessageApiView.as_view(), name='message-delete'),
    path('conversations/<int:conv_id>/messages/<int:pk>/read/', views.MessageApiView.as_view(), name='message-read')
]
