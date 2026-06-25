from rest_framework import serializers
from .models import Orders

class OrdersSerializer(serializers.ModelSerializer):
    class Meta:
        model = Orders
        fields = ('id','name','bio','price',)
       
        
        
        
        


    def create(self, validated_data):
       user = self.context['request'].user
       return Orders.objects.create(user=user, **validated_data)  

