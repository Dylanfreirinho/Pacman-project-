Dit project is gemaakt met twee andere studenten, vermeld in dit document, Mijn gedeelte dat ik heb gedaan, is de multiplayer functie met de controllers en de MQTT API backend voor de berichten


# Werkplaats 6 - Pacman
Gemaakt door; Ishan, Dylan & Hamza

Om te beginnen is het belangrijk dat u bepaalde software moet downloaden om de game optimaal te kunnen spelen. Denk hierbij aan python, pygame, MQTT (Mosquitto). Hierbij staan alle links die u kunt downloaden zodat u goed voorbereid bent!

- Python
  - https://www.python.org/downloads/
- Pygame
  - https://www.pygame.org/download.shtml
- MQTT (Mosquitto)
  - https://mosquitto.org/download/
- MQTT Explorer 
  - http://mqtt-explorer.com

Als u Mosquitto heeft gedownload op uw laptop, ga dan naar de opdrachtprompt of iets vergelijkbaars als u een mac of een linux device bezit. In de terminal voert u dit als eerst in: ''cd C:\Program Files\mosquitto'' want hierin zit de executable voor de broker. Type vervolgens daarna: ''.\mosquitto.exe -v" om de broker aan de praat te krijgen (windows). Er moet dan staan dat de broker is gestart. 



Wanneer u deze software allemaal heeft gedownload bent u klaar van start. Open de map 'game_screen'. Daar ziet u allerlei verschillen mappen & bestanden. Wanneer u onderaan de map kijkt, ziet u 'main.py' staan. Dubbelklik op deze bestand en u ziet dan dat u het bestand heeft geopend.

Afhankelijk van uw IDE zijn er verschillende manieren om het bestand (main.py) te runnen. In de meeste gevallen ziet u rechtbovenin een knop staan waarop 'run' moet staan. Ook afhankelijk van de taal van uw IDE kan het ook zijn dat er 'starten' staat. Mocht dit het geval zijn, kunt u op uw gemak de game starten. U kunt nu genieten van de Pacman game. De controls zijn heel simpel, rechtsonder uw toetsenbord vind u een 4 delige pijltjes combinatie. Met deze knoppen kunt u uw Pacman beweging geven.

Op het moment dat u met 2 of meerdere spelers wilt spelen, moet u een kleine aanpassing verrichten in de code. In het bestand 'main.py' ziet u op lijn 207 'num_of_players = 1' staan. Dit betekent dat u het spel in uw eentje wilt spelen. Wanneer u met een ander persoon wilt spelen, past u de cijfer aan van 1 naar 2 of naar keuze. De andere spelers zijn verplicht, voordat de game is gestart, een controller te hebben aangesloten aan het desbetreffende device. Als u dat heeft gedaan, ziet u in het spel een andere Pacman character verschijnen en deze is ook te bewegen door de controller.

Het doel van het spel is om alleen of tegen je tegenstander(s) zo snel mogelijk punten te sparen. Elke Pacman start met 3 levens. Wie als eerst de meeste punten heeft gespaard, wint het spel. Het spel sluit dan automatisch af. 

Bij een twijfel geval of onduidelijk heden, hebben 1 van de developers een tutorial video gemaakt. Wij hopen dat het u meer ondersteuning geeft.  
https://youtu.be/Ykyg_HDv8QY