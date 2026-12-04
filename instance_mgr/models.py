from django.db import models


class Department(models.Model):
    title = models.CharField(max_length=30, unique=True)
    desc = models.CharField(max_length=200)


class Cluster(models.Model):
    title = models.CharField(max_length=30, unique=True)
    desc = models.CharField(max_length=200)
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='clusters')


class Instance(models.Model):
    ip = models.CharField(max_length=30, null=False, blank=False)
    port = models.IntegerField(default=3306, null=False)
    db_type = models.CharField(max_length=20)
    encry_account = models.CharField(max_length=50)
    encry_pwd = models.CharField(max_length=100)
    last_rotation = models.DateTimeField()
    status = models.CharField(max_length=10)
    cluster = models.ForeignKey(Cluster, on_delete=models.CASCADE, related_name='instances')


class Record(models.Model):
    encry_account = models.CharField(max_length=50)
    encry_pwd = models.CharField(max_length=100)
    rotation = models.DateTimeField()
    mark = models.BooleanField(default=False)
    instance = models.ForeignKey(Instance, on_delete=models.CASCADE,related_name='records')


class StaticRecord(models.Model):
    static_date = models.DateField()
    instance_num = models.IntegerField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='staticrecord')
    cluster = models.ForeignKey(Cluster, on_delete=models.CASCADE, related_name='staticrecord')

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['static_date', 'department', 'cluster'],
                name='unique_stat'
            )
        ]