from django.shortcuts import render
import datetime
import socket
from django.http import JsonResponse, HttpResponse
from .models import Department, Cluster, Instance


def add_department(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        desc = request.POST.get('desc')
        if not title:
            return JsonResponse({'code': 1, 'msg': 'title不能为空'})
        dept = Department.objects.create(title=title, desc=desc)
        return JsonResponse({'code': 0, 'msg': 'success', 'id': dept.id})
    return JsonResponse({'code': 1, 'msg': '请求方法有误'})


def get_department(request):
    if request.method == 'GET':
        obj = Department.objects.all()
        data = [{'id': d.id, 'title': d.title, 'desc': d.desc} for d in obj]
        return JsonResponse({'code': 0, 'msg': 'success', 'obj': data})


def get_department_detail(request, dept_id):
    if request.method != 'GET':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})

    try:
        dept = Department.objects.get(id=dept_id)
    except Department.DoesNotExist:
        return JsonResponse({'code': 1, 'msg': '部门不存在'})

    data = {
        'id': dept.id,
        'title': dept.title,
        'desc': dept.desc,
    }
    return JsonResponse({'code': 0, 'msg': 'success', 'obj': data})


def del_department(request, dept_id):
    if request.method != 'DELETE':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})

    deleted, _ = Department.objects.filter(id=dept_id).delete()
    if deleted == 0:
        return JsonResponse({'code': 1, 'msg': '部门不存在'})

    return JsonResponse({'code': 0, 'msg': 'success'})


def add_cluster(request):
    if request.method != 'POST':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})

    title = request.POST.get('title')
    desc = request.POST.get('desc')
    department_id = request.POST.get('department')

    if not title:
        return JsonResponse({'code': 1, 'msg': 'title不能为空'})
    if not department_id:
        return JsonResponse({'code': 1, 'msg': 'department不能为空'})

    try:
        department = Department.objects.get(id=department_id)
    except Department.DoesNotExist:
        return JsonResponse({'code': 1, 'msg': '部门不存在'})

    cluster = Cluster.objects.create(
        title=title,
        desc=desc,
        department=department,
    )
    return JsonResponse({'code': 0, 'msg': 'success', 'id': cluster.id})


def get_cluster(request):
    if request.method == 'GET':
        obj = Cluster.objects.all()
        data = [
            {
                'id': d.id,
                'title': d.title,
                'desc': d.desc,
                'department': d.department_id,
            }
            for d in obj
        ]
        return JsonResponse({'code': 0, 'msg': 'success', 'obj': data})
    return JsonResponse({'code': 1, 'msg': '请求方法有误'})


def get_cluster_detail(request, clu_id):
    if request.method != 'GET':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})

    try:
        cluster = Cluster.objects.get(id=clu_id)
    except Cluster.DoesNotExist:
        return JsonResponse({'code': 1, 'msg': '集群不存在'})

    data = {
        'id': cluster.id,
        'title': cluster.title,
        'desc': cluster.desc,
        'department': cluster.department_id
    }
    return JsonResponse({'code': 0, 'msg': 'success', 'obj': data})


def del_cluster(request, clu_id):
    if request.method != 'DELETE':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})

    deleted, _ = Cluster.objects.filter(id=clu_id).delete()
    if deleted == 0:
        return JsonResponse({'code': 1, 'msg': '集群不存在'})

    return JsonResponse({'code': 0, 'msg': 'success'})


def add_instance(request):
    if request.method != 'POST':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})
    ip = request.POST.get('ip')
    port = request.POST.get('port')
    db_type = request.POST.get('db_type')
    encry_account = request.POST.get('encry_account')
    encry_pwd = request.POST.get('encry_pwd')
    cluster_id = request.POST.get('cluster_id')

    if not ip or not port or not db_type or not cluster_id or not encry_account or not encry_pwd:
        return JsonResponse({'code': 1, 'msg': '字段不为空'})

    try:
        cluster = Cluster.objects.get(id=int(cluster_id))
    except Cluster.DoesNotExist:
        return JsonResponse({'code': 1, 'msg': '集群不存在'})

    instance = Instance.objects.create(
        ip=ip,
        port=int(port),
        db_type=db_type,
        encry_pwd=encry_pwd,
        encry_account=encry_account,
        cluster=cluster,
        last_rotation=datetime.datetime.now()
    )
    return JsonResponse({'code': 0, 'msg': 'success', 'id': instance.id})


def get_instance(request):
    if request.method == 'GET':
        obj = Instance.objects.all()
        data = [
            {
                'ip': i.ip,
                'port': i.port,
                'db_type': i.db_type,
                'encry_pwd': i.encry_pwd,
                'encry_account': i.encry_account,
                'cluster_id': i.cluster_id
            }
            for i in obj
        ]
        return JsonResponse({'code': 0, 'msg': 'success', 'obj': data})
    return JsonResponse({'code': 1, 'msg': '请求方法有误'})


def get_instance_detail(request, ins_id):
    if request.method != 'GET':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})

    try:
        instance = Instance.objects.get(id=ins_id)
    except Instance.DoesNotExist:
        return JsonResponse({'code': 1, 'msg': '实例不存在'})

    data = {
        'ip': instance.ip,
        'port': instance.port,
        'db_type': instance.db_type,
        'encry_pwd': instance.encry_pwd,
        'encry_account': instance.encry_account,
        'cluster_id': instance.cluster_id
    }
    return JsonResponse({'code': 0, 'msg': 'success', 'obj': data})


def del_instance(request, ins_id):
    if request.method != 'DELETE':
        return JsonResponse({'code': 1, 'msg': '请求方法有误'})

    deleted, _ = Instance.objects.filter(id=ins_id).delete()
    if deleted == 0:
        return JsonResponse({'code': 1, 'msg': '实例不存在'})

    return JsonResponse({'code': 0, 'msg': 'success'})


def check_port(request):
    if request.method != "GET":
        return JsonResponse({"code": 1, "msg": "请求方法有误"})

    ip = request.GET.get("ip")
    port_str = request.GET.get("port")

    if not ip or not port_str:
        return JsonResponse({"code": 1, "msg": "ip、port不能为空"})

    try:
        port = int(port_str)
    except ValueError:
        return JsonResponse({"code": 1, "msg": "端口必须是数字"})

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(2)  # 超时2秒，防止卡住
    try:
        result = sock.connect_ex((ip, port))
        if result == 0:
            return JsonResponse({"code": 0, "msg": "端口连通"})
        else:
            return JsonResponse({"code": 1, "msg": "端口不通"})
    except Exception as e:
        return JsonResponse({"code": 1, "msg": f"连接异常：{str(e)}"})
    finally:
        sock.close()
