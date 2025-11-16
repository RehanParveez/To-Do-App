# from django.urls import path
# from todo.views import all_tasks, add_tasks, edit_tasks, remove_tasks, own_login, own_logout

# urlpatterns = [
#     path('', all_tasks, name='all_tasks'),
#     path('login/' ,own_login, name='own_login'),
#     path('own_logout/', own_logout, name="own_logout"),
#     path('add/', add_tasks, name='add_tasks'),
#     path('edit/<int:kaam_id>', edit_tasks, name='edit_tasks'),
#     path('delete/<int:kaam_id>', remove_tasks, name='delete_tasks'),
# ]


from django.urls import path
from todo.views import OwnLoginView, OwnLogoutView, AllKaamView, AddKaamView, EditKaamView, RemoveKaamView

urlpatterns = [
    path('login/', OwnLoginView.as_view(), name="own_login"),
    path('logout/', OwnLogoutView.as_view(), name="own_logout"),
    path('', AllKaamView.as_view(), name="all_tasks"),
    path('add/', AddKaamView.as_view(), name="add_tasks"),
    path('edit/<int:pk>', EditKaamView.as_view(), name='edit_tasks'),
    path('remove/<int:pk>', RemoveKaamView.as_view(), name='remove_tasks'),  
]



