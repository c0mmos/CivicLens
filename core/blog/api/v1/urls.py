from rest_framework.routers import DefaultRouter
from . import views

app_name = 'api-v1'

router = DefaultRouter()
router.register('post', views.PostApiModelViewSet, basename='post')
router.register('category', views.CategoryApiModelViewSet, basename='category')
urlpatterns = router.urls