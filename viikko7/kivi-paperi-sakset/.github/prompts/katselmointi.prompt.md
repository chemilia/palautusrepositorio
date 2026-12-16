# Projektin koodikatselmointi

Katselmoi koko projektin koodi ja laadi löydöksistä kattava raportti.

## Katselmoinnin näkökulmat

### 1. Suunnitteluperiaatteet

Arvioi, kuinka hyvin projektin koodi noudattaa [kurssin osassa 4](https://studies.cs.helsinki.fi/ohtu/osa4/) käsiteltyjä suunnitteluperiaatteita.

Kiinnitä erityisesti huomiota seuraaviin asioihin:

- Koodin toisteisuus ja DRY-periaatteen noudattaminen.
- Turhat riippuvuudet ja komponenttien väliset vahvat kytkennät.
- Vastuiden jakaminen ja yhden vastuun periaate.
- Tarpeeton monimutkaisuus.
- Koodin luettavuus ja ylläpidettävyys.

### 2. Testien kattavuus ja laatu

Tarkastele projektin yksikkötestejä ja Robot Framework -testejä.

Arvioi seuraavat asiat:

- Onko projektin keskeiset toiminnallisuudet testattu?
- Testataanko normaalitilanteiden lisäksi virhetilanteita ja rajatapauksia?
- Ovatko testit luotettavia, selkeitä ja helposti ylläpidettäviä?
- Sisältävätkö testit riittävät ja tarkoituksenmukaiset tarkistukset?
- Onko projektissa toiminnallisuuksia, joiden testaus puuttuu tai on riittämätöntä?

Suorita testit ja tarkista testikattavuus, mikäli mahdollista. Jos testejä ei voida suorittaa, kerro raportissa syy.

### 3. Tietoturva

Tarkista projektin mahdolliset tietoturvaongelmat.

Kiinnitä erityisesti huomiota seuraaviin asioihin:

- Onko sovellus käynnistetty tuotantoympäristössä `debug=True`-asetuksella?
- Sisältääkö koodi kovakoodattuja salasanoja, salaisia avaimia tai muita salaisuuksia?
- Validoidaanko käyttäjän syötteet asianmukaisesti?
- Onko sovellus altis SQL-injektioille, XSS- tai CSRF-hyökkäyksille?
- Onko käyttäjien tunnistautuminen ja käyttöoikeuksien tarkistaminen toteutettu turvallisesti?

## Työskentelytapa

Noudata seuraavia ohjeita koko katselmoinnin ajan:

- Katselmoi koko projekti. Älä rajaa katselmointia git diffiin tai viimeisimpiin muutoksiin.
- Muodosta ennen katselmoinnin aloittamista luettelo kaikista projektin lähdekoodi- ja testitiedostoista.
- Lue ja katselmoi jokainen luettelossa oleva tiedosto. Älä jätä tiedostoja tarkastamatta oletusten perusteella.
- Suorita katselmointi itse. Älä delegoi tehtävää tai sen osia aliagentille.
- Älä muuta, lisää tai poista projektin tiedostoja katselmoinnin aikana.
- Älä toteuta korjauksia, vaan raportoi löydökset ja anna korjausehdotukset.
- Älä tee johtopäätöksiä tiedostoista, joita et ole tarkastanut.
- Kerro mahdollisista katselmoinnin rajoitteista.

## Raportin muoto

Jaa raportti seuraaviin osioihin:

1. Suunnitteluperiaatteet
2. Testien kattavuus ja laatu
3. Tietoturva
4. Yhteenveto
5. Katselmoidut tiedostot

Ilmoita jokaisesta löydöksestä:

- **Vakavuus:** kriittinen, korkea, keskitasoinen tai matala.
- **Tiedosto:** tiedoston nimi ja suhteellinen polku.
- **Rivit:** rivinumero tai riviväli, jossa ongelma sijaitsee.
- **Ongelma:** selkeä kuvaus löydetystä ongelmasta.
- **Vaikutus:** miksi ongelma on merkityksellinen.
- **Korjausehdotus:** konkreettinen ehdotus ongelman korjaamiseksi.

Käsittele jokainen katselmoinnin näkökulma omassa osiossaan. Jos jostakin näkökulmasta ei löydy huomautettavaa, kerro se ja perustele johtopäätöksesi.

Luettele raportin lopussa kaikki läpikäydyt tiedostot. Jos jotakin tiedostoa ei voitu tarkastaa, ilmoita tiedosto ja perustele, miksi sitä ei voitu katselmoida.

Älä päätä katselmointia ennen kuin kaikki tunnistetut lähdekoodi- ja testitiedostot on käyty läpi ja kaikki katselmoinnin näkökulmat on käsitelty.