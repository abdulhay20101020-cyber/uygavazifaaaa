from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('course/<int:course_id>/', views.course_detail),
    path('student/<int:student_id>/', views.student_detail),
]
