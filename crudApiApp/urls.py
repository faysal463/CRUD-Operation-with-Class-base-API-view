from django.urls import path
from crudApiApp.views import *

urlpatterns = [
    path('student_list/',StudentCreateListApi.as_view(),name='studentList'),
    path('student_detail/<str:pk>/',StudentDetailAPI.as_view(),name='studentDetail'),
    
]
