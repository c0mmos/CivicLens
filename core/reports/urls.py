from django.urls import path, include

app_name = 'reports'

urlpatterns = [
    path('api/v1/', include('reports.api.v1.urls'))
]
