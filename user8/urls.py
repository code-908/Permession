from django.urls import path
from .views import CourseAllView,CousrsedetailView,CourseCreateView,CourseUpdateView,CourseDeleteView

urlpatterns = [
    path('all/', CourseAllView.as_view()),
    path('id/<int:pk>', CousrsedetailView.as_view()),
    path('create/', CourseCreateView.as_view()),
    path('update/<int:pk>', CourseUpdateView.as_view()),
    path('delete/<int:pk>', CourseDeleteView.as_view()),
]