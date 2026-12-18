from rest_framework import serializers
from message.models import Conversation, Message
from accounts.models import Profile
from accounts.api.v1.serializers import ProfileSerializer

class MessageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Message
        fields = ["id", "sender", "content", "is_read", "created_date"]

class ConversationParticipantsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Profile
        fields = ['id', 'first_name', 'last_name', 'avatar']

class ConversationsSerializer(serializers.ModelSerializer):
    last_message = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ['id', 'last_message']

    def get_last_message(self, obj):
        message = obj.latest_messages[0] if obj.latest_messages else None

        requested_user = self.context['request'].user
        user = Profile.objects.get(user__id=requested_user.id)

        if not message:
            return None

        sender = ProfileSerializer(message.sender).data

        return {
            "id": message.id,
            "participants": ConversationParticipantsSerializer(obj.participants, many=True).data,
            "content": message.content,
            "sender": {'id': sender['id'], 'first_name': sender['first_name'], 'last_name': sender['last_name'], 'avatar': sender['avatar']},
            "created_date": message.created_date,
            "is_mine": message.sender_id == user.id,
            'is_read': message.is_read if message.sender.id == user.id else None
        }


class ConversationsDetailSerializer(serializers.ModelSerializer):
    messages = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ['id', 'messages']


    def get_messages(self, obj):
        messages = Message.objects.filter(conversation=obj).order_by('-created_date')
        return MessageSerializer(messages, many=True).data

class ConversationCreateSerializer(serializers.ModelSerializer):
    participants_id = serializers.PrimaryKeyRelatedField(queryset=Profile.objects.all(), source='participants')

    class Meta:
        model = Conversation
        fields = ['participants_id']
