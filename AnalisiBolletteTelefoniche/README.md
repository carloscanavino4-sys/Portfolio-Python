Descrizione del progetto

Questo progetto è stato svolto per analizzare un campione di bollette telefoniche attraverso l'uso di 3 funzioni.
Le 3 funzioni sono: 

ottieniDatiTelefonate(nomefile): legge il file CSV delle telefonate, ignora righe vuote, intestazione e righe di malfunzionamento (#), scarta i record non validi (chiamate verso se stessi, date/ore fuori range, fine precedente all'inizio o durata superiore alle 10 ore) e restituisce una lista di tuple con i dati puliti e la durata in minuti.

calcolaBollette(datiChiamate): somma i minuti totali delle chiamate effettuate da ciascun cliente, sottrae i 20 minuti di bonus gratuito e calcola l'importo dovuto applicando una tariffa di 0.10 € per ogni minuto eccedente, restituendo un dizionario {codice_cliente: importo}.

calcolaCelleCongestionate(datiChiamate): conta quante chiamate partono da ciascuna cella, calcola la media delle chiamate per cella e restituisce la lista dei codici delle celle con un numero di chiamate in partenza superiore alla media.
