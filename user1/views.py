from rest_framework.generics import ListAPIView,RetrieveAPIView,CreateAPIView
from .serializers import ProductSerializer
from rest_framework.permissions import IsAuthenticated
from .models import Product
from .permessions import IsOwnerPermission

class ProductAllView(ListAPIView):
    serializer_class = ProductSerializer
    permission_classes = (IsAuthenticated,)
    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)
    
class ProductDetailView(RetrieveAPIView):
    serializer_class = ProductSerializer
    permission_classes = [IsAuthenticated, IsOwnerPermission]


    def get_queryset(self):
        return Product.objects.filter(user=self.request.user)

class ProductCreateView(CreateAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = (IsAuthenticated,)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)