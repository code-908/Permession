from .serializers import BookSerializer
from .models import Book
from rest_framework.generics import ListAPIView,RetrieveAPIView,CreateAPIView
from rest_framework.permissions import IsAuthenticated
from .permessions import IsOwnerPermession

class BookAllView(ListAPIView):
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated,]
    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)

class BookDetailView(RetrieveAPIView):
    serializer_class = BookSerializer
    permission_classes = (IsAuthenticated)

    def get_queryset(self):
        return Book.objects.filter(user=self.request.user)  
    
class BookCreateView(CreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [IsAuthenticated, IsOwnerPermession]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
 

      
