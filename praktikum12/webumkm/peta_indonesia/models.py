from django.db import models

# Create your models here.

# from django.db import models

class Provinsi(models.Model):
    id = models.BigIntegerField(primary_key=True)

    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'provinces'
        verbose_name = 'Provinsi'
        verbose_name_plural = 'Daftar Provinsi'
    
    def __str__ (self):
        return self.name

class Kabkota(models.Model):
    id = models.BigIntegerField(primary_key=True)

    province = models.ForeignKey(
        'Provinsi',
        on_delete=models.CASCADE,
        db_column='province_id',
        related_name='kabkota',
        db_constraint=True
    )

    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'regencies'
        verbose_name = 'Kabkota'
        verbose_name_plural = 'Daftar Kabupaten/Kota'
        
    def __str__ (self):
        return self.name

class District(models.Model):
    id = models.BigIntegerField(primary_key=True)

    regency = models.ForeignKey(
        'Kabkota',
        on_delete=models.CASCADE,
        db_column='regency_id',
        related_name='districts',
        db_constraint=True
    )

    name = models.CharField(max_length=255)
    alt_name = models.CharField(max_length=255, default='')
    latitude = models.FloatField(default=0)
    longitude = models.FloatField(default=0)

    class Meta:
        db_table = 'districts'
        verbose_name = 'Kecamatan'
        verbose_name_plural = 'Daftar Kecamatan'

    def __str__(self):
        return self.name