from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .serializers import ConversationsSerializer, ConversationsDetailSerializer, MessageSerializer, ConversationCreateSerializer
from message.models import Conversation, Message
from django.db.models import Prefetch, Q, Count, Max
from rest_framework import mixins
from django.shortcuts import get_object_or_404
from rest_framework.response import Response
from rest_framework import status
from .pagination import MessagePagination
from .permissions import IsOwnerOrReadOnly

class ConversationsListApiView(generics.ListAPIView):
    serializer_class = ConversationsSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Conversation.objects
            .filter(participants=self.request.user.profile)
            .annotate(last_message_date=Max('messages__created_date'))
            .order_by('-last_message_date')
            .prefetch_related(
                Prefetch(
                    "messages",
                    queryset=Message.objects.select_related("sender").order_by("-created_date")[:1],
                    to_attr="latest_messages"
                )
            )
        )


class ConversationCreateApiView(generics.CreateAPIView):
    serializer_class = ConversationCreateSerializer
    permission_classes = [IsAuthenticated]
    queryset = Conversation.objects.all()

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        current_user = request.user.profile
        other_user = serializer.validated_data['participants']

        if current_user == other_user:
            return Response({'error': 'you cant start a conversation with yourself!'}, status=status.HTTP_400_BAD_REQUEST)

        
        conversation = (
            Conversation.objects
            .annotate(participant_count=Count('participants', distinct=True))
            .filter(
                participants=current_user
            )
            .filter(
                participants=other_user,
                participant_count=2
            )
            .first()
        )

        if conversation is None:
            conversation = Conversation.objects.create()
            conversation.participants.add(current_user, other_user)
            return Response({'conversation_id': conversation.id}, status=status.HTTP_201_CREATED)
        else:
            return Response({'conversation_id': conversation.id})
    
class ConversationsDetailApiView(generics.RetrieveAPIView):
    serializer_class = ConversationsDetailSerializer
    permission_classes = [IsAuthenticated]
    queryset = Conversation.objects.all()

    def get_queryset(self):
        return Conversation.objects.filter(participants__user=self.request.user).distinct()


class MessageApiView(generics.ListAPIView, mixins.CreateModelMixin, mixins.DestroyModelMixin, mixins.UpdateModelMixin):
    serializer_class = MessageSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]
    pagination_class = MessagePagination

    def get_queryset(self):
        return Message.objects.filter(conversation__participants__user=self.request.user, conversation__id=self.kwargs['conv_id'], sender__user=self.request.user).distinct()

    def perform_create(self, serializer):
        conversation = get_object_or_404(Conversation, id=self.kwargs['conv_id'], participants__user=self.request.user)
        serializer.save(conversation=conversation, sender=self.request.user.profile)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        conversation = get_object_or_404(Conversation, id=self.kwargs['conv_id'], participants__user=self.request.user)
        last_message_id = request.data.get('last_message_id')

        if not last_message_id:
            return Response({'error': 'last_message_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        last_message = get_object_or_404(Message, id=last_message_id, conversation=conversation)
        messages = Message.objects.filter(
            conversation=conversation,
            is_read=False
        ).filter(
            Q(created_date__lt=last_message.created_date) |
            Q(
                created_date=last_message.created_date,
                id__lte=last_message.id
            )
        ).exclude(
            sender=request.user.profile
        )

        updated_count = messages.update(is_read=True)
        return Response({"message": "Messages marked as seen", "updated_count": updated_count}, status=status.HTTP_204_NO_CONTENT)


    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
