# SmarThuis Remote

Lokale Home Assistant-integratie voor de SmarThuis Remote M3 Slim op de Guition JC4827W543C. Kies per afstandsbediening maximaal acht kamers met elk acht apparaten. Tik op een lampicoon om te schakelen of op de tegel om helderheid en kleur in te stellen. Rolluiken ondersteunen openen, stoppen, sluiten en positie voor zover het apparaat dat toelaat.

**Testversie 1.0.0-rc.2** · Getest in Home Assistant Core 2026.12.4 met een gesimuleerde remote. De fysieke bediening en firmware-update op een echte Guition zijn nog niet gevalideerd. Dit is een aangepaste integratie van SmarThuis.

## Nieuw in RC2

- Sleep de schuifregelaar voor helderheid of rolluikpositie. Het percentage volgt je vinger. Bij loslaten stuurt de remote de eindwaarde.
- Veeg omhoog of omlaag door één doorlopend overzicht per kamer. Ook de kamerlijst scrolt. De limiet blijft acht kamers met elk acht apparaten.
- Tik op het lampicoon voor directe visuele feedback. De tegel toont tijdelijk de gekozen stand en neemt daarna de gemelde stand van Home Assistant over. Tik op de rest van de tegel voor de instellingen.
- De integratie vraagt elke halve seconde om opdrachten in plaats van elke seconde. De werkelijke reactietijd hangt ook af van wifi en de lamp.

Werk eerst de integratie bij en volg daarna [Touchscreen en updates](#touchscreen-en-updates).

## Installatie via Home Assistant Marketplace

Gebruik Home Assistant 2026.12 of nieuwer. Maak eerst een back-up. De ingebouwde Marketplace ondersteunt deze integratie rechtstreeks.

1. Open **Instellingen → Marketplace → Via link toevoegen**. Koppel GitHub als Home Assistant daarom vraagt.
2. Plak `https://github.com/SmarThuis-EU/smarthuis-remote` en kies **Toevoegen**. Kies bij een vraag over het type **Integratie**.
3. Open **SmarThuis Remote**, kies **Installeren** en herstart Home Assistant als daarom wordt gevraagd.
4. Open **Instellingen → Apparaten & diensten**. Kies de ontdekte remote of klik op **Integratie toevoegen → SmarThuis Remote**.
5. Gebruik het lokale IPv4-adres of de unieke .local-naam van de remote en de zescijferige code. De code verloopt na vijf minuten. Je hebt geen Home Assistant-token nodig.
6. Open **Instellingen → Apparaten & diensten → SmarThuis Remote**. Klik op het tandwiel **Configureer** naast de gewenste remote.

## Kamers en apparaten instellen

**1. Open je remote.** Heb je het optionele dashboard **SmarThuis Remote** in de zijbalk? Kies **Kamers en apparaten instellen** en klik daarna op het tandwiel **Configureer**. Zonder dashboard volg je stap 6 hierboven. Het dashboard op de afbeelding is apart ingericht en wordt niet automatisch meegeleverd.

<img src="docs/dashboard.jpg" width="380" alt="Dashboard met verbindingsstatus, wifi, firmware en de knop Kamers en apparaten instellen">

**2. Kies een kamer.** Selecteer in **Schermen beheren** een bestaande kamer om die te wijzigen of kies **+ Nieuwe kamer**. Klik op **Verzend**.

<img src="docs/kamers.jpg" width="460" alt="Schermen beheren met Woonkamer en de optie Nieuwe kamer">

**3. Bepaal wat je ziet.** Vul de kamernaam in, kies bij **Zichtbare apparaten** maximaal acht apparaten en stel de volgorde van de kamer in. Haal een apparaat uit de lijst om het op de remote te verbergen. Klik op **Verzend** om op te slaan. De verbonden remote haalt de wijzigingen via wifi op.

<img src="docs/instellen.jpg" width="460" alt="Kamer instellen met velden voor naam, zichtbare apparaten en volgorde">

## Touchscreen en updates

Een nieuw scherm heeft eenmalig het volledige USB-installatiepakket van SmarThuis nodig. Scan na installatie de wifi-QR op het scherm en open http://192.168.4.1 via het tijdelijke netwerk om je 2,4GHz-wifi op te slaan. Verbind daarna je telefoon weer met je thuisnetwerk.

Het bestand firmware.bin is alleen de OTA-toepassing voor de JC4827W543C met SmarThuis OTA-partities. Gebruik dit bestand nooit als volledige USB-installatie. Versie 0.1.0 vereist eenmalig een nieuwe USB-installatie.

Werk bij een nieuwe versie eerst de integratie bij via Marketplace en herstart Home Assistant. Controleer bij het apparaat of er een nieuwere firmware is. Sluit de remote aan op stabiele USB-voeding. Tik op het scherm op **Menu → Update toestaan**, wacht twee seconden en kies binnen vijf minuten **Firmware → Installeren** in Home Assistant. Laat de voeding aangesloten tot de nieuwe versie zichtbaar is.

## Privénetwerk en ondersteuning

Gebruik alleen een vertrouwd, afgeschermd netwerk. De koppeling gebruikt HTTP zonder TLS. Tijdens het koppelen gaan code en sleutel onversleuteld over het netwerk. De synchronisatie gebruikt HMAC-SHA256. Namen en statussen zijn leesbaar voor wie netwerkverkeer kan inzien. Stel geen poorten open naar internet. De bediening kan vertraging hebben. Gebruik bij gevaar de fysieke stopknop van het rolluik.

Meld problemen via [GitHub Issues](https://github.com/SmarThuis-EU/smarthuis-remote/issues) met de firmwareversie en Home Assistant-versie. Deel geen pincodes, sleutels, back-ups of wifi-gegevens. Zie de map licenties voor de licentieteksten van meegeleverde componenten.
