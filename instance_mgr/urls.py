#!/usr/bin/env python
# -*- coding: utf-8 -*-
# @Time    : 2026/12/3 16:17
# @Author  : Ben
# @File    : urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('depart/add', views.add_department),
    path('depart/get', views.get_department),
    path('depart/<int:dept_id>', views.get_department_detail),
    path('depart/<int:dept_id>/delete/', views.del_department),

    path('cluster/add', views.add_cluster),
    path('cluster/get', views.get_cluster),
    path('cluster/<int:clu_id>', views.get_cluster_detail),
    path('cluster/<int:clu_id>/delete/', views.del_cluster),

    path('instance/add', views.add_instance),
    path('instance/get', views.get_instance),
    path('instance/<int:ins_id>', views.get_instance_detail),
    path('instance/<int:ins_id>/delete/', views.del_instance),

    path('check_port/', views.check_port),
]