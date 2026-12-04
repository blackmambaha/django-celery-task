import os
from celery import Celery
from celery.schedules import crontab

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myview.settings')

app = Celery('myview')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

# 定时规则：正式版本
app.conf.beat_schedule = {
    'rotate-password-every-12h': {
        'task': 'instance_mgr.tasks.rotate_all_password',
        'schedule': 12 * 60 * 60,  # 间隔12小时
    },
    'daily-stat-0-clock': {
        'task': 'instance_mgr.tasks.stat_instance_daily',
        'schedule': crontab(hour=0, minute=0),  # 每天0点
    },
}
app.conf.timezone = 'Asia/Shanghai'
