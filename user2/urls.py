from django.urls import path
from .views import BookAllView,BookDetailView,BookCreateView

urlpatterns = [
    path('all/', BookAllView.as_view()),
    path('create/', BookCreateView.as_view()),
    path('Deta/<int:pk>', BookDetailView.as_view())

]