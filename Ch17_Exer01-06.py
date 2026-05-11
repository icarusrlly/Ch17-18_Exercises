from copy import deepcopy


class Card:
    suit_names = ["Clubs", "Diamonds", "Hearts", "Spades"]
    rank_names = [None, "Ace", "2", "3", "4", "5", "6", "7",
                  "8", "9", "10", "Jack", "Queen", "King"]

    def __init__(self, suit=0, rank=2):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{Card.rank_names[self.rank]} of {Card.suit_names[self.suit]}"


class Deck:

    def __init__(self, cards=None):
        self.cards = cards if cards else []

    def __str__(self):
        return "\n".join([str(card) for card in self.cards])


class Hand(Deck):

    def put_card(self, card):
        self.cards.append(card)


class Trick(Deck):

    def find_winner(self):
        if not self.cards: return None
        led_suit = self.cards[0].suit
        winner_index = 0
        best_card = self.cards[0]
        for i, card in enumerate(self.cards):
            if card.suit == led_suit:
                if card.rank > best_card.rank:
                    best_card = card
                    winner_index = i
        return winner_index


class PokerHand(Hand):

    def get_suit_counts(self):
        counter = {}
        for card in self.cards:
            counter[card.suit] = counter.get(card.suit, 0) + 1
        return counter

    def get_rank_counts(self):
        counter = {}
        for card in self.cards:
            counter[card.rank] = counter.get(card.rank, 0) + 1
        return counter

    def has_pair(self):
        counts = self.get_rank_counts()
        for val in counts.values():
            if val >= 2:
                return True
        return False

    def has_straight(self):
        ranks = sorted(list(set(card.rank for card in self.cards)))

        if 1 in ranks:
            ranks.append(14)
            ranks.sort()

        count = 1
        for i in range(len(ranks) - 1):
            if ranks[i + 1] == ranks[i] + 1:
                count += 1
                if count >= 5: return True
            else:
                count = 1
        return False

    def has_flush(self):
        counts = self.get_suit_counts()
        for val in counts.values():
            if val >= 5: return True
        return False

    def has_straight_flush(self):
        return self.has_straight() and self.has_flush()

    def has_full_house(self):
        counts = self.get_rank_counts().values()
        return 3 in counts and 2 in counts


# Test Pair
bad_hand = PokerHand([Card(0, 10), Card(1, 5)])
pair = deepcopy(bad_hand)
pair.put_card(Card(1, 10))  # Adding a second 10 to make a pair

print("Pair Hand Cards:")
print(pair)
print(f"Has Pair? {pair.has_pair()}")

# Test Full House
fh_hand = PokerHand([Card(0, 2), Card(1, 2), Card(2, 2), Card(0, 3), Card(1, 3)])
print(f"\nFull House Hand Cards:\n{fh_hand}")
print(f"Has Full House? {fh_hand.has_full_house()}")




