from filereader import *
w=input(f'Please insert a word using only letters from the given Alphabet:{get_Section_content("Alphabet")} ')
def sigma(q,x):
   ls=get_Section_content("Transitions")
   for level in ls:
      ls2=level.split('-')
      if q==ls2[0] and x==ls2[1]:
         return(ls2[2])
def Check(w):
   q=get_Section_content("Initial_state")[0].strip()
   for x in w :
      q=sigma(q,x) 
   if q in get_Section_content("Final_states"):
      print("The word does compute")
   else:
      print("The word doesn't compute")
   return
Check(w)