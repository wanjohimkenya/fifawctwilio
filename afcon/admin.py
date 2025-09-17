from django.contrib import admin
from .models import AFCON

class PostAfcon(admin.ModelAdmin):
    list_display = ('team_name', 'coach_name', 'fifa_ranking', 'group', 'matches_played', 'wins', 'draws', 'losses', 'goals_for', 'goals_against', 'points')
    search_fields = ('team_name', 'coach_name', 'group')
    list_filter = ('group',)
    ordering = ('-points', 'fifa_ranking')

admin.site.register(AFCON, PostAfcon)


# Register your models here.
