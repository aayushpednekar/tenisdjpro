from django.contrib import admin
from .models import members

class MemberAdmin(admin.ModelAdmin):
    list_display = ("first_name","last_name")

# register your model here
admin.site.register(members,MemberAdmin)