import re
from http.server import HTTPServer
from threading import Thread
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from tekoaly import Tekoaly
from tekoaly_parannettu import TekoalyParannettu
from web_ui import PELIMUODOT, KPSHandler


class KpsRobotLibrary:
    ROBOT_LIBRARY_SCOPE = "SUITE"

    def __init__(self) -> None:
        self.server: HTTPServer | None = None
        self.server_thread: Thread | None = None
        self.base_url: str | None = None
        self.pelimuoto: str | None = None
        self.ai_kopiotesti: Tekoaly | TekoalyParannettu | None = None
        self.ai_kierros = 0

    def start_local_server(self) -> None:
        if self.server is not None:
            raise RuntimeError("Testipalvelin on jo käynnissä.")

        self.server = HTTPServer(("127.0.0.1", 0), KPSHandler)
        self.server_thread = Thread(target=self.server.serve_forever, daemon=True)
        self.server_thread.start()
        self.base_url = f"http://127.0.0.1:{self.server.server_port}"

    def stop_local_server(self) -> None:
        if self.server is None or self.server_thread is None:
            return

        self.server.shutdown()
        self.server.server_close()
        self.server_thread.join()
        self.server = None
        self.server_thread = None
        self.base_url = None

    def start_game(self, pelimuoto: str) -> None:
        if pelimuoto not in PELIMUODOT:
            raise ValueError(f"Tuntematon pelimuoto: {pelimuoto}")

        self.pelimuoto = pelimuoto
        self.ai_kierros = 0
        if pelimuoto == "tekoaly":
            self.ai_kopiotesti = Tekoaly()
        elif pelimuoto == "parempi":
            self.ai_kopiotesti = TekoalyParannettu(10)
        else:
            self.ai_kopiotesti = None

        self._post("/start", {"mode": pelimuoto})

    def play_rounds(self, voittaja: str, kierroksia: int) -> None:
        for _ in range(kierroksia):
            self.play_round(voittaja)

    def play_round(self, voittaja: str) -> None:
        if self.pelimuoto == "pelaajat":
            if voittaja == "eka":
                siirrot = ("k", "s")
            elif voittaja == "toka":
                siirrot = ("s", "k")
            else:
                raise ValueError("Pelaajapelissä voittaja on 'eka' tai 'toka'.")

            self._post("/move", {"move": siirrot[0]})
            self._post("/move", {"move": siirrot[1]})
            return

        if self.pelimuoto not in ("tekoaly", "parempi"):
            raise RuntimeError("Aloita peli ennen kierrosten pelaamista.")
        if voittaja not in ("pelaaja", "tekoaly"):
            raise ValueError("Tekoälypelissä voittaja on 'pelaaja' tai 'tekoaly'.")
        if self.ai_kopiotesti is None:
            raise RuntimeError("Testitekoälyä ei ole alustettu.")

        tekoalyn_siirto = self.ai_kopiotesti.anna_siirto()
        voittavat_siirrot = {"k": "p", "p": "s", "s": "k"}
        haviaavat_siirrot = {"k": "s", "p": "k", "s": "p"}
        siirto = (
            voittavat_siirrot[tekoalyn_siirto]
            if voittaja == "pelaaja"
            else haviaavat_siirrot[tekoalyn_siirto]
        )
        self._post("/move", {"move": siirto})

        if self.pelimuoto == "parempi":
            self.ai_kopiotesti.aseta_siirto(siirto)

    def attempt_move_after_victory(self) -> str:
        return self._post("/move", {"move": "k"})

    def get_game_page(self) -> str:
        return self._get("/")

    def get_score(self, pelaaja: str) -> int:
        if self.pelimuoto == "pelaajat":
            nimet = {"eka": "Pelaaja 1", "toka": "Pelaaja 2"}
        else:
            nimet = {"eka": "Sinä", "toka": "Tietokone"}
        if pelaaja not in nimet:
            raise ValueError("Pelaajan tulee olla 'eka' tai 'toka'.")

        page = self._get("/")
        score = re.search(
            rf"<div><span>{re.escape(nimet[pelaaja])}</span><strong>(\d+)</strong></div>",
            page,
        )
        if score is None:
            raise AssertionError(f"Pisteitä ei löytynyt pelaajalle {pelaaja}.")
        return int(score.group(1))

    def _post(self, path: str, values: dict[str, str]) -> str:
        request = Request(
            self._url(path),
            data=urlencode(values).encode("utf-8"),
            method="POST",
        )
        with urlopen(request, timeout=5) as response:
            return response.read().decode("utf-8")

    def _get(self, path: str) -> str:
        with urlopen(self._url(path), timeout=5) as response:
            return response.read().decode("utf-8")

    def _url(self, path: str) -> str:
        if self.base_url is None:
            raise RuntimeError("Testipalvelinta ei ole käynnistetty.")
        return f"{self.base_url}{path}"
