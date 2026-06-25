from rest_framework import serializers
from .models import Course

class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        fields = ('id','bio','title','username')

    def create(self, validated_data):
        user = self.context['request'].user
        return Course.objects.create(user=user, **validated_data)           