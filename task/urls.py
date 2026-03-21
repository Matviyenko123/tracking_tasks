from django.urls import path
from . import views

urlpatterns = [
    path("",views.TaskListViev.as_view(),name="task-list"),
    path("<int:pk>/", views.TaskDetailView.as_view(), name="task-detail"),
    path("task-create/",views.TaskCreateView.as_view(),name="task-create"),
    path("<int:pk>/update/", views.TaskUpdateView.as_view(), name="task-update"),
    path("<int:pk>/delete/", views.TaskDeleteView.as_view(), name="task-delete")

]