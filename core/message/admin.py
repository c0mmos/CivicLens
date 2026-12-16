from django.contrib import admin
from .models import Conversation, Message

# Register your models here.
class MessageAdmin(admin.ModelAdmin):
    model = Message
    list_display = ('conversation', 'sender', 'content', 'is_read', 'created_date')
    list_filter = ('sender', 'conversation', 'is_read')
    search_fields = ('content', )
    ordering = ('created_date', )

admin.site.register(Message, MessageAdmin)
admin.site.register(Conversation)