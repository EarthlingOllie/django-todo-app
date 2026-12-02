from django.urls import path
from . import views

urlpatterns = [
    #crash course
    path('hello', views.hello_world, name='hello'),
    path('python', views.hello_python, name='python'),
    path('html', views.hello_html, name='html'),
    path('hello/<str:name>', views.hello_path, name='path'),
    path('add/<int:num1>/<int:num2>', views.add_nums, name='add_nums'),
    path('query', views.hello_query, name='query'),
    path('redirect', views.redirect_view, name='redirect'),
    path('post', views.post_example, name='post'),
    path('submit', views.submit_example, name='submit'),
    path('post-form', views.post_form, name='post_form'),
    path('submit-form', views.submit_form, name='submit_form'),
    path('template', views.template_view, name='template'),

    #todo
    path('', views.todos_view, name='todos'),
    path('<int:todo_id>/delete', views.delete_todo, name='delete_todo'),
    path('<int:todo_id>/toggle', views.todo_toggle_done, name='toggle_done'),
    path('person/<int:person_id>', views.person_details, name='person_details'),
]