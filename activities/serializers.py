from rest_framework import serializers
from .models import Activity, ActivityCategory
from users.models import CustomUser

class ActivityCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ActivityCategory
        fields = '__all__'

class ActivitySerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.get_full_name', read_only=True)
    student_id = serializers.CharField(source='student.student_id', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Activity
        fields = [
            'id', 'title', 'description', 'category', 'category_name',
            'date', 'proof_url', 'status', 'points_earned', 'skills_gained',
            'student', 'student_name', 'student_id', 'created_at'
        ]
        read_only_fields = ('student', 'status', 'points_earned', 'created_at')