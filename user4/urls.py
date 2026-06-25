from django.urls import path
from .views import (PostAllView,PostDetailView,PostCreateView,
                    PostUpdateView,PostDeleteView)

urlpatterns = [
    path('all/', PostAllView.as_view()),
    path('get/<int:pk>', PostDetailView.as_view()),
    path('create/', PostCreateView.as_view()),
    path('update/<int:pk>', PostUpdateView.as_view()),
    path('delete/<int:pk>', PostDeleteView.as_view())
]
