from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Deck, Card
import json

@login_required
def home(request):
    decks = Deck.objects.filter(owner=request.user)
    return render(request, 'home.html', {'decks': decks})

@login_required
def new_deck(request):
    if request.method == 'POST':
        Deck.objects.create(title=request.POST['title'], owner=request.user)
        return redirect('home')
    return render(request, 'new_deck.html')

@login_required
def deck_detail(request, id):
    deck = get_object_or_404(Deck, id=id, owner=request.user)
    if request.method == 'POST':
        Card.objects.create(
            deck=deck,
            question=request.POST['question'],
            answer=request.POST['answer']
        )
        return redirect('deck_detail', id=id)
    return render(request, 'deck.html', {'deck': deck})

@login_required
def study(request, id):
    deck = get_object_or_404(Deck, id=id, owner=request.user)
    cards = list(deck.cards.values('question', 'answer'))
    return render(request, 'study.html', {
        'deck': deck,
        'cards_json': json.dumps(cards, ensure_ascii=False)
    })
