from renderers import IRenderer
from pokerHandsModule import EvaluadorPoker

def show_hand_cards(cards):
    hand_cards = ['_','_']
    for i, card in enumerate(cards[:2]):
        hand_cards[i] = str(card)
    return ' '.join(hand_cards)

def show_table_cards(cards):
    table_cards = ['_', '_', '_', '_', '_']
    for i, card in enumerate(cards[:5]):
        table_cards[i] = str(card)
    return ' '.join(table_cards)

def show_players_hands(cards):
    allcards = []
    if cards:
        for player_alias, p_cards in cards.items():
            hand_cards = ['_','_']
            for i, card in enumerate(p_cards[:2]):
                hand_cards[i] = str(card)
                hand = ' '.join(hand_cards)
            allcards.append([player_alias,hand])
    return allcards

def show_stage(val):
    match val:
        case -1:
            result = 'Not started'
        case 0:
            result = 'Dealing'
        case 1:
            result = 'Pre-Flop'
        case 2:
            result = 'Flop'
        case 3:
            result = 'Turn'
        case 4:
            result = 'River'
        case 5: 
            result = 'Showdown'
    return result 

class ConsoleRenderer(IRenderer):
    def __init__(self):
        self.environment_statebuffer = {}


    def observe(self, statebuffer):
        self.environment_statebuffer = statebuffer

    def render(self):
        state = self.environment_statebuffer.get_state()
        if state:
            print(state["name"])
            print('Round: ', state["round"])
            print('Hand: ' + show_hand_cards(state["player cards"]))
            print('Table: ' + show_table_cards(state["table cards"]))
            print('Stage: ' + show_stage(state["stage"]))
            print('Pot: ' + str(state["pot"]))
            print(show_players_hands(state["all-player-cards"]))

            #if state.get("winner") and :
            if not (state.get("winner") == ""):
                print('Winner: ' + state["winner"])
                if state.get("all_folded", False):
                    mano = 'Todos los jugadores foldearon'
                else:
                    resultado = EvaluadorPoker._evaluar_5_cartas(state["winner-hand"])
                    mano = resultado[1]
                print('Winner Hand: ' + mano)
            print("----------------")