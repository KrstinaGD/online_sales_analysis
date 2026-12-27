# Online Sales Analysis

Završni projekat za kurs Introduction to Git and GitHub  
Krstina Gveric, IT Academy

## Pokretanje

Potreban je Python 3. Iz direktorijuma projekta pokreni `python main.py`.
Program kreira četiri primjera proizvoda i nasumično odabire tri različita
proizvoda. U korpu stavlja po jedan komad i ispisuje stavke i iznos za naplatu.

## Klase

- `Product` čuva naziv, jediničnu cijenu i količinu. Prikazuje podatke,
  mijenja količinu i računa vrijednost stavke.
- `ProductManager` dodaje i prikazuje proizvode, računa vrijednost
  inventara i uklanja proizvod po nazivu. Količina se ažurira na proizvodu.
- `Cart` dodaje stavke do raspoložive količine, prikazuje sadržaj i računa
  iznos za naplatu. Stavke korpe imaju vlastite količine.

Novčani iznosi računaju se pomoću `Decimal`. Demo ne zahtijeva dodatne
pakete niti lokalni `config.json`.

## Git

Grana `add-product-removal` uvodi uklanjanje proizvoda. Grana
`add-cart-functionality` uvodi korpu. Pri drugom spajanju zadržane su
izmjene primjera proizvoda s glavne grane i prikaz korpe iz druge grane.

Lokalna konfiguracija i snimci ekrana navedeni su u `.gitignore`.
