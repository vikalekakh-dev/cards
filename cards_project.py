import random

class Card:
    def __init__(self, color, shape, fill, count):
        self.color = color
        self.shape = shape
        self.fill = fill
        self.count = count

    def is_pair(self, other_card):
        # Count how many identical characteristics there are between the two cards
        identical_attributes = 0
        if self.color == other_card.color:
            identical_attributes += 1
        if self.shape == other_card.shape:
            identical_attributes += 1
        if self.fill == other_card.fill:
            identical_attributes += 1
        if self.count == other_card.count:
            identical_attributes += 1

        return identical_attributes >= 2

    # A valid pair if at least two properties are the same
    def __repr____(self):
        return f"Card(color={self.color}, shape={self.shape}, fill={self.fill}, count={self.count})"


# Function to create a deck of cards
def create_deck(deck_size, colors, shapes, counts, fills):
    deck = []
    used_combinations = set()

    while len(deck) < deck_size:
        color = random.choice(colors)
        shape = random.choice(shapes)
        fill = random.choice(fills)
        count = random.choice(counts)

        combination = (color, shape, fill, count)

        if combination not in used_combinations:
            deck.append(Card(color, shape, fill, count))
            used_combinations.add(combination)

    return deck

# Game evaluation function
def evaluate_game(deck):
    pair_count = 0

    # Check all possible card pairs
    for i in range(len(deck)):
        for j in range(i + 1, len(deck)):
            if deck[i].is_pair(deck[j]):
                pair_count += 1

    # Check according to the defined rules
    if pair_count > 4:
        return "Very Successful"
    elif pair_count > 2:
        return "Successful"
    else:
        return "Not Successful"




#Test for code
colors = ["red", "green", "purple"]
shapes = ["oval", "diamond", "squiggle"]
counts = [1, 2, 3]
fills = ["solid", "striped", "empty"]

deck = create_deck(81, colors, shapes, counts, fills)

print("Deck:")
for card in deck:
    print(card)

result = evaluate_game(deck)
print("\nGame Evaluation:", result)
