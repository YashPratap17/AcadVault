from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Activity, ActivityCategory
from .serializers import ActivitySerializer, ActivityCategorySerializer

class ActivityViewSet(viewsets.ModelViewSet):
    """
    ViewSet for handling Activity operations
    """
    serializer_class = ActivitySerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'category', 'date']
    
    # Add this queryset attribute to fix the router error
    queryset = Activity.objects.all()
    
    def get_queryset(self):
        """
        Filter activities based on user type
        """
        user = self.request.user
        if user.user_type == 'student':
            return Activity.objects.filter(student=user)
        elif user.user_type in ['faculty', 'admin']:
            return Activity.objects.all()
        return Activity.objects.none()
    
    def perform_create(self, serializer):
        """
        Automatically set the student to the current user when creating an activity
        """
        serializer.save(student=self.request.user)
    
    @action(detail=True, methods=['post'])
    def approve(self, request, pk=None):
        """
        Custom action to approve an activity
        """
        activity = self.get_object()
        if request.user.user_type not in ['faculty', 'admin']:
            return Response(
                {'error': 'Only faculty can approve activities'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        activity.status = 'approved'
        activity.save()
        return Response({'status': 'activity approved'})
    
    @action(detail=True, methods=['post'])
    def reject(self, request, pk=None):
        """
        Custom action to reject an activity
        """
        activity = self.get_object()
        if request.user.user_type not in ['faculty', 'admin']:
            return Response(
                {'error': 'Only faculty can reject activities'}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        feedback = request.data.get('feedback', '')
        activity.status = 'rejected'
        activity.save()
        return Response({'status': 'activity rejected'})

class ActivityCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """
    ViewSet for handling Activity Category operations (read-only)
    """
    queryset = ActivityCategory.objects.all()
    serializer_class = ActivityCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]