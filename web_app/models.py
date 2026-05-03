from django.db import models

class Web_app(models.Model):
    id = models.BigAutoField(primary_key=True)
    coin_name = models.CharField(max_length=255)
    coin_ticker = models.CharField(max_length=10)
    price = models.CharField(max_length=255, null=True, blank=True)
    date_checked = models.CharField(max_length=255, null=True, blank=True)


    class Meta:
        managed = False  # Задаем параметр
        db_table = 'scrap'  # Указываем имя  таблицы
        verbose_name = 'Пользователь'
        ordering = ['-id']

