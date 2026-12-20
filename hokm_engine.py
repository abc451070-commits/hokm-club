"""Core Hokm rules. Server must remain authoritative in production."""
from dataclasses import dataclass, field
from random import shuffle
from typing import Optional

SUITS = ("♠", "♥", "♦", "♣")
RANKS = ("2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A")
VALUE = {r: i for i, r in enumerate(RANKS)}

@dataclass(frozen=True)
class Card:
    suit: str
    rank: str
    def label(self) -> str:
        return f"{self.rank}{self.suit}"

@dataclass
class HokmHand:
    hands: list[list[Card]]
    hokm: Optional[str] = None
    leader: int = 0
    trick: list[tuple[int, Card]] = field(default_factory=list)
    tricks_won: list[int] = field(default_factory=lambda: [0, 0])
    current_player: int = 0
    finished: bool = False

def new_deck() -> list[Card]:
    deck = [Card(s, r) for s in SUITS for r in RANKS]
    shuffle(deck)
    return deck

def deal() -> HokmHand:
    deck = new_deck()
    hands = [deck[i*13:(i+1)*13] for i in range(4)]
    return HokmHand(hands=hands)

def legal_cards(hand: HokmHand, player: int) -> list[Card]:
    cards = hand.hands[player]
    if not hand.trick:
        return cards[:]
    lead_suit = hand.trick[0][1].suit
    suited = [c for c in cards if c.suit == lead_suit]
    return suited if suited else cards[:]

def play_card(hand: HokmHand, player: int, card: Card) -> dict:
    if hand.finished:
        raise ValueError("This hand has finished.")
    if player != hand.current_player:
        raise ValueError("It is not this player's turn.")
    legal = legal_cards(hand, player)
    if card not in legal:
        raise ValueError("You must follow suit when possible.")
    hand.hands[player].remove(card)
    hand.trick.append((player, card))
    result = {"played": card.label(), "trick_complete": False}
    if len(hand.trick) < 4:
        hand.current_player = (player + 1) % 4
        return result

    lead_suit = hand.trick[0][1].suit
    trump_cards = [(p, c) for p, c in hand.trick if hand.hokm and c.suit == hand.hokm]
    candidates = trump_cards if trump_cards else [(p, c) for p, c in hand.trick if c.suit == lead_suit]
    winner, winning_card = max(candidates, key=lambda pc: VALUE[pc[1].rank])
    hand.tricks_won[winner % 2] += 1
    hand.leader = winner
    hand.current_player = winner
    result.update({
        "trick_complete": True,
        "winner": winner,
        "winning_card": winning_card.label(),
        "team_tricks": hand.tricks_won[:],
    })
    hand.trick.clear()
    if hand.tricks_won[0] >= 7 or hand.tricks_won[1] >= 7:
        hand.finished = True
        result["hand_winner_team"] = 0 if hand.tricks_won[0] >= 7 else 1
    return result
