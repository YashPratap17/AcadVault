from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.contrib.auth import views as auth_views
from django.views.generic import TemplateView
from rest_framework.routers import DefaultRouter

# Import your viewsets
from activities.views import ActivityViewSet, ActivityCategoryViewSet

# Create router instance
router = DefaultRouter()

# Register viewsets with explicit basenames
router.register(r'activities', ActivityViewSet, basename='activity')
router.register(r'categories', ActivityCategoryViewSet, basename='category')

urlpatterns = [
    # Admin URL
    path('admin/', admin.site.urls),
    
    # Frontend URLs
    path('', TemplateView.as_view(template_name='dashboard.html'), name='home'),
    path('dashboard/', TemplateView.as_view(template_name='dashboard.html'), name='dashboard'),
    
    # Authentication URLs
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    # API URLs - Versioned
    path('api/v1/', include(router.urls)),
    
    # REST Framework authentication URLs
    path('api/auth/', include('rest_framework.urls', namespace='rest_framework')),
]

# Serve static files during development
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)