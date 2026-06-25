from .models import Phone
from rest_framework.generics import ListAPIView,CreateAPIView,RetrieveAPIView,UpdateAPIView
from rest_framework.permissions import IsAuthenticated
from .permessions import IsOwnerPermession
from .serializers import PhoneSerializer


class PhoneAllView(ListAPIView):
    serializer_class = PhoneSerializer
    permission_classes = [IsAuthenticated]
    def get_queryset(self):
        return Phone.objects.filter(user=self.request.user)
    
class PhoneCreateView(CreateAPIView):
    queryset = Phone.objects.all()
    serializer_class = PhoneSerializer
    permission_classes = [IsAuthenticated, IsOwnerPermession]


    def perform_create(self, serializer):
        serializer.save(user=self.request.user)    


class PhoneDetailView(RetrieveAPIView):
    serializer_class = PhoneSerializer
    serializer_class = [IsAuthenticated]
    def get_queryset(self):
        return Phone.objects.filter(user=self.request.user)
    
class PhoneUpdateView(UpdateAPIView):
    serializer_class = PhoneSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Phone.objects.filter(user=self.request.user)



