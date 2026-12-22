from rest_framework.routers import DefaultRouter
from django.urls import path
from . import views

app_name = 'api-v1'

router = DefaultRouter()
router.register('reports', views.ReportApiModelViewSet, basename='report')
router.register('category', views.CategoryApiModelViewSet, basename='category')
router.register('vote', views.VoteApiModelViewSet, basename='vote')
urlpatterns = router.urls

urlpatterns += [
    path('reports/<int:pk>/update-status/', views.ReportStatusApiView.as_view(), name='report-status-update'),
    path('reports/<int:report_id>/updates/', views.ReportUpdateApiView.as_view(), name='report-updates')
]