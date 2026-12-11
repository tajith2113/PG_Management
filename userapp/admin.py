from django.contrib import admin
from .models import Room,Bed,FoodMenu, Notice, Fee
admin.site.register(Room)
admin.site.register(Bed)
@admin.register(FoodMenu)
class FoodMenuAdmin(admin.ModelAdmin):
    list_display = ('day', 'breakfast', 'lunch', 'dinner', 'updated_at')
    search_fields = ('day',)

admin.site.register(Notice)
admin.site.register(Fee)