from rest_framework import serializers
from message.models import Conversation
from accounts.models import Profile
from accounts.api.v1.serializers import ProfileSerializer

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
            "content": message.content,
            "sender": {'id': sender['id'], 'first_name': sender['first_name'], 'last_name': sender['last_name'], 'avatar': sender['avatar']},
            "created_date": message.created_date,
            "is_mine": message.sender_id == user.id,
            'is_read': message.is_read if message.sender.id == user.id else None
        }