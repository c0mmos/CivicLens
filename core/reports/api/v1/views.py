from rest_framework.viewsets import ModelViewSet
from rest_framework import generics, status
from rest_framework.response import Response
from reports.models import Report, Category, Vote, ReportUpdate
from rest_framework.permissions import IsAuthenticated
from .serializers import ReportSerializer, CategorySerializer, VoteSerializer, ReportStatusSerializer, ReportUpdateSerializer
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .pagination import CustomPagination
from .permissions import IsOwnerOrReadOnly

class ReportApiModelViewSet(ModelViewSet):
    serializer_class = ReportSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]
    queryset = Report.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'created_by', 'status']
    search_fields = ['title', 'description']
    ordering_fields = ['-created_at']
    pagination_class = CustomPagination


class CategoryApiModelViewSet(ModelViewSet):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]
    queryset = Category.objects.all()
    filter_backends = [SearchFilter]
    search_fields = ['title', 'description']

class VoteApiModelViewSet(ModelViewSet):
    serializer_class = VoteSerializer
    permission_classes = [IsAuthenticated, IsOwnerOrReadOnly]
    queryset = Vote.objects.all()
    filter_backends = [OrderingFilter]
    ordering_fields = ['-created_date']

class ReportStatusApiView(generics.UpdateAPIView):
    serializer_class = ReportStatusSerializer
    permission_classes = [IsAuthenticated]
    queryset = Report.objects.all()

    def put(self, request, *args, **kwargs):
        report = self.get_object()

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        old_status = report.status
        new_status = serializer.validated_data.get('status')
        description = serializer.validated_data.get('update_description')

        if old_status == new_status:
            return Response({'detail': 'report already has this status'}, status=status.HTTP_400_BAD_REQUEST)

        report.status = new_status
        report.save(update_fields=['status'])

        ReportUpdate.objects.create(
            report=report,
            old_status=old_status,
            new_status=new_status,
            created_by=request.user.profile,
            description=description
        )

        return Response({'detail': 'report updated successfully'}, status=status.HTTP_200_OK)

class ReportUpdateApiView(generics.ListAPIView):
    serializer_class = ReportUpdateSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ReportUpdate.objects.filter(report=self.kwargs['report_id']).select_related('created_by').order_by('-created_date')