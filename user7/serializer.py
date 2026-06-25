from rest_framework import serializers
from .models import Teacher

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ('id','jasaw_orin','telefon_nomer')


    def create(self, validated_data):
        user = self.context['request'].user
        return Teacher.objects.create(user=user, **validated_data)       

