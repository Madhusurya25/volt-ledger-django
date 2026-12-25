from django.contrib import admin
from .models import Category, Expense

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'color')
    search_fields = ('name',)

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ('spent_on', 'category', 'note', 'amount')
    list_filter = ('category', 'spent_on')
    search_fields = ('note',)
    date_hierarchy = 'spent_on'
