from django.contrib import admin
from .models import Sequence, Enzyme, Task
# Register your models here.

admin.site.register(Sequence)
admin.site.register(Enzyme)
admin.site.register(Task)