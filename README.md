# Animali strani

Guida ai comportamenti e agli adattamenti più strani degli animali, pubblicata come sito con MkDocs Material e GitHub Pages.

## Pubblicare il sito (una volta sola)

1. Su GitHub crea un repository nuovo, per esempio `animali-guida`. Pubblico, senza README né altri file iniziali.
2. Decomprimi lo zip e apri la cartella in Visual Studio Code.
3. Nel terminale di VS Code:

   ```
   git init
   git add .
   git commit -m "Prima versione"
   git branch -M main
   git remote add origin https://github.com/corvant13/animali_strani.git
   git push -u origin main
   ```

4. Su GitHub: **Settings → Pages → Build and deployment → Source: GitHub Actions**.
5. Nella scheda **Actions** parte da solo il workflow "Pubblica il sito". Quando diventa verde, l'indirizzo è `https://corvant13.github.io/animali_strani/`.
6. Facoltativo: scommenta `site_url` in `mkdocs.yml` e metti l'indirizzo vero.

Da qui in poi, ogni push su `main` ricostruisce e pubblica il sito in circa un minuto.

## Aggiungere un animale

1. Crea un file `.md` nella cartella del gruppo, dentro `docs/animali/` (es. `docs/animali/01-invertebrati/06-molluschi/03-cefalopodi/polpo-coccodrillo.md`).
2. Copia il modello da `docs/guida/07-template.md` e compilalo.
3. Usa per habitat, dieta e tipo di adattamento i tag con prefisso elencati in `docs/guida/`.
4. Salva, fai commit e push. Il menu e la pagina Tag si aggiornano da soli.

Si può fare anche dal telefono con l'editor web di GitHub (tasto `.` nella pagina del repository, o l'icona della matita su un file).

## Provare il sito sul PC

Serve Python.

```
pip install -r requirements.txt
mkdocs serve
```

Poi apri http://127.0.0.1:8000.

## Come è fatto

- `docs/` contiene tutte le pagine. Le cartelle in `docs/animali/` hanno un prefisso numerico solo per l'ordine nel menu, che non compare nel sito: il nome nel menu viene dal titolo (`# ...`) del file `index.md` di ogni cartella (regola in `hooks/nav_titles.py`).
- `mkdocs.yml` è la configurazione del sito.
- `.github/workflows/deploy.yml` costruisce e pubblica il sito.

## Cosa è stato verificato

La costruzione del sito è stata provata con MkDocs 1.6.1 e Material 9.7.7, senza avvisi. La pubblicazione su GitHub Pages non è stata provata: se il workflow fallisce, apri il log nella scheda Actions e mandamelo.
