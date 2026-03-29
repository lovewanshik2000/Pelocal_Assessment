from django.urls import path
from . import views

urlpatterns = [
    # Template Routes
    path('', views.task_list, name="task_list"),
    path('add/', views.add_task, name="add_task"),

    # API Routes
    path('api/tasks/', views.get_tasks_api, name="get_tasks_api"),
    path('api/tasks/create/', views.create_task_api, name="create_task_api"),
    path('api/tasks/<int:task_id>/update/', views.update_task_api, name="update_task_api"),
    path('api/tasks/<int:task_id>/delete/', views.delete_task_api, name="delete_task_api"),
]