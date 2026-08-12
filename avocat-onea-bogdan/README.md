# Cabinet Avocat Onea Bogdan Ionuț — site premium

Site static (HTML + CSS + JavaScript vanilla), fără framework, fără build step
obligatoriu și fără dependențe externe în afară de fonturile Google.

---

## Structura

```
avocat-onea-bogdan/
├── index.html                      pagina principală (one-page)
├── politica-confidentialitate.html
├── servicii/                       10 pagini de arii de practică (generate)
│   ├── drept-penal.html
│   ├── accidente-rutiere.html
│   ├── drept-civil.html
│   ├── dreptul-familiei.html
│   ├── succesiuni.html
│   ├── executare-silita.html
│   ├── drept-contraventional.html
│   ├── recuperari-creante.html
│   ├── daune-morale.html
│   └── evacuare.html
├── assets/
│   ├── css/style.css               întregul sistem de design
│   └── js/main.js                  meniu, reveal, acordeon, formular, hartă
├── tools/
│   ├── servicii.json               conținutul editabil al paginilor de servicii
│   └── build_servicii.py           generatorul paginilor
├── sitemap.xml
├── robots.txt
├── _redirects                      redirecturi 301 (Netlify)
└── .htaccess                       redirecturi 301 + cache + securitate (Apache/cPanel)
```

## Rulare locală

```bash
python3 -m http.server 4321 --directory .
```

Apoi deschideți `http://localhost:4321`.

> Deschiderea directă a fișierelor cu `file://` funcționează, dar unele browsere
> blochează `<use>` din SVG. Folosiți serverul local pentru o previzualizare fidelă.

## Editarea paginilor de servicii

Textele stau în `tools/servicii.json` (câmpurile `title`, `lead`, `body`, `metaDesc`…).
După modificare:

```bash
python3 tools/build_servicii.py
```

Scriptul regenerează toate cele 10 pagini, preluând antetul, subsolul și
sprite-ul de icoane din `index.html`, ca să nu existe două surse de adevăr.

## Publicare

- **Netlify / Vercel / Cloudflare Pages** — urcați folderul ca atare. `_redirects`
  este preluat automat de Netlify și Cloudflare Pages.
- **Hosting clasic (cPanel)** — copiați tot conținutul în `public_html/`.
  `.htaccess` se aplică automat.

Înainte de publicare, verificați că domeniul din `sitemap.xml`, din etichetele
`<link rel="canonical">` și din `robots.txt` este cel corect.

---

## Ce trebuie decis / completat

1. **Formularul de contact.** Fiind site static, formularul deschide acum
   aplicația de e-mail a vizitatorului cu mesajul pre-completat. Pentru trimitere
   directă din pagină, cea mai simplă variantă este [Formspree](https://formspree.io):
   adăugați `action="https://formspree.io/f/CODUL_DVS"` și `method="POST"` pe
   `<form id="contactForm">` și ștergeți blocul `e.preventDefault()` din
   `assets/js/main.js`. Validarea din pagină rămâne funcțională.
2. **Blogul.** Varianta statică nu include blog. Cele două articole existente sunt
   redirecționate provizoriu către aria de practică cea mai apropiată
   (vezi `_redirects`). Dacă blogul contează pentru SEO, cea mai bună soluție este
   un generator static (Eleventy / Astro) peste același design.
3. **Cifrele din banda de sub hero** (10 arii, 24h răspuns, program 09–17) sunt
   angajamente ale cabinetului, nu date verificabile. Confirmați-le sau
   modificați-le în `index.html`, secțiunea `.strip`.
4. **„Avocat definitiv, Baroul Maramureș”** din hero — de confirmat titulatura
   exactă înainte de publicare.
5. **Fotografii.** Designul este construit integral pe grafică vectorială, deci nu
   necesită poze. Dacă apar totuși fotografii de portret, locul firesc este
   secțiunea „Despre cabinet”, în locul cardului închis la culoare.

## Note de conformitate

- Nu există testimoniale, comparații cu alți avocați sau promisiuni de rezultat —
  restricții impuse de Statutul profesiei de avocat în materie de publicitate.
- Secțiunea de onorarii descrie criteriile, nu prețuri, cu trimitere la art. 127–128
  din Statut.
- Harta Google se încarcă **numai** după acordul explicit al vizitatorului, deci
  site-ul nu setează cookie-uri terțe la prima vizită.
- Formularul conține bifă de consimțământ și trimitere la politica de
  confidențialitate, plus mențiunea că transmiterea nu creează relație avocat–client.

## Credite tehnice

- Fonturi: [Cormorant Garamond](https://fonts.google.com/specimen/Cormorant+Garamond)
  și [Inter](https://fonts.google.com/specimen/Inter) (SIL Open Font License).
- Icoanele sunt trasee SVG în stil Feather/Lucide (licență MIT), redesenate inline
  în sprite-ul din `index.html`. Emblema din hero (balanța în sigiliu) este desenată
  de la zero pentru acest proiect.
