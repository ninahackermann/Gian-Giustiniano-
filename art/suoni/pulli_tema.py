"""Il tema di PULLI, tutto nostro: il richiamo della calopsita («Pul-li!», una nota corta e una lunga, una sesta piu' su) che diventa una canzone da viaggio. La maggiore.
Lo suonano giro_musica.py (la corsa) e menu_musica.py (piano piano, sotto i menu)."""
A1 = ['A', 'E/G#', 'F#m7', 'D', 'A', 'E', 'D', ('E', 'E7s')]; A2 = ['A', 'E/G#', 'F#m7', 'D', 'A', 'E', ('D', 'E'), 'A']; B = ['D', 'E', 'C#m7', 'F#m7', 'Bm7', 'E', 'A', 'A7']; C = ['F#m', 'F#m', 'D', 'D', 'Bm', 'Bm', 'E', 'E7']
M1 = 'E5/e C#6/q* -/e C#6/e B5/e A5/e | E5/e B5/q* -/e B5/e A5/e G#5/e | E5/e A5/q* -/e A5/e B5/e C#6/e | D6/q C#6/e B5/e A5/q F#5/q | E5/e C#6/q* -/e C#6/e D6/e E6/e | E5/e B5/q* -/e B5/e C#6/e D6/e | F#6/q* E6/e D6/q C#6/q | B5/q* A5/e B5/h'
M2 = 'E5/e C#6/q* -/e C#6/e B5/e A5/e | E5/e B5/q* -/e B5/e A5/e G#5/e | E5/e A5/q* -/e A5/e B5/e C#6/e | D6/q C#6/e B5/e A5/q F#5/q | E5/e C#6/q* -/e C#6/e D6/e E6/e | E5/e B5/q* -/e B5/e C#6/e D6/e | F#6/q D6/q B5/q G#5/q | A5/q. E5/e. C#6/e. A5/q> -/q'
MB = 'F#5/q A5/q D6/q* C#6/e | B5/h* G#5/e B5/e | E6/q* C#6/e B5/q G#5/q | A5/h* -/q | B5/q D6/q F#6/q* E6/e | D6/q B5/q G#5/q B5/q | C#6/q* D6/e E6/q C#6/q | G6/h E6/q C#6/q'
MC = 'F#5/s A5/s C#6/e A5/e F#5/e E5/e F#5/e. -/q | -/w | F#5/s A5/s D6/e A5/e F#5/e E5/e F#5/e. -/q | -/w | F#5/s B5/s D6/e B5/e F#5/e E5/e F#5/e. -/q | -/w | E5/s G#5/s B5/e E6/e B5/e G#5/e B5/e. -/q | D6/e. B5/e. G#5/e. B5/e. D6/e. E6/e. G#6/q>'
RC = '-/w | -/q C#6/s D6/s C#6/e A5/q F#5/q | -/w | -/q D6/s E6/s D6/e A5/q F#5/q | -/w | -/q D6/s E6/s F#6/e D6/q B5/q | -/w | -/w'
RA = '-/h -/e E5/e A5/e. C#6/e. | -/w | -/h -/e C#5/e F#5/e. A5/e. | -/w | -/h -/e E5/e A5/e. C#6/e. | -/w | -/w | -/h -/e A5/e C#6/e E6/e'
CB = 'D5/h F#5/h | E5/h* -/q | E5/h G#4/h | C#5/h* -/q | D5/h B4/h | G#4/h E5/h | E5/h A4/h | C#5/h E5/h'
CANTO = (('M1', M1, A1), ('M2', M2, A2), ('B', MB, B), ('C', MC, C), ('risposte C', RC, C), ('risposte A', RA, A2), ('contro B', CB, B))
