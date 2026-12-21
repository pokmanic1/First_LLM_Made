# ROADMAP — GPT de la zero (pe caractere, PyTorch)

> **Regulă pentru Claude:** citește acest fișier la începutul fiecărei sesiuni.
> La FIECARE commit / pas terminat îl actualizezi: schimbi `STATUS`, completezi bifele,
> mutați secțiunea „ACUM SUNTEM AICI" și rulezi `python show_roadmap.py` ca să arăți progresul colorat.
> Mesajele de commit menționează pasul din roadmap (ex: `[Pas 2] bigram + bucla de antrenare`).

Legendă: 🟢 DONE (terminat) · 🟡 DOING (în lucru) · ⚪ TODO (de făcut)

## Obiectiv
Un GPT mic, scris de noi, care învață să genereze text pe caractere (Shakespeare sau text românesc).
Scop principal: să ÎNȚELEGEM fiecare parte (embedding, atenție, Transformer, loss, backprop, antrenare).
Ritm: zile, nu luni. Utilizatorul știe Python; matematica o explicăm pe parcurs.

## Cum lucrăm
- Claude scrie codul pas cu pas și explică în română ÎNAINTE de cod.
- La pașii 3 și 4 (miezul) scrie utilizatorul părțile cheie; Claude ghidează.
- Fiecare pas = un fișier separat, cu un rezultat concret care se vede (loss, text generat).
- Backprop: PyTorch îl face automat (`loss.backward()`); îl explicăm. Bonus opțional: scris de mână.

## Structura proiectului (monorepo: AI + backend + frontend)
```
GPT from scratch/
├─ ROADMAP.md · show_roadmap.py · .gitignore
├─ ml/                      ← AI-ul (Python)
│  ├─ requirements.txt
│  ├─ steps/                ← fișierele de ÎNVĂȚAT, autonome: 01_data.py ... 05_train.py
│  ├─ src/gpt/              ← codul FINAL curat, pachet importabil
│  │  ├─ config.py · tokenizer.py · data.py · train.py · generate.py
│  │  └─ model/ attention.py · block.py · gpt.py
│  ├─ data/ (input.txt)  ·  checkpoints/ (modele salvate)  ·  tests/
├─ backend/                 ← API (FastAPI) care importă `gpt` și servește generarea — DUPĂ Pas 5
└─ frontend/                ← UI (Next.js) care vorbește cu backend-ul — DUPĂ backend
```
Regulă: în `steps/` învățăm (un fișier = o idee, merge singur). După fiecare pas, mutăm ce a mers
curat în `src/gpt/`. Backend-ul va face doar `from gpt.generate import ...`, fără să știe cum e antrenat modelul.

---

## ACUM SUNTEM AICI
**Pas 0 — Setup** (🟡). Structura de foldere e creată. Următorul: venv + PyTorch, apoi Pas 1.

---

## PASUL 0 — Setup
STATUS: DOING
**Scop:** mediu funcțional.
- [x] Python instalat (3.15.3)
- [x] Structura de foldere creată (ml/, backend/, frontend/)
- [ ] Mediu virtual `ml/.venv` + `pip install -r ml/requirements.txt` (PyTorch lipsește acum)
- [ ] Textul de antrenare ales și salvat ca `input.txt` (Shakespeare tiny sau text în română)
- [ ] Verificare: `python -c "import torch"` merge

## PASUL 1 — Date și tokenizare
STATUS: TODO
**Fișier:** `01_data.py`
**Ce înveți:** cum vede un model textul: caractere → numere (tokeni) → tensori.
- [ ] Citim `input.txt`, construim vocabularul (caractere unice)
- [ ] `encode` / `decode` (text ↔ liste de numere)
- [ ] Împărțire train / validare (90% / 10%)
- [ ] `get_batch`: loturi de (context, țintă) cu `block_size` și `batch_size`
- **Rezultat vizibil:** afișăm un lot și verificăm că ținta e contextul decalat cu 1.

## PASUL 2 — Modelul bigram + bucla de antrenare
STATUS: TODO
**Fișier:** `02_bigram.py`
**Ce înveți:** embedding, logits, cross-entropy, optimizer (AdamW), `backward()`, generare.
- [ ] `nn.Embedding(vocab, vocab)` ca model minimal
- [ ] Loss = cross-entropy; ne așteptăm la ~ln(vocab) la început (≈ 4.2)
- [ ] Bucla: `get_batch → forward → loss → zero_grad → backward → step`
- [ ] Funcția `generate` (softmax + eșantionare multinomială)
- **Rezultat vizibil:** loss scade (~2.5), textul generat e încă un „gibberish" dar cu formă.

## PASUL 3 — Self-attention (miezul 1) — scrie utilizatorul
STATUS: TODO
**Fișier:** `03_attention.py`
**Ce înveți:** de ce tokenii „se uită" la cei dinainte; Query, Key, Value; masca cauzală.
- [ ] Media cumulativă a trecutului (cu buclă, apoi cu matrice triunghiulară)
- [ ] Softmax cu mască (`-inf` deasupra diagonalei)
- [ ] Q, K, V: `wei = softmax(QKᵀ / √d) @ V`
- [ ] Embedding de poziție (pozițiile contează)
- [ ] Un singur „head" de atenție, ca modul `Head`
- **Rezultat vizibil:** loss sub bigram (~2.4 → ~2.2).

## PASUL 4 — Blocul Transformer complet (miezul 2) — scrie utilizatorul
STATUS: TODO
**Fișier:** `04_gpt.py`
**Ce înveți:** arhitectura GPT întreagă.
- [ ] Multi-head attention (mai multe head-uri în paralel, concatenate)
- [ ] Feed-forward (MLP) după atenție
- [ ] Conexiuni reziduale (`x + sublayer(x)`)
- [ ] LayerNorm (pre-norm)
- [ ] Dropout
- [ ] Stivuim N blocuri → `GPT` final
- **Rezultat vizibil:** loss ~1.5–1.7, text care arată a limbă.

## PASUL 5 — Antrenare serioasă, scalare, generare
STATUS: TODO
**Fișier:** `05_train.py` (+ `model.py` curățat)
**Ce înveți:** hiperparametri, overfitting, evaluare pe validare, salvarea modelului.
- [ ] Config: `n_layer`, `n_head`, `n_embd`, `block_size`, `lr`
- [ ] Evaluare periodică pe train/val
- [ ] Salvare / încărcare checkpoint
- [ ] Generare cu temperatură și top-k
- [ ] Rulare pe textul final, text lung generat
- **Rezultat vizibil:** un GPT propriu care scrie text coerent ca stil.

## BONUS (opțional, după Pas 5)
STATUS: TODO
- [ ] Backprop scris de mână (NumPy) pentru o rețea mică, comparat cu PyTorch
- [ ] Tokenizare BPE în loc de caractere
- [ ] Antrenare pe text românesc mai mare
