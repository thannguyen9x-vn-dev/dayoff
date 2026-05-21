from django.contrib import admin
from .models import LeaveRequest, LeaveBalance


@admin.register(LeaveRequest)
class LeaveRequestAdmin(admin.ModelAdmin):
    list_display = ['user', 'leave_type', 'start_date', 'end_date', 'status', 'reviewed_by']
    list_filter = ['status', 'leave_type']
    search_fields = ['user__username', 'user__email']


@admin.register(LeaveBalance)
class LeaveBalanceAdmin(admin.ModelAdmin):
    list_display = ['user', 'annual_total', 'annual_used', 'sick_total', 'sick_used']
