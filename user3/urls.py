from django.urls import path
from .views import PhoneAllView,PhoneCreateView,PhoneDetailView,PhoneUpdateView

urlpatterns = [
    path('all/', PhoneAllView.as_view()),
    path('craete/', PhoneCreateView.as_view()),
    path('Detail/<int:pk>', PhoneDetailView.as_view()),
    path('update/<int:pk>', PhoneUpdateView.as_view())

]