from .models import Worker
from rest_framework.generics import ListAPIView,RetrieveAPIView,CreateAPIView,UpdateAPIView,DestroyAPIView
from .serializers import WorkerSerializer
from rest_framework.permissions import IsAuthenticated
from .permessions import IsOwnerPermession

class WorkerAllView(ListAPIView):
    serializer_class = WorkerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Worker.objects.filter(user=self.request.user)
    
class WorkerdetailView(RetrieveAPIView):
    serializer_class = WorkerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Worker.objects.filter(user=self.request.user)

class WorkerCreateView(CreateAPIView):
    queryset = Worker.objects.all()
    serializer_class = WorkerSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class WorkerUpdateView(UpdateAPIView):
    serializer_class = WorkerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Worker.objects.filter(user=self.request.user)

class WorkerDeleteView(DestroyAPIView):
    serializer_class = WorkerSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Worker.objects.filter(user=self.request.user)           
