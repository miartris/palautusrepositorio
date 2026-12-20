from html import escape
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs

from kps import TekoalyRajapinta
from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from tuomari import Tuomari


PELIMUODOT = {
    "pelaajat": "Pelaaja vastaan pelaaja",
    "tekoaly": "Pelaaja vastaan tekoäly",
    "parempi": "Pelaaja vastaan parannettu tekoäly",
}

SIIRROT = {
    "k": "Kivi",
    "p": "Paperi",
    "s": "Sakset",
}

VOITTOEHTO = "vähintään 3 voittoa ja kahden voiton johto"


class Peli:
    def __init__(self) -> None:
        self.nollaa()

    def nollaa(self) -> None:
        self.pelimuoto: str | None = None
        self.tuomari = Tuomari()
        self.tekoaly: TekoalyRajapinta | None = None
        self.ekan_siirto: str | None = None
        self.voittaja: str | None = None
        self.viesti = "Valitse pelimuoto aloittaaksesi."
        self.kierrokset: list[tuple[str, str, str]] = []

    def aloita(self, pelimuoto: str) -> None:
        if pelimuoto not in PELIMUODOT:
            raise ValueError("Tuntematon pelimuoto.")

        self.nollaa()
        self.pelimuoto = pelimuoto

        if pelimuoto == "tekoaly":
            self.tekoaly = Tekoaly()
        elif pelimuoto == "parempi":
            self.tekoaly = TekoalyParannettu(10)

        self.viesti = "Valitse siirtosi."

    def pelaa_siirto(self, siirto: str) -> None:
        if self.voittaja is not None:
            return
        if self.pelimuoto is None:
            raise ValueError("Valitse ensin pelimuoto.")
        if siirto not in SIIRROT:
            raise ValueError("Virheellinen siirto.")

        if self.pelimuoto == "pelaajat":
            if self.ekan_siirto is None:
                self.ekan_siirto = siirto
                self.viesti = f"Pelaaja 1 valitsi {SIIRROT[siirto]}. Pelaaja 2, valitse siirtosi."
                return

            eka = self.ekan_siirto
            toka = siirto
            self.ekan_siirto = None
        else:
            if self.tekoaly is None:
                raise RuntimeError("Tekoälyä ei ole alustettu.")

            eka = siirto
            toka = self.tekoaly.anna_siirto()
            if self.pelimuoto == "parempi":
                self.tekoaly.aseta_siirto(siirto)

        ekan_pisteet = self.tuomari.ekan_pisteet
        tokan_pisteet = self.tuomari.tokan_pisteet
        self.tuomari.kirjaa_siirto(eka, toka)

        if eka == toka:
            tulos = "Tasapeli"
        elif self.tuomari.ekan_pisteet > ekan_pisteet:
            tulos = "Sinä voitit kierroksen" if self.pelimuoto != "pelaajat" else "Pelaaja 1 voitti kierroksen"
        elif self.pelimuoto == "pelaajat":
            tulos = "Pelaaja 2 voitti kierroksen"
        else:
            tulos = "Tietokone voitti kierroksen"

        ekan_pisteet = self.tuomari.ekan_pisteet
        tokan_pisteet = self.tuomari.tokan_pisteet
        if ekan_pisteet >= 3 and ekan_pisteet >= tokan_pisteet + 2:
            self.voittaja = "Pelaaja 1" if self.pelimuoto == "pelaajat" else "Sinä"
        elif tokan_pisteet >= 3 and tokan_pisteet >= ekan_pisteet + 2:
            self.voittaja = "Pelaaja 2" if self.pelimuoto == "pelaajat" else "Tietokone"

        if self.voittaja is not None:
            if self.voittaja == "Sinä":
                self.viesti = f"Sinä voitit pelin: {VOITTOEHTO}!"
            else:
                self.viesti = f"{self.voittaja} voitti pelin: {VOITTOEHTO}!"
        else:
            self.viesti = f"{SIIRROT[eka]} vastaan {SIIRROT[toka]} — {tulos}."
        self.kierrokset.append((SIIRROT[eka], SIIRROT[toka], tulos))
        self.kierrokset = self.kierrokset[-10:]


