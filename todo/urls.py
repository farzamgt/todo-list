from django.urls import path
from .views import (
    home,
    signup,
    TaskCreateView,
    TaskUpdateView,
    TaskDeleteView,
    toggle_task_status,
    TagListView,
    TagCreateView,
    TagUpdateView,
    TagDeleteView,
)


app_name = "todo"


urlpatterns = [
    path("", home, name="home"),
    path("signup/", signup, name="signup"),
    path("task/add/", TaskCreateView.as_view(), name="task_create"),
    path(
        "task/<int:pk>/edit/",
        TaskUpdateView.as_view(),
        name="task_update"
    ),
    path(
        "task/<int:pk>/delete/",
        TaskDeleteView.as_view(),
        name="task_delete"
    ),
    path(
        "task/<int:pk>/toggle/",
        toggle_task_status,
        name="toggle_task_status"
    ),
    path("tags/", TagListView.as_view(), name="tag_list"),
    path("tags/add/", TagCreateView.as_view(), name="tag_create"),
    path("tags/<int:pk>/edit/", TagUpdateView.as_view(), name="tag_update"),
    path("tags/<int:pk>/delete/", TagDeleteView.as_view(), name="tag_delete"),
]
