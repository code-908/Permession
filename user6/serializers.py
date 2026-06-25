from rest_framework import serializers
from .models import Student

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ('id','name','age','username')

    def create(self, validated_data):
        user = self.context['request'].user
        return Student.objects.create(user=user, **validated_data)     