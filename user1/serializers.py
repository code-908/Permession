from rest_framework import serializers
from .models import Product

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ('id','surname','job')


    def create(self, validated_data):
       user = self.context['request'].user
       return Product.objects.create(user=user, **validated_data) 