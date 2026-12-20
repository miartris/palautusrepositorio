from web_ui import PELIMUODOT, Peli, _sivu


class KpsRobotLibrary:
    def __init__(self) -> None:
        self.peli: Peli | None = None

    def start_game(self, pelimuoto: str) -> None:
        if pelimuoto not in PELIMUODOT:
            raise ValueError(f"Tuntematon pelimuoto: {pelimuoto}")
        self.peli = Peli()
        self.peli.aloita(pelimuoto)

    def win_five_rounds(self, voittaja: str) -> None:
        peli = self._get_game()

        if peli.pelimuoto == "pelaajat":
            if voittaja == "eka":
                siirrot = ("k", "s")
            elif voittaja == "toka":
                siirrot = ("s", "k")
            else:
                raise ValueError("Pelaajapelissä voittaja on 'eka' tai 'toka'.")

            for _ in range(5):
                peli.pelaa_siirto(siirrot[0])
                peli.pelaa_siirto(siirrot[1])
            return

        if voittaja not in ("pelaaja", "tekoaly"):
            raise ValueError("Tekoälypelissä voittaja on 'pelaaja' tai 'tekoaly'.")

        for kierros in range(5):
            if peli.pelimuoto == "tekoaly":
                tekoalyn_siirto = ("p", "s", "k")[kierros % 3]
            else:
                if peli.tekoaly is None:
                    raise RuntimeError("Tekoälyä ei ole alustettu.")
                tekoalyn_siirto = peli.tekoaly.anna_siirto()

            voittavat_siirrot = {"k": "p", "p": "s", "s": "k"}
            haviaavat_siirrot = {"k": "s", "p": "k", "s": "p"}
            siirto = (
                voittavat_siirrot[tekoalyn_siirto]
                if voittaja == "pelaaja"
                else haviaavat_siirrot[tekoalyn_siirto]
            )
            peli.pelaa_siirto(siirto)

    def attempt_move_after_victory(self) -> str:
        peli = self._get_game()
        peli.pelaa_siirto("k")
        return _sivu(peli)

    def get_score(self, pelaaja: str) -> int:
        peli = self._get_game()
        if pelaaja == "eka":
            return peli.tuomari.ekan_pisteet
        if pelaaja == "toka":
            return peli.tuomari.tokan_pisteet
        raise ValueError("Pelaajan tulee olla 'eka' tai 'toka'.")

    def _get_game(self) -> Peli:
        if self.peli is None:
            raise RuntimeError("Aloita peli ennen kierrosten pelaamista.")
        return self.peli
