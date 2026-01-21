from django.urls import path
from employee import views

urlpatterns = [
    path('create_employee/', views.EmployeeCreateView.as_view(), name='create-employee'),
    path('employee_list/', views.EmployeeListView.as_view(), name='employee-list'),
    path('update_employee/<int:pk>/', views.EmployeeUpdateView.as_view(), name='update-employee'),
    path('delete_employee/<int:pk>/', views.EmployeeDeleteView.as_view(), name='delete-employee'),

]