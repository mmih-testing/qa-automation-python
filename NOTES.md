# Cheat Sheet & Notițe QA Automation (Python + Playwright + Pytest)

Un ghid rapid cu toate comenzile de terminal, funcțiile Playwright și soluțiile pentru erorile întâlnite în timpul configurării proiectului.

---

## 1. Comenzi Git

| Comandă | Descriere |
| :--- | :--- |
| `git clone <URL>` | Descarcă o copie a repository-ului de pe GitHub pe calculatorul local. |
| `git config --global user.name "Nume"` | Setează numele de autor asociat commit-urilor. |
| `git config --global user.email "email"` | Setează adresa de email asociată contului GitHub. |

---

## 2. Mediul Virtual Python (`venv`)

| Comandă | Descriere |
| :--- | :--- |
| `python -m venv venv` | Creează un folder numit `venv` care conține un mediu virtual izolat. |
| `.\venv\Scripts\Activate.ps1` | **(Windows PowerShell)** Activează mediul virtual. *(Apare `(venv)` în terminal)*. |
| `source venv/bin/activate` | **(Mac / Linux)** Activează mediul virtual. |

*Notă:* Primul `venv` reprezintă modulul Python (`-m venv`), iar al doilea `venv` este numele folderului creat.

---

## 3. Instalare Pachete & Dependențe

| Comandă | Descriere |
| :--- | :--- |
| `pip install pytest pytest-playwright` | Instalează framework-ul Pytest și plugin-ul de Playwright. |
| `playwright install` | Descarcă executabilele browserelor (Chromium, Firefox, WebKit). |
| `playwright install chromium` | Descarcă doar browserul Chromium (util când rețeaua e lentă/blocată). |

---

## 4. Rularea Testelor (`pytest`)

| Comandă | Descriere |
| :--- | :--- |
| `pytest` | Rulează automat toate fișierele de test (`test_*.py`) în fundal (*headless*). |
| `pytest --headed` | Rulează testele afișând fereastra fizică de browser pe ecran. |
| `PWDEBUG=1 pytest --headed` | Deschide **Playwright Inspector** pentru rulare pas cu pas și debugging. |

---

## 5. Locatori Playwright (`page.get_by_*`)

| Metodă | Descriere & Utilizare |
| :--- | :--- |
| `page.get_by_role("button", name="...")` | Caută elemente după rolul lor accesibil (`button`, `link`, `heading`). |
| `page.get_by_alt_text("...", exact=True)` | Caută imagini după textul `alt`. Parametrul `exact=True` evită potrivirile parțiale. |
| `page.get_by_text("...")` | Caută elemente pe baza textului vizibil afișat. |

---

## 6. Acțiuni și Aserțiuni (`expect`)

| Cod | Descriere |
| :--- | :--- |
| `page.goto("https://...")` | Deschiderea unei adrese web. |
| `element.click()` | Dă click pe un element specificat. |
| `element.is_visible()` | Returnează `True` / `False` dacă elementul este vizibil în pagină. |
| `expect(page).to_have_title("...")` | Validează că titlul paginii este cel așteptat. |
| `expect(element).to_be_visible()` | Validează că elementul este afișat vizual pe ecran. |

---

## 7. Troubleshooting (Erori Frecvente)

* **`Python was not found / 'py' is not recognized`**:
  * Python nu este instalat sau nu s-a bifat opțiunea `Add python.exe to PATH` la instalare.
* **`Strict mode violation: resolved to X elements`**:
  * Căutarea a returnat mai multe elemente identice.
  * *Soluție:* Folosește `exact=True`, adaugă parametri mai specifici sau folosește `.first`.
* **`Locator expected to be visible (Actual: None)`**:
  * Elementul există în DOM, dar este ascuns din CSS, acoperit de un modal de cookie-uri, sau e nevoie de acționarea în prealabil a bannerului.
* **`Download failure / 0x80070005`**:
  * VPN-ul sau firewall-ul companiei blochează descărcările. Deconectează VPN-ul la rularea `playwright install` sau folosește browserul local instalat (`--browser-channel chrome`).
