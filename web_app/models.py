from django.db import models

class Web_app(models.Model):
    id = models.BigAutoField(primary_key=True)
    coin_name = models.CharField(max_length=255)
    coin_ticker = models.CharField(max_length=10)
    # price = models.DecimalField(max_digits=10, decimal_places=7)
    price = models.CharField(max_length=255, null=True, blank=True)
    # date_checked = models.TimeField(null=True, blank=True)
    date_checked = models.CharField(max_length=255, null=True, blank=True)
# class User(models.Model):
#     id = models.BigAutoField(primary_key=True)
#     username = models.CharField(max_length=150)
#     email = models.EmailField()
#     is_active = models.BooleanField(default=True)

    class Meta:
        managed = False  # Ключевой параметр!
        db_table = 'scrap'  # Указываем имя существующей таблицы
        verbose_name = 'Пользователь'
        # verbose_name_plural = 'Пользователи'
        ordering = ['-id']

