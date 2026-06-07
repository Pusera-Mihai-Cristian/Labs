from filereader import *
w=input(f'Please insert a word using only letters from the given Alphabet:{get_Section_content("Alphabet")} ')
def epsilon(q, stack):
    ls=get_Section_content("Transitions")
    rezultate=[]
    for level in ls:
        ls2=level.split('-')
        if ls2[0].strip() == q and ls2[1].strip() == 'e':
            t_pop=ls2[2].strip()
            t_next_q=ls2[3].strip()
            t_push=ls2[4].strip()
            new_stack=list(stack)
            can_pop=False
            if t_pop=='e':
                can_pop=True
            elif len(new_stack)>0 and new_stack[-1]==t_pop:
                new_stack.pop()
                can_pop=True
            if can_pop:
                if t_push!='e':
                    for symbol in t_push:
                        new_stack.append(symbol)
                rezultate.append((t_next_q, new_stack))
    return rezultate

def sigma(q, x, stack):
    ls=get_Section_content("Transitions")
    rezultate=[]
    for level in ls:
        ls2=level.split('-')
        if ls2[0].strip()==q and ls2[1].strip()==x:
            t_pop=ls2[2].strip()
            t_next_q=ls2[3].strip()
            t_push=ls2[4].strip()
            new_stack=list(stack) 
            can_pop=False
            if t_pop=='e':
                can_pop=True
            elif len(new_stack)>0 and new_stack[-1]==t_pop:
                new_stack.pop()
                can_pop=True
            if can_pop:
                if t_push!='e':
                    for symbol in t_push:
                        new_stack.append(symbol)
                rezultate.append((t_next_q, new_stack))
    return rezultate

def Check(w):
    initial_state=get_Section_content("Initial_state")[0].strip()
    final_states=get_Section_content("Final_states")
    configs=[(initial_state, w, [])]
    visited=set()
    while len(configs) > 0:
        q, remaining_w, stack=configs.pop(0)
        if remaining_w=="" and q in final_states:
            print("The word does compute")
            return
        state_hash=(q, remaining_w, tuple(stack))
        if state_hash in visited:
            continue
        visited.add(state_hash)
        for next_q, next_stack in epsilon(q, stack):
            configs.append((next_q, remaining_w, next_stack))
        if len(remaining_w)>0:
            char=remaining_w[0]
            for next_q, next_stack in sigma(q, char, stack):
                configs.append((next_q, remaining_w[1:], next_stack))
    print("The word doesn't compute")

Check(w)