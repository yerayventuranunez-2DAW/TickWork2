from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Empresa, Usuario

admin.site.register(Empresa)
admin.site.register(Usuario, UserAdmin)
