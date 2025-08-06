from django.urls import path
from web import views

app_name = "web"

urlpatterns = [
    path("",views.index,name="index"),
    path("findjob/",views.findjob,name="findjob"),
    path("about/",views.about,name="about"),
    path("contact/",views.contact,name="contact"),
    path("login/",views.login,name="login"),
    path("logout/",views.logout,name="logout"),
    path("register/",views.register,name="register"),
    path("select_category/<int:id>",views.select_category,name="select_category"),
    
    path("profile/",views.profile,name="profile"),
    path("create_profile/",views.create_profile,name="create_profile"),

    path('apply_job/<int:id>', views.apply_job, name='apply_job'),
]