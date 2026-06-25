from rest_framework import serializers
from .models import Worker

class WorkerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Worker
        fields = ('id','name','notebook')

    def create(self, validated_data):
        user = self.context['request'].user
        return Worker.objects.create(user=user, **validated_data)     