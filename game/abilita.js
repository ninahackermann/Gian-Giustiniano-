// What each hang glider is good at: one object comes out of the boxes more often. Only data, so that the garage can read it too.
// piu: how much is added to the weight of that object (the weights are in oggetti.js), wherever you are in the race
export const ABILITA = {
  classico: { oggetto: 'calamita', nome: 'Calamita', testo: 'La calamita esce più spesso: per 9 secondi tutte le spighe vengono da te', piu: 20 },
  piuma: { oggetto: 'stormo', nome: 'Stormo', testo: 'Lo stormo esce più spesso: tre calopsite piombano su chi hai davanti', piu: 15 },
  petali: { oggetto: 'ibisco', nome: 'Scudo di petali', testo: 'Lo scudo esce più spesso: per 9 secondi le uova tornano a chi le ha tirate', piu: 20 },
  stelle: { oggetto: 'spiga', nome: "Piuma d'oro", testo: "La piuma d'oro esce più spesso: 6 secondi invincibile", piu: 11 },
  foglia: { oggetto: 'cocco', nome: 'Cocco turbo', testo: 'Il cocco turbo esce più spesso: un turbo lungo, e cocchi in testa agli altri', piu: 17 },
};
export const abilita = id => ABILITA[id] || null;
