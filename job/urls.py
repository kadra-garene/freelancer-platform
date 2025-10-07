from django.urls import path
from . import views

app_name = 'job'

urlpatterns = [
    path('list/', views.jobs_list, name='jobs_list'),
    path('jobs/', views.job_detail, name='job_detail'),
    path('post-project/', views.post_project, name='post_project'),
    path('projects/', views.my_projects, name='my_projects'),
    path('edit-project/<int:project_id>/', views.edit_project, name='edit_project'),
    path('delete-project/<int:project_id>/', views.delete_project, name='delete_project'),
    path('browse-jobs/', views.browse_jobs, name='browse_jobs'),
    path('jobs/<int:job_id>/', views.job_detail, name='job_detail'),
    path('jobs/', views.jobs_list, name="jobs_list"),
    path('apply_jobs/<int:job_id>/', views.apply_jobs, name='apply_jobs'),
    path('my_applications/', views.my_applications, name='my_applications'),
    
]
