import os
import secrets
import sys
from threading import RLock

from flask import Flask, jsonify, render_template, request, session

from kps_tehdas import luo_peli
from tuomari import Tuomari


app = Flask(__name__)
app.secret_key = os.environ.get("KPS_SECRET_KEY", secrets.token_hex(32))

_pelit = {}
_pelit_lukko = RLock()
_pelimuodot = {"a": "pelaajat", "b": "tekoaly", "c": "vaikea"}


def _pelitila(peli):
    tuomari = peli["tuomari"]
    ottelu_ohi = tuomari.onko_ottelu_ohi()
    return {
        "active": not ottelu_ohi,
        "finished": ottelu_ohi,
        "winner": tuomari.ottelun_voittaja(),
        "mode": peli["mode"],
        "scores": {
            "first": tuomari.ekan_pisteet,
            "second": tuomari.tokan_pisteet,
            "ties": tuomari.tasapelit,
        },
        "round_count": peli["round_count"],
        "history": list(reversed(peli["history"][-8:])),
        "last_round": peli["history"][-1] if peli["history"] else None,
    }


def _istunnon_peli():
    peli_id = session.get("peli_id")
    if peli_id is None:
        return None
    return _pelit.get(peli_id)


@app.get("/")
def index():
    return render_template("index.html")


@app.get("/api/state")
def state():
    with _pelit_lukko:
        peli = _istunnon_peli()
        if peli is None:
            return jsonify({"active": False, "finished": False, "winner": None})
        return jsonify(_pelitila(peli))


@app.post("/api/new-game")
def new_game():
    data = request.get_json(silent=True) or {}
    mode = data.get("mode")
    if mode not in _pelimuodot:
        return jsonify({"error": "Tuntematon pelimuoto."}), 400

    peli_id = secrets.token_urlsafe(24)
    peli = {
        "mode": mode,
        "peli": luo_peli(mode),
        "tuomari": Tuomari(),
        "round_count": 0,
        "history": [],
    }
    with _pelit_lukko:
        _pelit[peli_id] = peli
        session["peli_id"] = peli_id
        return jsonify(_pelitila(peli))


@app.post("/api/move")
def move():
    data = request.get_json(silent=True) or {}
    ekan_siirto = data.get("move")

    with _pelit_lukko:
        peli = _istunnon_peli()
        if peli is None:
            return jsonify({"error": "Aloita ensin uusi peli."}), 400

        tuomari = peli["tuomari"]
        if tuomari.onko_ottelu_ohi():
            return jsonify({"error": "Ottelu on jo päättynyt."}), 409

        tokan_siirto = None
        if peli["mode"] == "a":
            tokan_siirto = data.get("opponent_move")
            if tokan_siirto is None:
                return jsonify({"error": "Valitse myös toisen pelaajan siirto."}), 400

        edelliset_pisteet = (
            tuomari.ekan_pisteet,
            tuomari.tokan_pisteet,
            tuomari.tasapelit,
        )
        try:
            vastustajan_siirto = peli["peli"].pelaa_kierros(
                ekan_siirto, tuomari, tokan_siirto
            )
        except ValueError as virhe:
            return jsonify({"error": str(virhe)}), 400

        voittaja = tuomari.ottelun_voittaja()
        if voittaja == "draw":
            tulos = "Ottelu päättyi tasapeliin"
        elif voittaja == "first":
            tulos = "Pelaaja 1 voitti ottelun" if peli["mode"] == "a" else "Sinä voitit ottelun"
        elif voittaja == "second":
            tulos = "Pelaaja 2 voitti ottelun" if peli["mode"] == "a" else "Tietokone voitti ottelun"
        elif tuomari.tasapelit > edelliset_pisteet[2]:
            tulos = "Tasapeli"
        elif tuomari.ekan_pisteet > edelliset_pisteet[0]:
            tulos = "Pelaaja 1 voitti" if peli["mode"] == "a" else "Sinä voitit"
        else:
            tulos = "Pelaaja 2 voitti" if peli["mode"] == "a" else "Tietokone voitti"

        peli["round_count"] += 1
        kierros = {
            "number": peli["round_count"],
            "first_move": ekan_siirto,
            "second_move": vastustajan_siirto,
            "result": tulos,
        }
        peli["history"].append(kierros)
        peli["history"] = peli["history"][-50:]
        return jsonify(_pelitila(peli))


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    if sys.platform == "darwin" and port == 5000:
        raise SystemExit("Portti 5000 ei ole käytössä macOS:ssä. Valitse esimerkiksi PORT=8000.")
    app.run(host="127.0.0.1", port=port, debug=False)