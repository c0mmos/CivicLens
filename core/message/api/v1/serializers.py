from rest_framework import serializers
from message.models import Conversation, Message
from accounts.models import Profile
from accounts.api.v1.serializers import ProfileSerializer

class MessageSerializer(serializers.ModelSerializer):

    class Meta:
        model = Message
        fields = ["id", "sender", "content", "is_read", "created_date"]
        read_only_fields = ["id", "sender", "is_read", "created_date"]

class ConversationParticipantsSerializer(serializers.ModelSerializer):

    class Meta:
        model = Profile
        fields = ['id', 'first_name', 'last_name', 'role', 'avatar']

    def to_representation(self, instance):
        rep = super().to_representation(instance)
        user = Profile.objects.get(id=rep['id'])
        rep['avatar'] = self.context['request'].build_absolute_uri(user.avatar.url)
        return rep

class ConversationsSerializer(serializers.ModelSerializer):
    last_message = serializers.SerializerMethodField()

    class Meta:
        model = Conversation
        fields = ['id', 'last_message']

    def get_last_message(self, obj):
        message = obj.latest_messages[0] if obj.latest_messages else None

        requested_user = self.context['request'].user.profile


        if not message:
            return None

        sender = ProfileSerializer(message.sender).data

        return {
            "id": message.id,
            "participants": ConversationParticipantsSerializer(obj.participants, many=True, context={'request': self.context['request']}).data,
            "content": message.content,
            "sender": {'id': sender['id'], 'first_name': sender['first_name'], 'last_name': sender['last_name'], 'avatar': sender['avatar']},
            "created_date": message.created_date,
            "is_mine": message.sender_id == requested_user.id,
            'is_read': message.is_read if message.sender.id == requested_user.id else None
        }


class ConversationsDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conversation
        fields = ['id', 'participants']


class ConversationCreateSerializer(serializers.ModelSerializer):
    participants_id = serializers.PrimaryKeyRelatedField(queryset=Profile.objects.all(), source='participants')

    class Meta:
        model = Conversation
        fields = ['participants_id']
