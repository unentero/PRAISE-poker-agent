import random
poker_strategy_table = {
    # pares
    ('A', 'A', 'pair'): 'good',
    ('K', 'K', 'pair'): 'good',
    ('Q', 'Q', 'pair'): 'good',
    ('J', 'J', 'pair'): 'good',
    ('10', '10', 'pair'): 'good',
    ('9', '9', 'pair'): 'mid',
    ('8', '8', 'pair'): 'mid',
    ('7', '7', 'pair'): 'mid',
    ('6', '6', 'pair'): 'mid',
    ('5', '5', 'pair'): 'bad',
    ('4', '4', 'pair'): 'bad',
    ('3', '3', 'pair'): 'bad',
    ('2', '2', 'pair'): 'bad',

    # cartas altas suited
    ('A', 'K', 's'): 'good',
    ('A', 'Q', 's'): 'good',
    ('A', 'J', 's'): 'good',
    ('A', '10', 's'): 'good',
    ('K', 'Q', 's'): 'good',
    ('K', 'J', 's'): 'mid',
    ('Q', 'J', 's'): 'mid',
    ('J', '10', 's'): 'mid',

    # cartas altas offsuit
    ('A', 'K', 'o'): 'good',
    ('A', 'Q', 'o'): 'mid',
    ('A', 'J', 'o'): 'mid',
    ('K', 'Q', 'o'): 'mid',

    # el resto se considerará 'bad'
}

def normal(percept):
    turn = percept.get("turn", False)
    hand = percept.get("hand cards", [])
    table = percept.get("table cards", [])

    if not turn:
        return {"name": "", "params": {}}

    if len(hand) < 2:
        return {"name": "check", "params": {}}

    r1 = hand[0].valor
    s1 = hand[0].palo
    r2 = hand[1].valor
    s2 = hand[1].palo   
    
    if r1 == r2:
        key = (r1, r2, "pair")
    elif not(r1 == r2) and s1==s2:
        key = (r1, r2, "s")
    else:
        key = (r1, r2, "o")
    
    decision = poker_strategy_table.get(key, "bad")
    if decision == "good":
        return {"name": "raise", "params": {"amount": 25}}
    if decision == "mid":
        return {"name": "check", "params": {}}
    return {"name": "fold", "params": {}}

def liar(percept):
    turn = percept.get("turn", False)
    hand = percept.get("hand cards", [])
    table = percept.get("table cards", [])

    if not turn:
        return {"name": "", "params": {}}

    if len(hand) < 2:
        return {"name": "check", "params": {}}

    r1 = hand[0].valor
    s1 = hand[0].palo
    r2 = hand[1].valor
    s2 = hand[1].palo
    
    if r1 == r2:
        key = (r1, r2, "pair")
    elif not(r1 == r2) and s1==s2:
        key = (r1, r2, "s")
    else:
        key = (r1, r2, "o")
    
    decision = poker_strategy_table.get(key, "bad")
    if decision == "good":
        return {"name": "check", "params": {}}
    if decision == "mid" or decision == "bad":
        return {"name": "raise", "params": {"amount": 25}}
    return {"name": "fold", "params": {}}

def coward(percept):
    turn = percept.get("turn", False)
    hand = percept.get("hand cards", [])
    table = percept.get("table cards", [])

    if not turn:
        return {"name": "", "params": {}}

    if len(hand) < 2:
        return {"name": "check", "params": {}}

    r1 = hand[0].valor
    s1 = hand[0].palo
    r2 = hand[1].valor
    s2 = hand[1].palo
    
    if r1 == r2:
        key = (r1, r2, "pair")
    elif not(r1 == r2) and s1==s2:
        key = (r1, r2, "s")
    else:
        key = (r1, r2, "o")
    
    decision = poker_strategy_table.get(key, "bad")
    if decision == "good":
        chance = random.random(0,1)
        if chance > 0.5:
            return {"name": "raise", "params": {"amount": 25}}
        else:
            return {"name": "check", "params": {}}
    if decision == "mid":
        return {"name": "fold", "params": {}}
    return {"name": "fold", "params": {}}

def brave(percept):
    turn = percept.get("turn", False)
    hand = percept.get("hand cards", [])
    table = percept.get("table cards", [])

    if not turn:
        return {"name": "", "params": {}}

    if len(hand) < 2:
        return {"name": "check", "params": {}}

    r1 = hand[0].valor
    s1 = hand[0].palo
    r2 = hand[1].valor
    s2 = hand[1].palo
    
    if r1 == r2:
        key = (r1, r2, "pair")
    elif not(r1 == r2) and s1==s2:
        key = (r1, r2, "s")
    else:
        key = (r1, r2, "o")
    
    decision = poker_strategy_table.get(key, "bad")
    if decision == "good":
        chance = random.random(0,1)
        if chance > 0.5:
            return {"name": "raise", "params": {"amount": 25}}
        else:
            return {"name": "check", "params": {}}
    if decision == "mid":
        return {"name": "check", "params": {}}
    return {"name": "check", "params": {}}