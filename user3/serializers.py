from rest_framework import serializers
from .models import Phone

class PhoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = Phone
        fields = ('id', 'name', 'phone', 'email')


    def create(self, validated_data):
        user = self.context['request'].user
        return Phone.objects.create(user=user, **validated_data)    