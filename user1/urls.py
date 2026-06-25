from django.urls import path
from .views import ProductAllView,ProductDetailView,ProductCreateView

urlpatterns = [
    path('all', ProductAllView.as_view()),
    path('get/<int:pk>', ProductDetailView.as_view()),
    path('create/', ProductCreateView.as_view())
]