from django.db import models
import uuid
# Create your models here.

class Task(models.Model):
    task_status = [("completed","completed"),
                   ("pending","pending"),
                   ("in_progress","in_progress")]
    
    id = models.UUIDField(default=uuid.uuid4, primary_key=True, editable=False, unique=True)
    title = models.CharField(max_length=200,null=False,blank=False)
    description = models.TextField()
    is_completed =models.BooleanField(default=False)
    status = models.CharField(choices=task_status,max_length=50,default='pending')

    #meta
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    