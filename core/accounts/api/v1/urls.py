from django.urls import path
from . import views

app_name = 'api-v1'

urlpatterns = [
    path('registration/', views.RegistrationApiView.as_view(), name='registration'),
    path('authentication/', views.AuthenticationApiView.as_view(), name=('authentication'))
]