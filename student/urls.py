from django.urls import path
from . import views

urlpatterns = [

    path('student/',views.StudentListCreateView.as_view()),

    path('student/<int:id>/',views.StudentRetreiveUpdateDestroyView.as_view())
]