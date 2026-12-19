from rest_framework.pagination import CursorPagination

class MessagePagination(CursorPagination):
    page_size = 30
    ordering = '-created_date'
    cursor_query_param = 'cursor'