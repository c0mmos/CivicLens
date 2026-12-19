from django.urls import path, include

app_name = 'message'

urlpatterns = [
    path('api/v1/', include('message.api.v1.urls'))
]