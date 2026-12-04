from celery import shared_task
from django.utils import timezone
from instance_mgr.models import Instance, Record, Cluster, StaticRecord
import secrets


def simple_encrypt(raw_text):
    return f"pwd_{secrets.token_hex(8)}_{raw_text}"


@shared_task
def rotate_all_password():
    instance_list = Instance.objects.all()
    for ins in instance_list:
        # 把这个实例旧的当前记录标记改为false
        Record.objects.filter(instance=ins, mark=True).update(mark=False)

        # 生成新账号密码
        new_account = simple_encrypt(f"acc_{ins.id}")
        new_pwd = simple_encrypt(f"pass_{ins.id}")

        # 新增一条记录，标记为当前有效
        new_record = Record.objects.create(
            instance=ins,
            encry_account=new_account,
            encry_pwd=new_pwd,
            rotation=timezone.now(),
            mark=True
        )

        # 更新实例本身
        ins.encry_account = new_account
        ins.encry_pwd = new_pwd
        ins.last_rotation = timezone.now()
        ins.save()
    return "password rotate finished"


@shared_task
def stat_instance_daily():
    today = timezone.now().date()

    # 取出所有集群，逐个统计
    cluster_list = Cluster.objects.all()
    for cluster in cluster_list:
        # 统计这个集群下面有多少实例
        count = Instance.objects.filter(cluster=cluster).count()

        # 同一天同一个部门+集群只保留一条，有就更新，没有就新增
        StaticRecord.objects.update_or_create(
            static_date=today,
            department=cluster.department,
            cluster=cluster,
            defaults={
                "instance_num": count
            }
        )
    return "统计完成"
