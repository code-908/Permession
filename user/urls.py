from django.urls import path
from .views import OrdersAllView,OrdersCreateAllView,OrdersDetailView

urlpatterns = [
    path('all/', OrdersAllView.as_view()),
    path('create/', OrdersCreateAllView.as_view()),
    path('id/<int:pk>', OrdersDetailView.as_view())
]