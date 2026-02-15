from django.db import models

# Character, with child classes player and monster
class Character(models.Model):
    name = models.CharField(max_length=200)
    max_hp = models.IntegerField(default=0)
    current_hp = models.IntegerField(default=0)

    def __str__(self):
        return self.name
    
    def is_dead(self):
        return self.current_hp == 0