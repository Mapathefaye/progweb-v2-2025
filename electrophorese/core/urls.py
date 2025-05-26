from django.urls import path
from .views import upload_sequence
from .views import home_redirect, task_detail, my_tasks
from .views import signup

urlpatterns = [
    path('upload/', upload_sequence, name='upload_sequence'),
    path('task/<int:task_id>/', task_detail, name='task_detail'),
    path('my-tasks/', my_tasks, name='my_tasks'),
    path('signup/', signup, name='signup'),
    path('', home_redirect),
]
