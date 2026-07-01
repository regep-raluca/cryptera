# Cryptera

Cryptera este un agent conversațional educațional pentru criptografie, dezvoltat în cadrul lucrării de diplomă susținută la Universitatea Politehnica Timișoara (UPT), Facultatea de Automatică și Calculatoare. Asistentul interacționează în limba română și ajută utilizatorii să exploreze conceptele fundamentale de securitate criptografică, criptografia simetrică, funcțiile hash și criptografia asimetrică, prin explicații, comparații și demonstrații de benchmarking în timp real.

**Adresa repository-ului:** https://github.com/regep-raluca/cryptera

## Descrierea livrabilelor proiectului

Repository-ul conține întregul cod sursă al aplicației (fără fișiere binare compilate, artefacte de build sau foldere de dependențe precum `node_modules`). Proiectul este format din trei componente principale:

- **Motorul conversațional Rasa** (rădăcina repository-ului): pipeline-ul NLU, politicile de dialog, domeniul, datele de antrenare și acțiunile personalizate, scrise în Python.
  - `data/nlu.yml`, `data/rules.yml`: date de antrenare și reguli de conversație
  - `domain.yml`: domeniul agentului (intenții, răspunsuri, sloturi)
  - `config.yml`: configurația pipeline-ului NLU și a politicilor de dialog
  - `endpoints.yml`, `credentials.yml`: endpoint-urile serviciilor și credențialele canalelor
  - `actions/actions.py`, `actions/constants.py`: acțiunile personalizate și baza de cunoștințe folosită de asistent
  - `tests/test_stories.yml`: scenarii de test pentru conversații

- **Interfața web** (`cryptera-ui/`): un frontend Next.js/React/TypeScript stilizat cu Tailwind CSS, folosit pentru interacțiunea cu asistentul și pentru afișarea rezultatelor de benchmarking criptografic (grafice, comparații, dashboard-uri).

- **Scripturile de benchmarking** (rulate pe o mașină virtuală Ubuntu la distanță, apelate prin protocolul SSH de către acțiunile personalizate): scripturi Python independente care măsoară și compară algoritmi criptografici:
  - `symmetric_compare.py`: compară AES, DES și 3DES în modurile CBC sau ECB (timp de execuție, dimensiunea textului cifrat)
  - `hash_compare.py`: compară MD5, SHA-256 și SHA-512 (digest, timp de execuție, dimensiunea rezultatului)
  - `rsa_compare.py`: compară dimensiuni de cheie RSA de 1024/2048/4096 biți (timp de criptare, dimensiunea textului cifrat)

## Cerințe preliminare

- Python 3.9–3.10 (necesar pentru Rasa)
- Node.js 18+ și npm
- Un mediu compatibil cu Rasa (recomandat: un mediu virtual dedicat, ex. `rasa_env`)
- Acces SSH la o mașină virtuală Ubuntu, dacă scripturile de benchmarking urmează să fie rulate la distanță, ca în configurația originală

## Pașii de compilare

### 1. Motorul Rasa

```bash
# Se creează și se activează un mediu virtual
python -m venv rasa_env
source rasa_env/bin/activate        # Linux/macOS
rasa_env\Scripts\activate           # Windows

# Se instalează Rasa și dependințele
pip install rasa

# Se antrenează modelul NLU/de dialog
rasa train
```

Acest pas produce o arhivă cu modelul antrenat în directorul `models/`.

### 2. Interfața web

```bash
cd cryptera-ui
npm install
npm run build
```

## Pașii de instalare și lansare a aplicației

### 1. Pornirea serverului de acțiuni Rasa (acțiuni personalizate)

```bash
rasa run actions
```

Implicit, acesta ascultă pe `http://localhost:5055`, conform `action_endpoint`-ului configurat în `endpoints.yml`.

### 2. Pornirea serverului Rasa

Într-un terminal separat, din rădăcina repository-ului:

```bash
rasa run --enable-api --cors "*"
```

### 3. Pornirea interfeței web

Într-un alt terminal separat:

```bash
cd cryptera-ui
npm run dev      # mod de dezvoltare, http://localhost:3000
# sau
npm run start    # mod de producție, după `npm run build`
```

### 4. (Opțional) Scripturile de benchmarking

Scripturile `symmetric_compare.py`, `hash_compare.py` și `rsa_compare.py` pot fi rulate independent, fie local, fie pe o mașină la distanță accesibilă prin SSH:

```bash
python symmetric_compare.py "text de test"
python hash_compare.py "text de test"
python rsa_compare.py "text de test"
```

Fiecare script afișează la ieșirea standard un obiect JSON cu rezultatele comparației, format așteptat de acțiunile custom din `actions/actions.py`.

## Observații

- Credențialele sensibile (de exemplu, parola SSH folosită pentru a accesa mașina virtuală de benchmarking) sunt citite din variabile de mediu și nu sunt stocate în repository.
- Artefactele compilate, directoarele de dependențe (`node_modules`) și arhiva modelului Rasa antrenat sunt excluse din controlul versiunilor prin `.gitignore` și trebuie regenerate folosind pașii de compilare de mai sus.