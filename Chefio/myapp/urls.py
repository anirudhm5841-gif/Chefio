from django.contrib import admin
from django.urls import path, include
from myapp import views

urlpatterns = [
    path('',views.login,name='login'),
    path('login_post',views.login_post,name='login_post'),
    path('admin_page',views.admin_page,name='admin_page'),
    path('block',views.block,name='block'),
    path('view_app_rate',views.view_app_rate,name='view_app_rate'),
    path('block_user/<int:id>',views.block_user,name='block_user'),
    path('unblock_user/<int:id>',views.unblock_user,name='unblock_user'),

    path('add_app_rating',views.add_app_rating,name='add_app_rating'),
    path('reg_page',views.reg_page,name='reg_page'),
    path('view_app_rate_user',views.view_app_rate_user,name='view_app_rate_user'),
    path('view_result',views.view_result,name='view_result'),
    path('user_page',views.user_page,name='user_page'),
    path('reg_page_post',views.reg_page_post,name='reg_page_post'),
    path('dish_upload',views.dish_upload,name='dish_upload'),
    path('dish_upload_post',views.dish_upload_post,name='dish_upload_post'),
    path('view_dish',views.view_dish,name='view_dish'),
    path('add_app_rating_post',views.add_app_rating_post,name='add_app_rating_post'),
    path('manage_user',views.manage_user,name='manage_user'),
    path('edit_user/<id>',views.edit_user,name='edit_user'),
    path('edit_user_post',views.edit_user_post,name='edit_user_post'),
    path('reply/<id>',views.reply,name='reply'),
    path('reply_post',views.reply_post,name='reply_post'),
    path('logout',views.logout,name='logout'),
    path('admin_logout',views.admin_logout,name='admin_logout'),
    path('user_logout',views.user_logout,name='user_logout'),

    #machine learning model urls paths
    path('upload_dish',views.upload_dish,name='upload_dish'),
    path('admin_manage_dishes/', views.admin_manage_dishes, name='admin_manage_dishes'),
    path('delete_dish/<int:id>/', views.delete_dish, name='delete_dish'),
    path('view_single_recipe/<int:id>/', views.view_single_recipe, name='view_single_recipe'),
    path('add_dish_rating', views.add_dish_rating, name='add_dish_rating'),
    path('view_dish_ratings/<int:id>/', views.view_dish_ratings, name='view_dish_ratings'),
    path('reply_dish_rating', views.reply_dish_rating, name='reply_dish_rating'),



]

