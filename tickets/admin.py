from django.contrib import admin

from .models import ticket, Ticketmessage


class TicketMessageInline(admin.TabularInline):
    model = Ticketmessage
    extra = 1
    readonly_fields = ('created_at',)

@admin.register(ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'customer', 'status', 'priority', 'created_at', 'updated_at')
    list_filter = ('status', 'priority', 'created_at', 'updated_at')
    search_fields = ('title', 'customer__username')
    inlines = [TicketMessageInline]
