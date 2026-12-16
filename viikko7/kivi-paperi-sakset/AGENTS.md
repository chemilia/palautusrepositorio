# Projektin ohjeet

- Tämä on uv-projekti. Käytä riippuvuuksien hallintaan ja komentojen ajamiseen `uv`-työkaluja. Synkronoi ympäristö komennolla `uv sync`, lisää riippuvuuksia komennolla `uv add` ja suorita sovellus komennolla `uv run python3 src/index.py`. Säilytä `uv.lock` ajan tasalla uv:n avulla.
- Hyödynnä olemassa olevia moduuleja, luokkia ja rajapintoja mahdollisimman paljon. Tutki nykyinen toteutus ennen muutoksia, äläkä kopioi jo olemassa olevaa toimintoa uuteen paikkaan.
- Pelin sääntöjä, pisteytystä, pelisilmukkaa tai tekoälyn toimintaa ei saa toteuttaa uudelleen rinnakkaisena logiikkana. Laajenna nykyisiä toteutuksia ja käytä yhteisiä abstraktioita sekä tehdasta.
- Pidä pääohjelma irti konkreettisista pelitoteutuksista. Pelin valinta ja luonti kuuluvat tehdasfunktiolle tai -metodille.
- Jos sovellukseen lisätään palvelin tai muu verkkotoiminto, älä käytä porttia 5000 macOS:ssä, koska se on siellä varattu. Käytä toista porttia ja tee portista tarvittaessa konfiguroitava.