def _siirtopainikkeet() -> str:
    painikkeet = "".join(
        f'<button name="move" value="{siirto}">{nimi} ({siirto})</button>'
        for siirto, nimi in SIIRROT.items()
    )
    return f'<form class="moves" method="post" action="/move">{painikkeet}</form>'


def _sivu(peli: Peli) -> str:
    if peli.pelimuoto is None:
        ohjaimet = (
            '<form class="modes" method="post" action="/start">'
            '<button name="mode" value="tekoaly">Pelaa tekoälyä vastaan</button>'
            '<button name="mode" value="parempi">Pelaa parannettua tekoälyä vastaan</button>'
            '<button name="mode" value="pelaajat">Kaksi pelaajaa</button>'
            "</form>"
        )
        tulostaulu = ""
        historia = ""
        voitto = ""
    else:
        eka_nimi = "Pelaaja 1" if peli.pelimuoto == "pelaajat" else "Sinä"
        toka_nimi = "Pelaaja 2" if peli.pelimuoto == "pelaajat" else "Tietokone"
        tulostaulu = (
            '<section class="score" aria-label="Pelitilanne">'
            f'<div><span>{eka_nimi}</span><strong>{peli.tuomari.ekan_pisteet}</strong></div>'
            f'<div><span>{toka_nimi}</span><strong>{peli.tuomari.tokan_pisteet}</strong></div>'
            f'<div><span>Tasapelit</span><strong>{peli.tuomari.tasapelit}</strong></div>'
            "</section>"
        )
        historia = "".join(
            f"<li><span>{escape(eka)} vastaan {escape(toka)}</span>"
            f"<strong>{escape(tulos)}</strong></li>"
            for eka, toka, tulos in reversed(peli.kierrokset)
        )
        historia = f"<ul>{historia}</ul>" if historia else ""
        if peli.voittaja is None:
            odottaa = peli.ekan_siirto is not None
            vuoron_ohje = (
                "Pelaaja 2, valitse siirtosi."
                if odottaa
                else "Pelaaja 1, valitse siirtosi."
                if peli.pelimuoto == "pelaajat"
                else "Valitse siirtosi."
            )
            ohjaimet = (
                f'<p class="turn">{vuoron_ohje}</p>'
                + _siirtopainikkeet()
                + '<form method="post" action="/reset">'
                '<button class="secondary">Valitse toinen pelimuoto</button>'
                "</form>"
            )
            voitto = ""
        else:
            ohjaimet = (
                '<form method="post" action="/reset">'
                '<button class="secondary">Pelaa uudelleen</button>'
                "</form>"
            )
            voittoteksti = (
                f"Sinä voitit pelin: {VOITTOEHTO}."
                if peli.voittaja == "Sinä"
                else f"{peli.voittaja} voitti pelin: {VOITTOEHTO}."
            )
            voitto = (
                '<section id="victory-screen" class="victory" role="status">'
                "<h2>Voitto!</h2>"
                f"<p>{escape(voittoteksti)}</p>"
                "</section>"
            )

    viimeisimmat = f'<section class="history"><h2>Viimeisimmät kierrokset</h2>{historia}</section>' if historia else ""
    valittu_pelimuoto = (
        f"<p class=\"mode-label\">{escape(PELIMUODOT[peli.pelimuoto])}</p>"
        if peli.pelimuoto is not None
        else ""
    )
    return f"""<!doctype html>
<html lang="fi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Kivi, paperi, sakset</title>
  <style>
    :root {{ font-family: system-ui, sans-serif; color: #172033; background: #edf2f8; }}
    body {{ margin: 0; padding: 2rem 1rem; }}
    main {{ max-width: 680px; margin: 0 auto; padding: 2rem; background: white; border-radius: 1rem; box-shadow: 0 12px 35px #182b451a; }}
    h1 {{ margin: 0; color: #173b6c; }}
    .intro, .turn {{ color: #506078; }}
    .notice {{ min-height: 1.5em; padding: .8rem 1rem; background: #f0f5fb; border-radius: .6rem; }}
    button {{ padding: .8rem 1rem; border: 0; border-radius: .55rem; background: #2463a6; color: white; font: inherit; font-weight: 650; cursor: pointer; }}
    button:hover {{ background: #174b84; }}
    button:focus-visible {{ outline: 3px solid #f0a000; outline-offset: 3px; }}
    .modes, .moves {{ display: flex; flex-wrap: wrap; gap: .7rem; margin: 1rem 0; }}
    .secondary {{ background: #e8edf3; color: #24364d; font-weight: 500; }}
    .secondary:hover {{ background: #d7e0eb; }}
    .mode-label {{ color: #506078; font-weight: 650; }}
    .score {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: .7rem; margin: 1.5rem 0; }}
    .score div {{ display: grid; gap: .3rem; padding: .8rem; text-align: center; background: #f5f7fa; border-radius: .6rem; }}
    .score span {{ color: #506078; font-size: .9rem; }}
    .score strong {{ font-size: 1.5rem; }}
    .victory {{ margin: 1.5rem 0; padding: 1rem; text-align: center; color: #15533d; background: #e7f6ec; border: 2px solid #5cb77b; border-radius: .7rem; }}
    .victory h2 {{ margin: 0; }}
    .history ul {{ display: grid; gap: .5rem; padding: 0; list-style: none; }}
    .history li {{ display: flex; justify-content: space-between; gap: 1rem; padding: .65rem .8rem; background: #f5f7fa; border-radius: .5rem; }}
    .history li strong {{ text-align: right; }}
    @media (max-width: 520px) {{ main {{ padding: 1.25rem; }} .score {{ gap: .4rem; }} .score div {{ padding: .6rem .3rem; }} }}
  </style>
</head>
<body>
  <main>
    <h1>Kivi, paperi, sakset</h1>
    <p class="intro">Pelaa tietokonetta vastaan tai haasta toinen pelaaja. Siirrot ovat k, p ja s.</p>
    {valittu_pelimuoto}
    <p class="notice" aria-live="polite">{escape(peli.viesti)}</p>
    {tulostaulu}
    {voitto}
    {ohjaimet}
    {viimeisimmat}
  </main>
</body>
</html>"""


