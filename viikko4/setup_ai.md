# Viikon 4 tekoälytehtävä

Testeihin toisteisuutta toi pankin, viitegeneraattorin ja tiettyjen tuotteiden initialisointi joka ei muuttunut testien välillä. Agentti
eriytti toisteisuuden setup-funktioon, mutta piti testit muuten ennallaan. Assert-kutsut säilyivät samana minä ne olivat ennen
refaktorointia. Testit menivät muutoksen jälkeen yhä läpi. Koodi on helppolukuisempaa, sillä suuri toiston määrä hankaloitti jokaisen
yksittäisen testin uniikin ja olennaisen logiikan hahmottamista muun koodin seasta.

Agentti (Copilot, kutsui GPT Luna 6-mallia) suoriutui tehtävästä ensimmäisellä promptilla. Koodia ei tarvinnut jälkikäteen muokata,
vaan agentin tekemät muutokset kelpasivat sellaisenaan. Kokemus agentin kanssa työskentelystä oli kivuton ja helppo. 
Prompti: ```I would like to centralize all of the repetitive code in kauppa_test.py to a setup function that is executed before every individual test. The functionality of the tests shouldn't change```