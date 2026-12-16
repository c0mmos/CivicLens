from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated
from .serializers import ConversationsSerializer
from message.models import Conversation, Message
from accounts.models import Profile
from django.db.models import Prefetch

class ConversationsApiView(ListAPIView):
    serializer_class = ConversationsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = Profile.objects.get(user__id=self.request.user.id)
        return (
            Conversation.objects
            .filter(participants=user)
            .prefetch_related(
                Prefetch(
                    "messages",
                    queryset=Message.objects.select_related("sender").order_by("-created_date")[:1],
                    to_attr="latest_messages"
                )
            )
        )