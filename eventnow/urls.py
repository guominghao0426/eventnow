"""
URL configuration for eventnow project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from core.views import home, create_event, edit_event, delete_event, create_session, edit_session, delete_session, create_registration, edit_registration, delete_registration, ai_test
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('', home),

    #authentication
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),


    #AI
    path('ai-test/', ai_test),


    #event
    path('create/', create_event),
    path('edit/<int:event_id>/', edit_event),
    path('delete/<int:event_id>/', delete_event),

    #session
    path('session/create/', create_session),
    path('session/edit/<int:session_id>/', edit_session),
    path('session/delete/<int:session_id>/', delete_session),
    
    #registration
    path('registration/create/', create_registration),
    path('registration/edit/<int:registration_id>/', edit_registration),
    path('registration/delete/<int:registration_id>/', delete_registration),

    #admin
    path('admin/', admin.site.urls),
]
