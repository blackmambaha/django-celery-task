# Django + Celery 定时密码轮换与实例统计项目
## 项目简介
基于 Django + Celery + Redis 实现异步定时任务：
1. 实例密码自动轮换：每 12 小时自动更新实例密码，旧密码标记失效
2. 实例每日统计：每天凌晨 0 点自动统计实例数据并保存统计记录

技术栈：
- Python 3.13
- Django
- Celery 5.3.6
- Redis（消息队列）

## 环境准备
### 1. 前置软件
- Redis：本地启动，默认端口 6379
- Git（可选，用于拉取代码）

### 2. 克隆项目
```bash

cd myview
git clone https://github.com/blackmambaha/django-celery-task.git

