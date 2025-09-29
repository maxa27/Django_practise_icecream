from django.contrib import admin
from django.contrib.auth.models import Group
from .models import IceCream, Category, Topping, Wrapper

class IceCreamInline(admin.StackedInline):
    model = IceCream
    extra = 0

class CategotyAdmin(admin.ModelAdmin):
    inlines = (IceCreamInline,)  

class IceCreamAdmin(admin.ModelAdmin):
    list_display = ('title', 'description', 'is_published', 'is_on_main', 'category', 'wrapper')
    list_editable = ('is_published', 'is_on_main', 'category')
    search_fields = ('title',)
    list_filter = ('category',)
    list_display_links = ('title',)
    filter_horizontal = ('toppings',)

admin.site.site_title = "Проект Мороженое"
admin.site.site_header = "Проект Мороженое"
admin.site.empty_value_display = 'Не задано'

admin.site.register(IceCream, IceCreamAdmin)
admin.site.register(Category, CategotyAdmin)
admin.site.register(Topping)
admin.site.register(Wrapper)

try:
    admin.site.unregister(Group)
except:
    pass
