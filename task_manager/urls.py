from django.urls import path
from .views import *

urlpatterns=[
 path("all_task/", TaskAPI.as_view(), name="get_all_task"),
 path("create_task/", CreateTask.as_view(), name="create_task"),
 path("update_task/<str:task_id>/", TaskUpdatedAPI.as_view(), name="update_task"),
 path("delete_task/<str:task_id>/", DeleteTaskAPI.as_view(), name="delete_task"),
 path("get_task/<str:task_id>/", GetTaskByID.as_view(), name="delete_task"),

]