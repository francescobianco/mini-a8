# Appunti – sessione del 2026-12-01

## Cosa sappiamo
- La mini-USB del Mini A8 **non si fa riconoscere come USB dati**: il kernel la vede low-speed e fallisce l'enumerazione (`device descriptor read/64, error -32`, `error -71`). Serve solo a ricaricare.
- Adattatore **PL2303** (`067b:2303`, bcdDevice 3.00): la prova di ritorno (TXD↔RXD) **fallisce** → è guasto, non usarlo.
- Adattatore **CH340 con zoccolo ESP-01** (`1a86:7523`): la prova di ritorno **riesce** a 115200 e a 9600 → funziona.
  - Sullo zoccolo le etichette sono quelle dell'ESP: si collega TX del tracker su `TXD`, RX su `RXD` e GND su `GND`. VCC non va collegato.

## Prove sul tracker (pad attuali)
- Nessuna risposta `OK` ai comandi AT, a nessuna velocità tra 9600 e 921600.
- A 9600 torna solo l'eco parziale dei comandi mandati: è probabilmente il segnale che rimbalza attraverso la scheda, non il chip che risponde.
- All'accensione arrivano pochi byte (`00`, `80`, `F8`, `1E`).
- **18:10:54: raffica di 140 byte** ricevuta a 115200 senza che il PC trasmettesse (vedi `logs/2026-12-01_monitor115200.log`). Ci sono tanti `00`, `80`, `F8` e `FF`: potrebbero essere dati a velocità più alta (460800 o 921600) letti a 115200. Da verificare.
- Il CH340 è stato scollegato alle 18:13:19.

## Prossimi passi
1. Fare una foto della scheda per identificare con certezza i pad TX, RX e GND.
2. Ripetere l'ascolto lungo all'accensione a 460800 e 921600 per vedere se la raffica diventa leggibile.

## Strumenti
`tools/monitor.py <baud> <secondi> <file_log>`: ascolta `/dev/ttyUSB0` senza trasmettere e registra ogni pacchetto con l'ora, in esadecimale e in ASCII.
