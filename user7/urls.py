from django.urls import path
from .views import (TeacherAllView,TeacherDetailView,TeacherCreateView,
                    TeacherUpdateView,TeacherDeleteView)
                    
urlpatterns = [
    path('all/', TeacherAllView.as_view()),
    path('get/<int:pk>', TeacherDetailView.as_view()),
    path('create/', TeacherCreateView.as_view()),
    path('update/<int:pk>', TeacherUpdateView.as_view()),
    path('delete/<int:pk>', TeacherDeleteView.as_view())
]                    