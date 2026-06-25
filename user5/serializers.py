from rest_framework import serializers
from .models import Boss

class BossSerializers(serializers.Serializer):
    class Meta:
        model = Boss
        fields = ('id','surname','age','gender')

    def create(self, validated_data):
        user = self.context['request'].user
        return Boss.objects.create(user=user, **validated_data)          

