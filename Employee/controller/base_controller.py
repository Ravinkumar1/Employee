from django.urls import path
from .employee_controller import *
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
urlpatterns = [
    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('employees/',create_and_get_employee),
    path('id/<int:employee_id>/' , get_update_and_delete_employee_by_id),
]