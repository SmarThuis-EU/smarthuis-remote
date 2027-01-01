# SmarThuis Remote

Lokale Home Assistant-integratie voor de SmarThuis Remote M3 Slim op de Guition JC4827W543C. Kies per afstandsbediening maximaal acht kamers met elk acht apparaten. Tik op een lampicoon om te schakelen of op de tegel om helderheid en kleur in te stellen. Rolluiken ondersteunen openen, stoppen, sluiten en positie voor zover het apparaat dat toelaat.

**Testversie 1.0.0-rc.1** · Getest in Home Assistant Core 2026.12.4 met een gesimuleerde remote. De fysieke bediening en firmware-update op een echte Guition zijn nog niet gevalideerd. Dit is een aangepaste integratie van SmarThuis.

## Installatie via Home Assistant Marketplace

Gebruik Home Assistant 2026.12 of nieuwer. Maak eerst een back-up. De ingebouwde Marketplace ondersteunt deze integratie rechtstreeks.

1. Open **Instellingen → Marketplace → Via link toevoegen**. Koppel GitHub als Home Assistant daarom vraagt.
2. Plak `https://github.com/SmarThuis-EU/smarthuis-remote` en kies **Toevoegen**. Kies bij een vraag over het type **Integratie**.
3. Open **SmarThuis Remote**, kies **Installeren** en herstart Home Assistant als daarom wordt gevraagd.
4. Open **Instellingen → Apparaten & diensten**. Kies de ontdekte remote of klik op **Integratie toevoegen → SmarThuis Remote**.
5. Gebruik het lokale IPv4-adres of de unieke .local-naam van de remote en de zescijferige code. De code verloopt na vijf minuten. Je hebt geen Home Assistant-token nodig.
6. Kies **Configureren → Nieuwe kamer**, selecteer je apparaten en kies de positie van de kamer. Wijzigingen verschijnen via wifi op het scherm.

## Touchscreen en updates

Een nieuw scherm heeft eenmalig het volledige USB-installatiepakket van SmarThuis nodig. Scan na installatie de wifi-QR op het scherm en open http://192.168.4.1 via het tijdelijke netwerk om je 2,4GHz-wifi op te slaan. Verbind daarna je telefoon weer met je thuisnetwerk.

Het bestand firmware.bin is alleen de OTA-toepassing voor de JC4827W543C met SmarThuis OTA-partities. Gebruik dit bestand nooit als volledige USB-installatie. Versie 0.1.0 vereist eenmalig een nieuwe USB-installatie.

Werk bij een nieuwe versie eerst de integratie bij via Marketplace en herstart Home Assistant. Controleer bij het apparaat of er een nieuwere firmware is. Sluit de remote aan op stabiele USB-voeding. Tik op het scherm op **Menu → Update toestaan**, wacht twee seconden en kies binnen vijf minuten **Firmware → Installeren** in Home Assistant. Laat de voeding aangesloten tot de nieuwe versie zichtbaar is.

## Privénetwerk en ondersteuning

Gebruik alleen een vertrouwd, afgeschermd netwerk. De koppeling gebruikt HTTP zonder TLS. Tijdens het koppelen gaan code en sleutel onversleuteld over het netwerk. De synchronisatie gebruikt HMAC-SHA256. Namen en statussen zijn leesbaar voor wie netwerkverkeer kan inzien. Stel geen poorten open naar internet. De bediening kan vertraging hebben. Gebruik bij gevaar de fysieke stopknop van het rolluik.

Meld problemen via [GitHub Issues](https://github.com/SmarThuis-EU/smarthuis-remote/issues) met de firmwareversie en Home Assistant-versie. Deel geen pincodes, sleutels, back-ups of wifi-gegevens. Zie de map licenties voor de licentieteksten van meegeleverde componenten.
