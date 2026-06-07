import random
from filereader import *

def generate_word():
    start_symbol=get_Section_content("Start_symbol")[0].strip()
    productions_raw=get_Section_content("Productions")
    rules={}
    for level in productions_raw:
        parts=level.split('-')
        left=parts[0].strip()  
        right=parts[1].strip()  
        if left not in rules:
            rules[left]=[]
        rules[left].append(right)
    current_string=start_symbol
    print(f"Start: {current_string}")
    while any(char.isupper() for char in current_string):
        for i, char in enumerate(current_string):
            if char.isupper():
                if char not in rules:
                    print(f"Eroare: Nu exista reguli de productie pentru '{char}'")
                    return
                chosen_rule=random.choice(rules[char])
                if chosen_rule=='e':
                    chosen_rule=''
                current_string=current_string[:i] +chosen_rule+current_string[i+1:]
                display_string=current_string if len(current_string)>0 else 'epsilon'
                print(f" -> {display_string}")
                break 
    print(f"\nCuvant valid generat cu succes: '{current_string}'")
generate_word()