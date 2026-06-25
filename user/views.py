from .models import Orders
from .serializers import OrdersSerializer
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from .permissions import IsOwnerPermission

class OrdersAllView(ListAPIView):
    serializer_class = OrdersSerializer
    permission_classes = (IsAuthenticated,)
    def get_queryset(self):
        return Orders.objects.filter(user=self.request.user)

class OrdersCreateAllView(CreateAPIView):
    queryset = Orders.objects.all()
    serializer_class = OrdersSerializer
    permission_classes = (IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class OrdersDetailView(RetrieveAPIView):
    serializer_class = OrdersSerializer
    permission_classes = [IsAuthenticated, IsOwnerPermission]

    def get_queryset(self):
        return Orders.objects.filter(user=self.request.user)  
      