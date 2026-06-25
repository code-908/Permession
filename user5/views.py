from .models import Boss
from .serializers import BossSerializers
from rest_framework.generics import ListAPIView,RetrieveAPIView,CreateAPIView,UpdateAPIView,DestroyAPIView
from rest_framework.permissions import IsAuthenticated
from .permessions import IsOwnerPermession

class BossAllView(ListAPIView):
    serializer_class = BossSerializers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Boss.objects.filter(user=self.request.user)
    
class BossDetailView(RetrieveAPIView):
    serializer_class = BossSerializers
    permission_classes = [IsAuthenticated] 

    def get_queryset(self):
        return Boss.objects.filter(user=self.request.user)

class BossCreateView(CreateAPIView):
    queryset = Boss.objects.all()
    serializer_class = BossSerializers
    permission_classes = [IsAuthenticated,]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)   


class BossUpdateView(UpdateAPIView):
    serializer_class = BossSerializers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Boss.objects.filter(user=self.request.user)        

class BossDeleteView(DestroyAPIView):
    serializer_class = BossSerializers
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Boss.objects.filter(user=self.request.user)   

