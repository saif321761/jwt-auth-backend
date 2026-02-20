from django.urls import path
from .views import JobListCreateView, JobRetrieveUpdateDeleteView

urlpatterns = [
    path('', JobListCreateView.as_view()),
    path('<int:pk>/', JobRetrieveUpdateDeleteView.as_view()),
]