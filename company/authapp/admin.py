from django.contrib import admin
from .models import *
# Register your models here.
admin.site.register(Contact)
admin.site.register(MembershipPlan)
admin.site.register(Enrollment)
admin.site.register(Trainer)
admin.site.register(Gallery)
from django.contrib.admin import AdminSite
from django.contrib import admin
from .models import Notification

class GymAdminSite(AdminSite):
    site_header = "Gym Fitness Admin Panel"
    site_title = "Gym Fitness Admin"
    index_title = "Welcome to the Gym Fitness Admin"
    session_cookie_name = "admin_sessionid"  # 👈 unique cookie name

# Create an instance of the custom admin site
gym_admin_site = GymAdminSite(name="gym_admin")

# Register your models here with the custom admin site instead of default admin
from .models import *  # example models
gym_admin_site.register(MembershipPlan)
gym_admin_site.register(Trainer)
gym_admin_site.register(Contact)
gym_admin_site.register(Enrollment)
gym_admin_site.register(Gallery)
gym_admin_site.register(User)
class NotificationAdmin(admin.ModelAdmin):
    list_display=('title','created_at','is_read')
    list_filter=('is_read',)
    ordering=('-created_at',)
gym_admin_site.register(Notification,NotificationAdmin)

