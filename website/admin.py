from django.contrib import admin
from .models import Contact


class ContactAdmin(admin.ModelAdmin):
    date_hierarchy = "created_date"
    search_fields = ["email", "phone"]
    list_display = ("full_name", "email", "phone", "created_date")
    empty_value_display = "-empty-"
    list_filter = ("email",)


admin.site.register(Contact, ContactAdmin)
