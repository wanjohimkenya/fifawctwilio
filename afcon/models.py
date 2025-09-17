from django.db import models
class AFCON(models.Model):
    team_name = models.CharField(max_length=100)
    coach_name = models.CharField(max_length=100)
    fifa_ranking = models.IntegerField()
    group = models.CharField(max_length=10)
    matches_played = models.IntegerField()
    wins = models.IntegerField()
    draws = models.IntegerField()
    losses = models.IntegerField()
    goals_for = models.IntegerField()
    goals_against = models.IntegerField()
    points = models.IntegerField()

    def __str__(self):
        return self.team_name


