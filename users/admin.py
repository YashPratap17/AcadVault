from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, StudentProfile

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'user_type', 'department', 'is_staff')
    list_filter = ('user_type', 'department', 'is_staff')
    fieldsets = UserAdmin.fieldsets + (
        ('AcadVault Info', {'fields': ('user_type', 'student_id', 'department', 'phone_number', 'profile_picture')}),
    )

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'graduation_year', 'total_points')
    search_fields = ('user__username', 'user__email')