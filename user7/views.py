from .models import Teacher
from .serializer import TeacherSerializer
from rest_framework.generics import(ListAPIView,RetrieveAPIView,
                                    CreateAPIView,UpdateAPIView,DestroyAPIView)
from rest_framework.permissions import IsAuthenticated
from .permessions import IsOwnerPermession

class TeacherAllView(ListAPIView):
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticated,]
    
    def get_queryset(self):
        return Teacher.objects.filter(user=self.request.user)
    
class TeacherDetailView(RetrieveAPIView):
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return Teacher.objects.filter(user=self.request.user)
    

class TeacherCreateView(CreateAPIView):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticated,IsOwnerPermession]
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TeacherUpdateView(UpdateAPIView):
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticated]      

    def get_queryset(self):
        return Teacher.objects.filter(user=self.request.user)  
    
class TeacherDeleteView(DestroyAPIView):
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Teacher.objects.filter(user=self.request.user)    
   
