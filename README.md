# Animali strani

Guida personale, in italiano, a comportamenti e adattamenti animali insoliti. Il progetto raccoglie casi singoli organizzati per tassonomia, con tag trasversali e fonti per poter approfondire.

Non è un catalogo completo delle specie né una banca dati tassonomica: lo scopo è raccontare fenomeni notevoli distinguendo, per quanto possibile, risultati scientifici e interpretazioni. Ogni scheda dovrebbe indicare le fonti e il livello di affidabilità; le ipotesi e le informazioni ancora da verificare vanno segnalate come tali.

Il sito è costruito con MkDocs Material e pubblicato su GitHub Pages.

## Pubblicazione su GitHub Pages

Il workflow `.github/workflows/deploy.yml` esegue `mkdocs build` e pubblica il contenuto di `site/` su GitHub Pages quando viene aggiornato il branch `main`; si può avviare anche manualmente dalla scheda **Actions**.

Il repository GitHub del progetto è <https://github.com/corvant13/animali_strani>. Per creare una copia di lavoro Git (una sola volta):

```sh
git clone https://github.com/corvant13/animali_strani.git
cd animali_strani
```

Per abilitare GitHub Pages la prima volta, nelle impostazioni del repository seleziona **Settings → Pages → Build and deployment → Source: GitHub Actions**. Poi controlla la scheda **Actions**: al termine del workflow il sito è disponibile su `https://corvant13.github.io/animali_strani/`.

Dopo la prima configurazione, dalla copia clonata controlla i file e pubblica le modifiche:

```sh
git status
git add <file-o-cartella-modificati>
git commit -m "Descrizione della modifica"
git push origin main
```

Ogni push su `main` avvia automaticamente una nuova build e pubblicazione. L'indirizzo canonico del sito è già configurato in `mkdocs.yml` (`site_url`).

Per provare la build senza pubblicare, installa le dipendenze e avvia MkDocs in locale:

```sh
pip install -r requirements.txt
mkdocs serve
```

Apri <http://127.0.0.1:8000>. Per controllare una build di produzione usa `mkdocs build`.

## Aggiungere un animale

1. Crea un file `.md` nella cartella del gruppo, dentro `docs/animali/` (es. `docs/animali/invertebrati/molluschi/cefalopodi/polpo-coccodrillo.md`).
2. Copia il modello da `docs/guida/07-template.md` e compilalo.
3. Usa i tag con prefisso per habitat, dieta e tipo di adattamento; la guida spiega le etichette disponibili. Cita le fonti e non presentare come certo ciò che è ipotesi o deriva da specie affini.
4. Salva, fai commit e push su `main`. Menu, ricerca e pagina Tag si aggiornano durante la build.

Si può fare anche dal telefono con l'editor web di GitHub (tasto `.` nella pagina del repository, o l'icona della matita su un file).

## Come è fatto

- `docs/` contiene tutte le pagine. Il nome mostrato nel menu per ogni gruppo viene dal titolo (`# ...`) del suo `index.md`, grazie a `hooks/nav_titles.py`.
- `mkdocs.yml` è la configurazione del sito.
- `.github/workflows/deploy.yml` costruisce e pubblica il sito.

Le directory tassonomiche hanno nomi senza prefissi numerici; i titoli dei gruppi vengono dai rispettivi `index.md`. Nel menu compaiono solo i rami di `docs/animali/` che contengono almeno una scheda animale. I nomi delle directory fanno parte degli URL: rinominare una categoria in futuro cambierebbe il suo indirizzo pubblico.

## Cosa è stato verificato

La build locale verifica che le pagine siano compilabili; la pubblicazione dipende dalle impostazioni GitHub Pages e dal workflow del repository. Se il workflow fallisce, il log è disponibile nella scheda **Actions**.
