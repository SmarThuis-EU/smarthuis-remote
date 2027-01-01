# Je eerste lamp bedienen met de SmarThuis Remote

**Je remote komt klaar voor gebruik uit de doos.** Sluit hem aan op stroom. Je hoeft geen software op de remote te zetten. De kabel is alleen voor stroom. Voor deze uitleg gebruiken we de SmarThuis Remote met startscherm **Welkom!** vanaf versie 1.0.0-rc.4.

[Startkaart voor in de doos (pdf)](docs/SmarThuis-Startkaart.pdf) · [Hulp als het niet lukt](#hulp-als-het-niet-lukt) · [Later een update installeren](README.md#updates-zoeken-en-installeren)

## Leg dit even klaar

- Je telefoon met camera en de naam en het wachtwoord van je eigen wifi.
- Een werkende Home Assistant in huis. Dat is het systeem waarmee je bijvoorbeeld lampen bedient. Probeer op je telefoon alvast een lamp aan en uit te zetten in Home Assistant.
- Iemand die Home Assistant mag beheren. Heb je het systeem zelf geïnstalleerd? Dan ben jij dat meestal. Heeft iemand anders dat gedaan? Vraag die persoon om bij stap 4 te helpen.

Je hebt **geen HACS** nodig. We gebruiken de ingebouwde Marketplace van Home Assistant. Voor de eerste installatie via onze link vraagt Home Assistant om een GitHub-account. Gebruik bij voorkeur Home Assistant 2026.12 of nieuwer. Internet is nodig voor de installatie. De bediening daarna loopt via je thuisnetwerk.

> **Al een tweede remote gekocht?** Stel eerst de wifi van het nieuwe scherm in. Staat de SmarThuis-integratie al in Home Assistant? Ga daarna meteen naar [stap 5](#stap-5--koppel-de-remote).

## Stap 1 · Verbind je telefoon even met de remote

1. Sluit de remote aan op stroom. Wacht op **Welkom!** en tik op **Beginnen**. De remote zoekt wifi in de buurt.
2. Open de gewone camera van je telefoon. Richt de camera op het vierkant met de zwarte blokjes op het scherm. Je hoeft geen foto te maken.
3. Tik op de melding die verschijnt. Kies **Verbind** of **Verbinding maken** met het netwerk dat begint met **SmarThuis-**.
4. Zegt de telefoon dat er geen internet is? Kies **Verbonden blijven**. De telefoon praat even rechtstreeks met je remote.

**Dit zie je daarna** — Op de remote verschijnt **2 Thuiswifi**. Blijft stap 1 staan terwijl je telefoon al verbonden is? Tik op **Verbonden**.

**Lukt scannen niet?** Tik op **Geen scan?** op de remote. Open op je telefoon **Instellingen → Wifi**. Kies de naam die op de remote staat. Typ het tijdelijke wachtwoord van dat scherm over. Open daarna Safari of Chrome en typ bovenaan `http://192.168.4.1`.

## Stap 2 · Geef de remote je eigen wifi

1. Richt je camera op de **nieuwe** QR-code onder **2 Thuiswifi**. Tik op de melding om de pagina te openen. Je ziet **Kies je eigen wifi**.
2. Tik in het eerste vak. Kies de naam van je eigen wifi thuis of typ die precies over. Gebruik het netwerk waarop Home Assistant bereikbaar is. De remote gebruikt 2,4 GHz. Eén naam voor zowel 2,4 als 5 GHz is prima als 2,4 GHz beschikbaar is.
3. Typ in het tweede vak het **wachtwoord van je eigen wifi**. Dit staat soms op de sticker van je modem. Let op hoofdletters. Het tijdelijke SmarThuis-wachtwoord hoort hier niet.
4. Tik één keer op **Verbind de remote**. Het tijdelijke netwerk verdwijnt. De telefoon kan melden dat de verbinding wegvalt. Kijk nu naar de remote.

**Dit zie je daarna** — **3 Wifi gelukt!** De remote onthoudt de wifi. Zie je **Geen verbinding**? Tik op **Wifi instellen**, scan opnieuw en controleer je wachtwoord. Het formulier accepteert wachtwoorden van 8 tot 63 tekens.

## Stap 3 · Zet je telefoon terug op je thuiswifi

1. Open op de telefoon **Instellingen → Wifi**. Kijk of er een vinkje bij je eigen wifi staat. Tik anders op je eigen netwerk.
2. Scan de code bij **Wifi gelukt!**. Deze opent alleen de uitleg op je remote. Werkt scannen niet? Typ het adres onder deze code in Safari of Chrome.
3. Laat de uitleg open. Je kunt later terug via de tabbladen van je browser. Je hoeft nog geen cijfers te onthouden.

## Stap 4 · Voeg SmarThuis één keer toe aan Home Assistant

Je installeert nu de verbinding tussen Home Assistant en de remote. In Home Assistant heet zo’n verbinding een **integratie**.

1. Open de Home Assistant-app. Tik linksboven op **☰** en dan op **Instellingen**. Open **Marketplace**. Je kunt ook op de gele knop **Open Marketplace** in de uitleg tikken als je thuis het standaardadres gebruikt.
2. Lees de melding over software van anderen. SmarThuis maakt deze integratie. Ga alleen verder als je de maker vertrouwt.
3. Kies rechtsboven **Via link toevoegen**. Als je telefoon om een GitHub-koppeling vraagt, volg je het blok hieronder. Ga daarna hier verder.
4. Kopieer de volgende regel. Op je telefoon houd je de tekst ingedrukt en kies je **Selecteer alles → Kopieer**. Op een computer kun je de kopieerknop bij het vak gebruiken.

```text
https://github.com/SmarThuis-EU/smarthuis-remote
```

5. Ga terug naar Home Assistant. Houd het vak **GitHub-link** ingedrukt en kies **Plak**. Kies **Toevoegen** en zo nodig **Integratie**.
6. Open **SmarThuis Remote** van **SmarThuis-EU** en tik op **Installeren**. Wacht tot Home Assistant klaar is.
7. Verschijnt **Home Assistant herstarten**? Kies een rustig moment. Automatiseringen stoppen even. Kies **Home Assistant herstarten → Herstart Home Assistant → Herstart**. Laat de voeding aangesloten en wacht tot je Home Assistant weer kunt openen. Zie je direct een koppelvenster? Ga verder bij stap 5.

### Vraagt Home Assistant om GitHub?

GitHub is de plek waar SmarThuis de software bewaart. Je maakt deze verbinding eenmalig. Je hoeft geen bestanden te downloaden.

1. Tik in Home Assistant op **Doorgaan**. Laat de pagina met de code open.
2. Open de GitHub-link uit die melding. Controleer of je op **github.com** bent. Meld je aan of kies **Sign up** om een account te maken. Volg zo nodig de bevestiging via je e-mail.
3. Voer op GitHub de code uit **Home Assistant** in. Controleer of de aanvraag bij de koppeling hoort die je zojuist hebt gestart. Bevestig die koppeling.
4. Ga terug naar de Home Assistant-app. De verbinding wordt afgerond. Ga verder met **Via link toevoegen**.

**Let op** — De code voor GitHub komt uit Home Assistant. De zes cijfers op de remote gebruik je pas in de volgende stap. Geef deze codes en je wachtwoorden nooit door aan anderen.

## Stap 5 · Koppel de remote

1. Open **Instellingen → Apparaten & diensten** in Home Assistant. Kijk bij de ontdekte apparaten. Zoek **SmarThuis Remote**.
2. Tik op de remote op **Toon mijn code**. Bovenaan staat het nummer van deze remote. Vergelijk het met de laatste zes tekens van het gevonden apparaat. Zo kies je de juiste als je er meer hebt.
3. Tik in Home Assistant bij dat apparaat op **Toevoegen** of **Configureer**. Als het formulier al open is, kun je daar verder.
4. Vul bij **Koppelcode** de zes grote cijfers van het scherm in. Een nul vooraan hoort erbij. Na vijf minuten kun je op de remote **Nieuwe code** kiezen.
5. Laat **Mijn kamers en lampen automatisch toevoegen** aangevinkt als iedereen die de remote vasthoudt deze lampen mag bedienen. Wil je zelf kiezen welke lampen toegankelijk zijn? Haal het vinkje weg.
6. Tik op **Verzend** en rond de installatie af. Vraagt Home Assistant in welke ruimte de remote ligt? Kies bijvoorbeeld **Woonkamer**. Je kunt daarna ook andere kamers bedienen.

**Geen apparaat gevonden?** Kies **Integratie toevoegen** en zoek **SmarThuis Remote**. Vul bij **Adres van de remote** alleen het nummer met de puntjes onder de code in, zonder http://. Neem daarna de zes cijfers over. Zie je SmarThuis helemaal niet in de zoekresultaten? Controleer stap 4.

## Stap 6 · Probeer een lamp

Tik op een kamer. Tik op het **ronde lampicoon** om de lamp aan of uit te zetten. Tik op de **naam of het vlak ernaast** om te dimmen of de kleur te kiezen als de lamp dat ondersteunt. Beweeg je vinger omhoog om meer apparaten te zien. Tik op **Kamers** om terug te gaan.

Bij de eerste koppeling kiest de remote maximaal acht kamers met elk acht zichtbare lampen op alfabetische volgorde. Alleen lampen met een toegewezen ruimte komen mee. Verborgen en uitgeschakelde entiteiten blijven buiten de selectie. Latere wijzigingen maak je zelf. Bij een update blijft je eigen indeling staan.

### Nog geen kamers of wil je iets veranderen?

1. Open **Instellingen → Apparaten & diensten → SmarThuis Remote**. Tik op het **tandwiel** naast de naam van de remote.
2. Kies een bestaande kamer of **+ Nieuwe kamer**. Tik op **Verzend**.

<img src="docs/kamers.jpg" width="460" alt="Schermen beheren met een bestaande kamer en Nieuwe kamer">

3. Vul bijvoorbeeld **Woonkamer** in. Tik op **Zichtbare apparaten**. Zoek een lamp die je kent en tik erop. Je kunt hier ook zelf een thermostaat, rolluik of schakelaar toevoegen.
4. Kies waar de kamer in de lijst komt en tik op **Verzend**. De remote haalt dit automatisch op. Haal een apparaat uit de lijst om het op de remote te verbergen. Het apparaat blijft in Home Assistant staan.

<img src="docs/instellen.jpg" width="460" alt="Kamernaam, zichtbare apparaten en volgorde in Home Assistant">

## Hulp als het niet lukt

| Wat zie je? | Wat kun je doen? |
| --- | --- |
| De camera reageert niet | Richt de camera recht op de code. Houd de telefoon wat verder weg. Gebruik bij stap 1 anders **Geen scan?**. |
| De pagina met 192.168.4.1 opent niet | Dit adres werkt alleen op het tijdelijke SmarThuis-netwerk. Kijk bij Wifi op je telefoon. Typ het adres inclusief **http://** in de adresbalk van je browser. |
| De uitleg opent niet na Wifi gelukt | Zet je telefoon terug op je eigen wifi. Gebruik het nieuwe adres op het scherm. Of volg stap 4 en 5 hier op papier of in de app. |
| De gele knop opent Home Assistant niet | De knop gebruikt homeassistant.local. Open je eigen Home Assistant-app of je gebruikelijke adres en volg dezelfde menu’s. |
| Geen Marketplace | Vraag de beheerder om de Home Assistant-versie te controleren. Maak een back-up voordat je bijwerkt. Je hoeft voor deze route geen HACS te installeren. |
| Er staat al een andere versie op de remote | De schermen kunnen er anders uitzien. Volg de tekst op je scherm en gebruik na de koppeling de [updatehandleiding](README.md#updates-zoeken-en-installeren). |
| De remote meldt geen verbinding na het koppelen | Controleer of Home Assistant klaar is met opstarten en beide apparaten op hetzelfde thuisnetwerk zitten. Vermijd een gastnetwerk. Wis de koppeling niet als eerste oplossing. |

Gebruik dit product op een vertrouwd thuisnetwerk. De lokale verbinding gebruikt HTTP. Deel geen schermafbeeldingen met codes of netwerkinformatie. Zet geen poorten open op je router.

Nog hulp nodig? Mail **info@smarthuis.nl** met het stapnummer en de tekst die je ziet. Stuur geen wachtwoorden of codes mee.

[Terug naar de productpagina](README.md) · [Uitleg van Home Assistant over Marketplace](https://www.home-assistant.io/integrations/marketplace/)
