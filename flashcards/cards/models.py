from django.db import models
from django.contrib.auth.models import User

class Deck(models.Model):
    title = models.CharField("Название", max_length=100)
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class Card(models.Model):
    deck = models.ForeignKey(Deck, on_delete=models.CASCADE, related_name='cards')
    question = models.TextField("Вопрос")
    answer = models.TextField("Ответ")

    def __str__(self):
        return self.question[:30]