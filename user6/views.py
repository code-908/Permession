from .models import Student
from .serializers import StudentSerializer
from rest_framework.generics import (ListAPIView,RetrieveAPIView,CreateAPIView,
                                     UpdateAPIView,DestroyAPIView)
from rest_framework.permissions import IsAuthenticated
from .permessions import IsOwnerPermession

class StudentAllView(ListAPIView):
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated,]
    def get_queryset(self):
        return Student.objects.filter(user=self.request.user)
    
class StudentDetailView(RetrieveAPIView):
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated,]

    def get_queryset(self):
        return Student.objects.filter(user=self.request.user)

class StudentCreateView(CreateAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated,IsOwnerPermession]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)  

class StudentUpdateView(UpdateAPIView):
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated,]

    def get_queryset(self):
        return Student.objects.filter(user=self.request.user)

class StudentDeleteView(DestroyAPIView):
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated,]

    def get_queryset(self):
        return Student.objects.filter(user=self.request.user)


    
