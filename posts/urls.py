from django.urls import path
from . views import *

urlpatterns=[
    path('create/', create_post, name = 'create'),
    path('edit/<int:id>/', update_post, name = 'edit'),
    path('delete/<int:id>/', delete_post,name = 'delete'),
    path('my_posts/', my_posts, name = 'my_posts'),
]