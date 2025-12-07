from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import authentication, permissions
from auth_app.models import User
from task_manager.models import Task
from .serializers import *
from rest_framework import status
from rest_framework.pagination import PageNumberPagination


class CustomPagination(PageNumberPagination):
    page_size = 10  # You can set a custom page size here
    page_size_query_param = 'page_size'  # Allow clients to set page size
    max_page_size = 100  # Limit the maximum page size


class TaskAPI(APIView):
    def get(self,request):
        task_query =Task.objects.all()
        paginator = CustomPagination()
        paginated_users = paginator.paginate_queryset(task_query, request)
        serializer = TaskSerializer(paginated_users,many=True)
        return Response(paginator.get_paginated_response(serializers.data), status=status.HTTP_200_OK)

class CreateTask(APIView):
    def post(self,request):
        payload =request.data
        serializer = TaskSerializer(data =payload,many=True)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    
class TaskUpdatedAPI(APIView):
    def put(self,request,task_id):
        payload = request.data
        task_query = Task.objects.get(id=task_id)
        serializer= TaskSerializer(task_query,data=payload,many=True,partial=True)
        if not serializers.is_valid():
            serializers.save()        
        return Response({"updated_data":serializer.data},status=status.HTTP_200_OK)

class DeleteTaskAPI(APIView):    
    def delete(self,request,task_id):
        try:
            task_query = Task.objects.get(id = task_id)
            deleted_data = TaskSerializer(task_query).data
            task_query.delete()
            return Response(
                {"response":"Task Deleted",
                "deleted_data":deleted_data
                },
                status=status.HTTP_200_OK )           
        except Task.DoesNotExist:
            return Response(
                {"error": f"Task with this id : {task_id} not found"},
                status=status.HTTP_404_NOT_FOUND
            )    

class GetTaskByID(APIView):
    def get(self,request,task_id):
        try:
            task_query = Task.objects.get(id=task_id)
            serializers =TaskSerializer(task_query)
            return Response(serializers.data,status=status.HTTP_200_OK)
        except Task.DoesNotExist:
            return Response(
                {"error": f"Task with this id : {task_id} not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        
class TaskFilterByStatus(APIView):
    def get(self,request):
        status_filter = request.query_params.get('status', None)

        task_query = Task.objects.all()
        if status_filter is not None:
            if status_filter in dict(Task.task_status):
                task_query = task_query.filter(status=status_filter)
            else:
                return Response(
                    {"error": "Invalid value for 'status'. Use 'completed', 'pending', or 'in_progress'."},
                    status=status.HTTP_400_BAD_REQUEST
                )        
        serializer = TaskSerializer(task_query, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)