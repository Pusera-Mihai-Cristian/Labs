from filereader import *

def convert_to_regex():
    states=[s.strip() for s in get_Section_content("States")]
    initial_state=get_Section_content("Initial_state")[0].strip()
    final_states=[s.strip() for s in get_Section_content("Final_states")]
    transitions=get_Section_content("Transitions")
    gnfa={}
    all_states=['START', 'FINAL']+states
    for s in all_states:
        gnfa[s]={}
    gnfa['START'][initial_state]='e'
    for f in final_states:
        gnfa[f]['FINAL']='e'
    for level in transitions:
        parts=level.split('-')
        q_from=parts[0].strip()
        char=parts[1].strip()
        q_to=parts[2].strip()
        if q_to in gnfa[q_from]:
            gnfa[q_from][q_to]=f"({gnfa[q_from][q_to]}|{char})"
        else:
            gnfa[q_from][q_to]=char
    def concat(r1, r2):
        if r1=='e': return r2
        if r2=='e': return r1
        r1_str=f"({r1})" if '|' in r1 and len(r1) > 1 else r1
        r2_str= f"({r2})" if '|' in r2 and len(r2) > 1 else r2
        return f"{r1_str}{r2_str}"
    def star(r):
        if r=='e': return 'e'
        if len(r)==1: return f"{r}*"
        return f"({r})*"
    for q in states:
        in_states=[p for p in gnfa if q in gnfa[p] and p != q]
        out_states=[r for r in gnfa[q] if r != q]
        loop=gnfa[q].get(q, None)
        loop_str=star(loop) if loop else 'e'
        for p in in_states:
            for r in out_states:
                R_in=gnfa[p][q]
                R_out=gnfa[q][r]
                path=concat(R_in, loop_str)
                path=concat(path, R_out)
                if r in gnfa[p]:
                    gnfa[p][r]=f"({gnfa[p][r]}|{path})"
                else:
                    gnfa[p][r]=path
        del gnfa[q]
        for p in gnfa:
            if q in gnfa[p]:
                del gnfa[p][q]
    if 'FINAL' in gnfa['START']:
        regex_final = gnfa['START']['FINAL']
        print(regex_final)
    else:
        print("\nLimbajul este vid (niciun drum spre starea finala).")
convert_to_regex()