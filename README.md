# SmarThuis Remote

**Net uitgepakt?** Sluit je remote aan op stroom en tik op **Beginnen**. De software staat er al op. Je hebt een werkende Home Assistant met Marketplace nodig. HACS is niet nodig.

**[Begin hier · Stap voor stap naar je eerste lamp](START.md)**

[Handleiding om te printen (A4)](docs/SmarThuis-Handleiding.pdf) · [Startkaart (10 × 15 cm)](docs/SmarThuis-Startkaart.pdf) · [Een bestaande remote bijwerken](#updates-zoeken-en-installeren)

Lokale Home Assistant-integratie voor de SmarThuis Remote M3 Slim op de Guition JC4827W543C. Kies per afstandsbediening maximaal acht kamers met elk acht apparaten. Tik op een lampicoon om te schakelen of op de tegel om helderheid en kleur in te stellen. Rolluiken ondersteunen openen, stoppen, sluiten en positie voor zover het apparaat dat toelaat.

**Testversie 1.0.0-rc.5** · Getest in Home Assistant Core 2026.12.4 met een gesimuleerde remote. De wifi-update van RC1 naar RC2 is ook op een Guition JC4827W543C uitgevoerd en bevestigd in Home Assistant. De nieuwe aanraakbediening moet nog in de praktijk worden getest. Dit is een aangepaste integratie van SmarThuis.

## Nieuw in RC5

Bij een tik op het lampicoon verandert de tegel meteen. Drie puntjes geven aan dat de remote nog wacht op Home Assistant. Pas na twee opeenvolgende meldingen van de gekozen stand verdwijnt die indicatie. Komt er binnen tien seconden na het versturen geen bevestiging, dan toont de remote weer de laatst gemelde stand. Een onbereikbare lamp wordt als offline weergegeven. Ook een snelle tweede tik kan de eerste opdracht terugdraaien.

## Nieuw in RC4

- De eerste start begeleidt je bij het verbinden met wifi. Scan met de camera van je telefoon of kies **Geen scan?**. De remote toont vervolgens de uitleg voor Home Assistant.
- De koppelcode verschijnt als je **Toon mijn code** kiest. Bij automatische ontdekking hoef je alleen de zes cijfers in te vullen.
- Bij een nieuwe koppeling kun je kamers met zichtbare lampen automatisch overnemen. Je kunt dit uitvinken. Voeg andere apparaten zelf toe via **Configureer**.
- Na een gewone update blijven de bestaande koppeling en kamers behouden. Het welkomstscherm verschijnt alleen op een nog niet ingestelde remote.

## Nieuw in RC3

[Zoek en installeer de update](#updates-zoeken-en-installeren). Werk eerst de integratie bij en daarna het scherm. RC3 is met gesimuleerde thermostaten en een gesimuleerde wifi-update getest. Praktijktests op de Guition volgen nog.

**Soepeler bedienen.** De remote bewaart de achtergrond en lange lijsten in het schermgeheugen. Tijdens het schuiven worden alleen de betreffende beeldstroken verstuurd. Na een veeg rolt de lijst kort door. Tik om hem stil te zetten.

### Verwarming toevoegen

1. Open **SmarThuis Remote → Configureer**, selecteer je kamer en kies **Verzend**. Voeg onder **Zichtbare apparaten** de thermostaat (`climate`) toe en sla op.
2. De tegel toont de gemeten en ingestelde temperatuur in °C. Het icoon kleurt alleen oranje wanneer de thermostaat actieve verwarming meldt. Een ontbrekende meting verschijnt als twee streepjes.
3. Tik op de tegel. Sleep de regelaar, gebruik **− / +** of kies **Comfort**, **Eco** of **Nacht**. Dit zijn temperatuurkeuzes. Standaard zijn ze 20, 17 en 15 °C. Als er gelijknamige helpers volgens het patroon `input_number.vv_<zone>_comfort`, `_standby` en `_nacht` bestaan, leest de integratie daar de waarden uit.
4. Kies **1 uur**, **2 uur**, **4 uur** of **Vast** en tik op **Toepassen**. De standaardkeuze is één uur. Bij **Vast** loopt geen hersteltimer. **Terug** sluit zonder wijzigingen.

Home Assistant bewaart de timer, ook als de remote slaapt. Na afloop herstelt de integratie het vorige programma of de vorige handmatige temperatuur. Een tussentijdse wijziging van de stand of doeltemperatuur krijgt voorrang. Als Home Assistant of de thermostaat offline is, kan het herstel pas later plaatsvinden. Houd de integratie actief tot de timer is afgelopen.

Geschikt voor actieve thermostaten met één instelbare doeltemperatuur in °C. De regelaar blijft binnen 8–28 °C en de grenzen van het apparaat. De stap is 0,5 °C of een grotere ondersteunde stap. Een uitgeschakelde thermostaat wordt niet automatisch ingeschakeld.

## Nieuw in RC2

- Sleep de schuifregelaar voor helderheid of rolluikpositie. Het percentage volgt je vinger. Bij loslaten stuurt de remote de eindwaarde.
- Veeg omhoog of omlaag door één doorlopend overzicht per kamer. Ook de kamerlijst scrolt. De limiet blijft acht kamers met elk acht apparaten.
- Tik op het lampicoon voor directe visuele feedback. De tegel toont tijdelijk de gekozen stand en neemt daarna de gemelde stand van Home Assistant over. Tik op de rest van de tegel voor de instellingen.
- De integratie vraagt elke halve seconde om opdrachten in plaats van elke seconde. De werkelijke reactietijd hangt ook af van wifi en de lamp.

[Bekijk hoe je updates zoekt en installeert](#updates-zoeken-en-installeren).

## Installatie via Home Assistant Marketplace

Gebruik Home Assistant 2026.12 of nieuwer. Maak eerst een back-up. De ingebouwde Marketplace ondersteunt deze integratie rechtstreeks.

1. Open **Instellingen → Marketplace → Via link toevoegen**. Koppel GitHub als Home Assistant daarom vraagt.
2. Plak `https://github.com/SmarThuis-EU/smarthuis-remote` en kies **Toevoegen**. Kies bij een vraag over het type **Integratie**.
3. Open **SmarThuis Remote**, kies **Installeren** en herstart Home Assistant als daarom wordt gevraagd.
4. Open **Instellingen → Apparaten & diensten**. Kies de ontdekte remote of klik op **Integratie toevoegen → SmarThuis Remote**.
5. Tik op **Toon mijn code** en vul de zes cijfers in. Alleen bij handmatige toevoeging is ook het adres nodig. Laat het vinkje staan voor automatische kamerindeling met lampen.
6. Open **Instellingen → Apparaten & diensten → SmarThuis Remote**. Klik op het tandwiel **Configureer** naast de gewenste remote.

## Kamers en apparaten instellen

**1. Open je remote.** Heb je het optionele dashboard **SmarThuis Remote** in de zijbalk? Kies **Kamers en apparaten instellen** en klik daarna op het tandwiel **Configureer**. Zonder dashboard volg je stap 6 hierboven. Het dashboard op de afbeelding is apart ingericht en wordt niet automatisch meegeleverd.

<img src="docs/dashboard.jpg" width="380" alt="Dashboard met verbindingsstatus, wifi, firmware en de knop Kamers en apparaten instellen">

**2. Kies een kamer.** Selecteer in **Schermen beheren** een bestaande kamer om die te wijzigen of kies **+ Nieuwe kamer**. Klik op **Verzend**.

<img src="docs/kamers.jpg" width="460" alt="Schermen beheren met Woonkamer en de optie Nieuwe kamer">

**3. Bepaal wat je ziet.** Vul de kamernaam in, kies bij **Zichtbare apparaten** maximaal acht apparaten en stel de volgorde van de kamer in. Haal een apparaat uit de lijst om het op de remote te verbergen. Klik op **Verzend** om op te slaan. De verbonden remote haalt de wijzigingen via wifi op.

<img src="docs/instellen.jpg" width="460" alt="Kamer instellen met velden voor naam, zichtbare apparaten en volgorde">

## Updates zoeken en installeren

De **integratie** draait in Home Assistant. Die bevat het firmwarebestand voor het **touchscreen**. Werk ze in deze volgorde bij. Bij een gewone update hoef je niet opnieuw te koppelen.

![Voorbeeld van de knoppen in Marketplace, op de remote en in Home Assistant](docs/update.svg)

### 1. Zoek de update in Home Assistant

1. Open **Instellingen → Systeem → Updates** en kies **Zoek naar updates**. Staat er al een lijst met updates bovenaan **Instellingen**? Dan kun je die ook openen.
2. Zoek **SmarThuis Remote**. Ontbreekt de update? Open **Instellingen → Marketplace**, zoek **SmarThuis Remote** en open de integratie. Kies rechtsboven **⋮ → Informatie vernieuwen**. Wacht even en herlaad de pagina.
3. Bij **Update beschikbaar** kies je **Update → Bijwerken**. Wacht tot de geïnstalleerde versie overeenkomt met de nieuwste versie.
4. Vraagt Marketplace om een herstart? Kies **Home Assistant herstarten → Herstart Home Assistant → Herstart** op een moment dat je automatiseringen kort mogen stoppen. Wacht tot Home Assistant en de remote weer verbonden zijn.

> Marketplace kan een korte GitHub-code tonen, bijvoorbeeld `a66e2d8` voor de eerste RC2-publicatie. Deze code verandert ook bij wijzigingen in de handleiding. Alleen een hogere firmwareversie op de apparaatpagina vraagt om een update van het scherm.

### 2. Werk de remote bij via wifi

1. Open **Instellingen → Apparaten & diensten → SmarThuis Remote** en selecteer je apparaat. Heb je het voorbeeld-dashboard? Kies dan **SmarThuis Remote → Apparaat en firmware** in de zijbalk.
2. Open **Configuratie → Firmware**. Vergelijk **Geïnstalleerde versie** en **Nieuwste versie**. Zijn die gelijk en staat er **Up-to-date**? Dan ben je klaar.
3. Bij **Update beschikbaar** sluit je de remote aan op een stabiele USB-voeding. Een oplader is voldoende. De firmware gaat via wifi.
4. Tik op het touchscreen rechtsboven op **☰ → Update toestaan**. Laat het venster **Firmware-update** open. Wacht twee seconden en klik binnen vijf minuten in Home Assistant op **Bijwerken**. De tekst op het touchscreen noemt deze actie **Installeren**.
5. Laat de voeding aangesloten terwijl de remote opnieuw opstart. Controleer daarna in **Firmware** of er **Up-to-date** staat en beide versies gelijk zijn. Bij de update van RC1 naar RC2 zie je dan tweemaal `1.0.0-rc.2`.

### Geen update zichtbaar?

- **Firmware is niet beschikbaar** — Wacht tot Home Assistant klaar is met opstarten. Controleer bij het apparaat onder **Diagnose** of **Verbinding** op **Verbonden** staat.
- **De remote toont nog de oude versie als nieuwste** — Controleer eerst of de integratie in Marketplace is bijgewerkt en Home Assistant daarna is herstart. De remote vergelijkt de firmware met het bestand in de geladen integratie.
- **Toestemming verlopen** — Controleer eerst of de update nog loopt of al klaar is. Als de oude versie actief is en de update is afgewezen, kies dan opnieuw **Update toestaan** en daarna **Bijwerken**.

## Eerste installatie van het touchscreen

De software op een voorgeïnstalleerde remote is klaar voor gebruik. Volg de [startgids](START.md). Alleen een losse, nog niet geprogrammeerde printplaat heeft het USB-installatiepakket van SmarThuis nodig.

Het bestand firmware.bin is alleen de OTA-toepassing voor de JC4827W543C met SmarThuis OTA-partities. Gebruik dit bestand nooit als volledige USB-installatie. Versie 0.1.0 vereist eenmalig een nieuwe USB-installatie.

## Privénetwerk en ondersteuning

Gebruik alleen een vertrouwd, afgeschermd netwerk. De koppeling gebruikt HTTP zonder TLS. Tijdens het koppelen gaan code en sleutel onversleuteld over het netwerk. De synchronisatie gebruikt HMAC-SHA256. Namen en statussen zijn leesbaar voor wie netwerkverkeer kan inzien. Stel geen poorten open naar internet. De bediening kan vertraging hebben. Gebruik bij gevaar de fysieke stopknop van het rolluik.

Meld problemen via [GitHub Issues](https://github.com/SmarThuis-EU/smarthuis-remote/issues) met de firmwareversie en Home Assistant-versie. Deel geen pincodes, sleutels, back-ups of wifi-gegevens. Zie de map licenties voor de licentieteksten van meegeleverde componenten.

