from django.urls import path
from .views import WorkerAllView,WorkerdetailView,WorkerCreateView,WorkerUpdateView,WorkerDeleteView

urlpatterns = [
    path('all/', WorkerAllView.as_view()),
    path('get/<int:pk>', WorkerdetailView.as_view()),
    path('create/', WorkerCreateView.as_view()),
    path('update/<int:pk>', WorkerUpdateView.as_view()),
    path('delete/<int:pk>', WorkerDeleteView.as_view())
]