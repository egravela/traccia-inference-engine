# Traccia Inference Engine

Versione di [Unsloth Studio](https://github.com/unslothai/unsloth) con il brand La Traccia,
da eseguire in locale. Questo progetto non è affiliato a Unsloth AI né approvato da Unsloth AI.

## Origine e licenze

- Sorgenti originali: `unslothai/unsloth`, commit `195d3db3396b3b2094d48356bd7f656af9f66d4e`.
- L'interfaccia e il server (`unsloth/studio/`) e la CLI (`unsloth/unsloth_cli/`) sono **AGPL-3.0**
  ([testo](unsloth/studio/LICENSE.AGPL-3.0)). La libreria è **Apache-2.0**
  ([dettagli](unsloth/LICENSE)). Le note di copyright originali sono conservate.
- I font Archivo e IBM Plex Mono sono distribuiti con licenza SIL OFL 1.1; i testi sono in
  `unsloth/studio/frontend/public/fonts/traccia/`.

## Modifiche rispetto all'originale (1 dicembre 2026)

Le modifiche riguardano solo `unsloth/studio/frontend/` e sono raccolte nel commit di
personalizzazione:

- logo La Traccia al posto di icone, favicon e mascotte;
- palette La Traccia come tema predefinito, font Archivo e IBM Plex Mono caricati in locale
  ([traccia.css](traccia-branding/traccia.css));
- nome "Traccia Inference Engine" in titolo, manifest, barra laterale e traduzioni.

## Avvio in modalità sviluppo

Serve un ambiente Unsloth Studio con le dipendenze installate
([documentazione ufficiale](https://unsloth.ai/docs)). Dalla cartella del progetto, in due
terminali separati.

Backend, con il Python dell'ambiente di Unsloth:

```powershell
& "$env:USERPROFILE\.unsloth\studio\unsloth_studio\Scripts\python.exe" unsloth/studio/backend/run.py --api-only
```

Interfaccia (la prima volta, eseguire prima `npm.cmd --prefix unsloth/studio/frontend install`):

```powershell
npm.cmd --prefix unsloth/studio/frontend run dev -- --host 127.0.0.1
```

L'indirizzo è `http://localhost:5173`. L'opzione `--host 127.0.0.1` va mantenuta: senza, il
server di sviluppo è raggiungibile anche dalla rete.

## Runtime llama.cpp per i modelli GGUF

Per caricare modelli GGUF serve il runtime llama.cpp (`llama-server`), che l'installer di
Unsloth mette in `%USERPROFILE%\.unsloth\llama.cpp`. Su Windows, se i percorsi lunghi non
sono abilitati (`LongPathsEnabled = 0`), l'installazione fallisce con
`archive member escaped destination`, perché alcuni file estratti nella cartella temporanea
superano i 260 caratteri.

[scripts/install_llama_runtime.py](scripts/install_llama_runtime.py) esegue l'installer
ufficiale, non modificato, con la cartella temporanea nella forma estesa di Windows, che non
ha quel limite. Non servono diritti di amministratore. Lo stesso comando serve per installare
e per aggiornare il runtime, dalla cartella del progetto:

```powershell
python scripts\install_llama_runtime.py
```

In alternativa si possono abilitare i percorsi lunghi di Windows, da un terminale aperto
come amministratore; in quel caso funziona anche l'aggiornamento lanciato dall'applicazione.

## Stato

In modalità sviluppo sono state verificate le schermate di primo accesso. Il runtime
llama.cpp è stato verificato avviandolo direttamente con un modello GGUF, su GPU. Il
caricamento dei modelli dall'applicazione, le pagine interne, il training e la build di
produzione non sono ancora stati verificati.
