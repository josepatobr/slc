from django.contrib import admin

from .models import Episode, Movies, Series
from .services import gerar_conteudo_com_ia


admin.site.register(Series)
admin.site.register(Episode)
admin.site.register(Movies)


'''
    @admin.register(Movies)
    class MovieAdmin(admin.ModelAdmin):
        list_display = ("title_movie", "gener_movie")

        def save_model(self, request, obj, form, change):
            if obj.title_movie and not obj.description:
                dados_preenchido_IA = gerar_conteudo_com_ia(obj.title_movie)
                obj.description = dados_preenchido_IA
                
            super().save_model(request, obj, form, change)
'''
