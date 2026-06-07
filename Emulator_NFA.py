from filereader import *
w=input(f'Please insert a word using only letters from the given Alphabet:{get_Section_content("Alphabet")} ')
def sigma(q, x):
    ls=get_Section_content("Transitions")
    next_states=[] 
    for level in ls:
        ls2=level.split('-')
        if q==ls2[0] and x==ls2[1]:
            next_states.append(ls2[2]) 
    return next_states
def Check(w):
    current_states=[get_Section_content("Initial_state")[0].strip()]
    for x in w:
        new_states=[]
        for q in current_states:
            tranzitii_posibile = sigma(q, x)
            if tranzitii_posibile:
                new_states.extend(tranzitii_posibile)
        current_states=list(set(new_states))
    stari_finale=get_Section_content("Final_states")
    accepted=False
    for q in current_states:
        if q in stari_finale:
            accepted=True
            break
    if accepted:
        print("The word does compute")
    else:
        print("The word doesn't compute")
    return
Check(w)