class KPSHandler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        if self.path != "/":
            self.send_error(404)
            return

        sivu = _sivu(PELI)
        body = sivu.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self) -> None:
        length = self.headers.get("Content-Length", "0")
        try:
            body_length = int(length)
        except ValueError:
            self.send_error(400, "Invalid content length")
            return

        if body_length < 0 or body_length > 4096:
            self.send_error(400, "Invalid form size")
            return

        try:
            form = parse_qs(
                self.rfile.read(body_length).decode("utf-8"),
                max_num_fields=10,
            )
        except (UnicodeDecodeError, ValueError):
            self.send_error(400, "Invalid form data")
            return

        if self.path == "/start":
            pelimuoto = form.get("mode", [""])[0]
            if pelimuoto not in PELIMUODOT:
                self.send_error(400, "Invalid game mode")
                return
            PELI.aloita(pelimuoto)
        elif self.path == "/move":
            siirto = form.get("move", [""])[0]
            try:
                PELI.pelaa_siirto(siirto)
            except ValueError as virhe:
                self.send_error(400, str(virhe))
                return
        elif self.path == "/reset":
            PELI.nollaa()
        else:
            self.send_error(404)
            return

        self.send_response(303)
        self.send_header("Location", "/")
        self.send_header("Content-Length", "0")
        self.end_headers()


PELI = Peli()


def main() -> None:
    server = HTTPServer(("127.0.0.1", 8000), KPSHandler)
    print("Avaa peli selaimessa: http://127.0.0.1:8000", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nPalvelin suljetaan.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
