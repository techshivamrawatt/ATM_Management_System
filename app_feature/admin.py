from django.contrib import admin
from app_feature.models import customerDetails,accountOpening

# Register your models here.
class customerAdmin(admin.ModelAdmin):
    list_display = ('name', 'accountNo', 'pin')
admin.site.register(customerDetails,customerAdmin)  

class accountAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'address', 'account_Number')
admin.site.register(accountOpening,accountAdmin)    