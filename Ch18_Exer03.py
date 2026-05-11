from collections import defaultdict


class PokerHand:
    def __init__(self):
        self.cards = []

    def add_card(self, card):
        self.cards.append(card)


def partition(self):
    hands = defaultdict(PokerHand)

    for card in self.cards:
        hands[card.suit].add_card(card)

    return hands

