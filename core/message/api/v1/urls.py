from django.urls import path
from . import views

urlpatterns = [
    path('conversations/', views.ConversationsApiView.as_view(), name='conversations')
]
