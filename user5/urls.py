from django.urls import path
from .views import BossAllView, BossDetailView,BossCreateView,BossUpdateView,BossDeleteView

urlpatterns = [
    path('all/', BossAllView.as_view()),
    path('get/<int:pk>', BossDetailView.as_view()),
    path('create/', BossCreateView.as_view()),
    path('update/<int:pk>', BossUpdateView.as_view()),
    path('delete/<int:pk>', BossDeleteView.as_view())
]