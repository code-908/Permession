from django .urls import path
from .views import StudentAllView,StudentDetailView,StudentCreateView,StudentUpdateView,StudentDeleteView


urlpatterns = [
    path('all/', StudentAllView.as_view()),
    path('get/<int:pk>', StudentDetailView.as_view()),
    path('create/', StudentCreateView.as_view()),
    path('update/<int:pk>', StudentUpdateView.as_view()),
    path('delete/<int:pk>', StudentDeleteView.as_view()),
]