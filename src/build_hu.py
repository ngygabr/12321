#!/usr/bin/env python3
"""Hungarian version of the game (applied by the language loader).
Only text shown in the lab's flows is translated (menu, game screen, result panel, strategies, How to play, tools).
Hidden parts (online play, profile, bot workshop) and exported or downloaded files (game log, tool log) stay in English.
usage: build_hu.py <lab.html> <lab_hu.html>"""
import sys

src, dst = sys.argv[1:3]
s = open(src, encoding='utf-8').read()

def P(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'HU patch failed ({n} matches, expected {count}): {old[:100]!r}')
    s = s.replace(old, new)

# ---------- page ----------
P('<html lang="en">', '<html lang="hu">')

# ---------- game log export keeps English player names ----------
P("const name=p=>p==1?'Red':'Blue';", "const name=p=>p==1?'Piros':'Kék',nameEn=p=>p==1?'Red':'Blue'; /* HU: the exported game log stays in English */")
a = s.index('function exportLog'); b = s.index('\n}\n', a)
s = s[:a] + s[a:b].replace('name(', 'nameEn(') + s[b:]

# ---------- static HTML ----------
P('aria-label="Close">✕', 'aria-label="Bezárás">✕', 6)
P('aria-label="Strategy"', 'aria-label="Stratégia"')
P('<div class="lbl">Board size</div>', '<div class="lbl">Táblaméret</div>')
P('<span>Creating board...</span>', '<span>Tábla készül...</span>', 5)
P('<button class="big" id="m1">Play the computer</button>', '<button class="big" id="m1">Játék a gép ellen</button>')
P('<a href="#" id="rl2">How to play</a>', '<a href="#" id="rl2">Játékszabály</a>')
P('<a href="#" id="rl">How to play</a>', '<a href="#" id="rl">Játékszabály</a>')
P('<button id="mb">← Menu</button>', '<button id="mb">← Menü</button>')
P('<span>New game</span>', '<span>Új játék</span>')
P('aria-label="Undo" title="Undo"', 'aria-label="Visszavonás" title="Visszavonás"')
P('aria-label="Redo" title="Redo"', 'aria-label="Újra" title="Újra"')
P('title="Setup swap: once in a row you may make a swap that claims no tile. Your next swap must claim one, or you lose."',
  'title="Előkészítő csere: egymás után egyszer tehetsz olyan cserét, amely nem foglal mezőt. A következő cserédnek foglalnia kell, különben veszítesz."')
P('<p>The bot you are playing against is taking a long time to decide its next move.</p><button class="n" id="cbws">Stop the game</button>',
  '<p>A bot, amely ellen játszol, sokáig gondolkodik a következő lépésén.</p><button class="n" id="cbws">Játék leállítása</button>')
P('aria-label="Confirm swap" title="Confirm swap"', 'aria-label="Csere megerősítése" title="Csere megerősítése"', 3)
P('<a href="#" id="hint">Give me a hint</a>', '<a href="#" id="hint">Kérek egy tippet</a>')
P('<h2>Tools</h2>', '<h2>Eszközök</h2>')
P('<button class="n" id="logc">Copy</button>', '<button class="n" id="logc">Másolás</button>')
P('<button id="cfn">Stay</button><button class="ok" id="cfy">Leave</button>', '<button id="cfn">Maradok</button><button class="ok" id="cfy">Kilépés</button>')
P('aria-label="How to play"><button', 'aria-label="Játékszabály"><button')

# ---------- How to play ----------
HTP = [
 ('<h1>12321 – How to play</h1>', '<h1>12321 – Játékszabály</h1>'),
 ('<h2>The basics</h2>', '<h2>Alapok</h2>'),
 ('<li>Swap any two tiles on the board to claim roads.</li>', '<li>Cserélj fel bármely két mezőt a táblán, hogy utakat foglalj el.</li>'),
 ('<li>Be the first to connect two opposite sides of the board with a chain of roads.</li>', '<li>Kösd össze elsőként a tábla két szemközti oldalát utak láncával.</li>'),
 ("<li>You can cross the roads of your opponent, but can't continue them.</li>", '<li>Az ellenfeled útjait keresztezheted, de nem folytathatod.</li>'),
 ("<li>If you can't connect the sides, be the last one to claim a tile.</li>", '<li>Ha az oldalakat nem tudod összekötni, legyél te az utolsó, aki mezőt foglal.</li>'),
 ('<h2>The goal</h2>', '<h2>A cél</h2>'),
 ("<p>You may connect top to bottom or left to right, whichever you can reach first. Your opponent can do the same, so every turn you are both building and blocking. If both of you manage to block every attempt and no road will connect the sides, then another race begins: who will be the last to claim a tile. Forcing the other player to make two consecutive swaps that claim nothing will also make you the winner. It doesn't matter how many tiles and roads you have, just grab the last one.</p>",
  '<p>Összekötheted a tábla tetejét az aljával vagy a bal oldalát a jobbal, amelyiket előbb eléred. Az ellenfeled ugyanezt teheti, így minden körben egyszerre építesz és akadályozol. Ha mindketten minden próbálkozást megakadályoztok, és már egyetlen út sem kötheti össze az oldalakat, új verseny kezdődik: ki foglal utoljára mezőt. Akkor is te nyersz, ha a másik játékost két egymás utáni, semmit sem foglaló cserére kényszeríted. Nem számít, hány meződ és utad van, csak az utolsót szerezd meg.</p>'),
 ('<h2>Your turn</h2>', '<h2>A te köröd</h2>'),
 ('<p>Pick any two free tiles and swap them. They do not have to be neighbours. A free tile is one that is not yet part of a road.</p>',
  '<p>Válassz ki bármely két szabad mezőt, és cseréld fel őket. Nem kell szomszédosnak lenniük. Szabad mező az, amelyik még nem része egy útnak.</p>'),
 ('<li>Tiles that belong to a road are <b>locked</b> and can never be swapped again.</li>', '<li>Az úthoz tartozó mezők <b>zároltak</b>, és többé nem cserélhetők.</li>'),
 ('<li>Swapping two tiles with the same number is allowed.</li>', '<li>Két azonos számú mező cseréje is megengedett.</li>'),
 ('<li>You must swap on every turn. You cannot skip.</li>', '<li>Minden körben cserélned kell. Passzolni nem lehet.</li>'),
 ('<h2>What is a road?</h2>', '<h2>Mi az út?</h2>'),
 ('<p>A road is a straight line of at least 3 tiles, in a row or a column, where each number is exactly 1 higher or exactly 1 lower than the one before.</p>',
  '<p>Az út legalább 3 mezőből álló egyenes vonal egy sorban vagy egy oszlopban, amelyben minden szám pontosan 1-gyel nagyobb vagy pontosan 1-gyel kisebb az előzőnél.</p>'),
 ('<h2>Claiming a road</h2>', '<h2>Út elfoglalása</h2>'),
 ('<p>A road is claimed by the swap that creates it. After you swap, the game looks at the row and the column of each of the two tiles you moved.</p>',
  '<p>Az utat az a csere foglalja el, amelyik létrehozza. Csere után a játék megnézi mindkét mozgatott mező sorát és oszlopát.</p>'),
 ('<li>If a road now passes through a tile you moved, you claim it. Its tiles take your colour and become locked.</li>',
  '<li>Ha egy út most átmegy egy általad mozgatott mezőn, elfoglalod. A mezői felveszik a színedet, és zárolttá válnak.</li>'),
 ('<li>Making one of your own roads longer by a single tile counts.</li>', '<li>Az is számít, ha egy saját utadat egyetlen mezővel meghosszabbítod.</li>'),
 ('<li>One swap can claim several roads at once: each moved tile can complete roads in its row and in its column.</li>',
  '<li>Egy csere egyszerre több utat is elfoglalhat: mindkét mozgatott mező kiegészíthet utakat a saját sorában és oszlopában.</li>'),
 ("<li>Roads can only appear through the two tiles you swapped (and the road completion below), and they always go to you, the player who swapped. You can't build your opponent's road.</li>",
  '<li>Utak csak a két felcserélt mezőn keresztül jöhetnek létre (és az alábbi útkiegészítéssel), és mindig hozzád kerülnek, a cserélő játékoshoz. Az ellenfeled útját nem építheted meg.</li>'),
 ("<li><b>Road completion.</b> When a swap claims a road, the game then claims every other road that can be made entirely from tiles that are already yours (in any direction), as long as it does not run through a tile your opponent holds in that same direction. The roads then share tiles, so they are connected without another swap. Free tiles and your opponent's tiles are never pulled in.</li>",
  '<li><b>Útkiegészítés.</b> Ha egy csere utat foglal el, a játék ezután minden további olyan utat is elfoglal, amely teljes egészében a már a tiéd mezőkből áll (bármely irányban), feltéve, hogy nem halad át olyan mezőn, amelyet az ellenfeled ugyanabban az irányban birtokol. Ezeknek az utaknak így közös mezőik lesznek, tehát újabb csere nélkül is összekapcsolódnak. Szabad mezőket és az ellenfél mezőit sosem vonja be.</li>'),
 ('<h2>Joining roads</h2>', '<h2>Utak összekapcsolása</h2>'),
 ('<p>To win, your roads must connect. Two of your roads connect only when they <b>share one tile</b>. Roads that merely sit next to each other do not connect, unless road completion turns them into one connected road.</p>',
  '<p>A győzelemhez az utaidnak kapcsolódniuk kell. Két utad csak akkor kapcsolódik, ha <b>van egy közös mezőjük</b>. Az egymás mellett fekvő utak nem kapcsolódnak, kivéve, ha az útkiegészítés egyetlen összefüggő úttá kapcsolja őket.</p>'),
 ('<p>The shared tile can be:</p>', '<p>A közös mező lehet:</p>'),
 ('<li><b>A straight join:</b> one road ends and another continues in the same line. 1-2-3 and 3-2-1 share the middle 3 and make 1-2-3-2-1.</li>',
  '<li><b>Egyenes folytatás:</b> az egyik út véget ér, a másik ugyanabban a vonalban folytatódik. Az 1-2-3 és a 3-2-1 közös középső 3-asa 1-2-3-2-1-et ad.</li>'),
 ('<li><b>A turn:</b> a row road and a column road meet at an end tile.</li>', '<li><b>Kanyar:</b> egy sorbeli és egy oszlopbeli út egy végmezőn találkozik.</li>'),
 ('<li><b>A crossing:</b> a row road and a column road pass through the same tile.</li>', '<li><b>Kereszteződés:</b> egy sorbeli és egy oszlopbeli út ugyanazon a mezőn halad át.</li>'),
 ("<h2>Your opponent's roads</h2>", '<h2>Az ellenfél útjai</h2>'),
 ('<p>Red and Blue roads share one board, under three rules.</p>', '<p>A piros és a kék utak ugyanazon a táblán vannak, három szabály szerint.</p>'),
 ('<li><b>You may cross.</b> A tile can belong to one road of each colour if they run in different directions, one in a row and the other in a column. The tile shows both colours and counts for both players.</li>',
  '<li><b>Keresztezni szabad.</b> Egy mező mindkét színből egy-egy úthoz tartozhat, ha azok különböző irányba futnak: az egyik sorban, a másik oszlopban. A mező mindkét színt mutatja, és mindkét játékosnak számít.</li>'),
 ("<li><b>You may not continue.</b> If your new road would run the same way as an opponent's road and reach into it, their tiles stay theirs and are left out.</li>",
  '<li><b>Folytatni nem szabad.</b> Ha az új utad ugyanabba az irányba futna, mint az ellenfél egyik útja, és belenyúlna, annak mezői az övéi maradnak, és kimaradnak az utadból.</li>'),
 ('<li><b>You may touch.</b> Red and Blue roads can lie side by side, even end to end, as long as they stay separate roads.</li>',
  '<li><b>Érintkezni szabad.</b> A piros és a kék utak fekhetnek egymás mellett, akár végükkel összeérve is, amíg külön utak maradnak.</li>'),
 ('<h2>The setup swap</h2>', '<h2>Az előkészítő csere</h2>'),
 ('<p>You may make <b>one swap</b> without claiming a tile: your <i>setup swap</i>. If your next swap also claims nothing, you lose on the spot.</p>',
  '<p>Tehetsz <b>egy cserét</b> mezőfoglalás nélkül: ez az <i>előkészítő cseréd</i>. Ha a következő cseréd sem foglal semmit, azonnal veszítesz.</p>'),
 ('<li>Above the board each player has a light in their own colour. It is off while your setup swap is available. A swap that claims nothing switches it on, and a reminder says that your next swap must claim a tile.</li>',
  '<li>A tábla fölött minden játékosnak van egy lámpája a saját színében. Nem ég, amíg az előkészítő cseréd elérhető. Egy semmit sem foglaló csere felkapcsolja, és egy emlékeztető jelzi, hogy a következő cserédnek mezőt kell foglalnia.</li>'),
 ('<li>Claiming any tile switches your light off again.</li>', '<li>Bármilyen mező elfoglalása újra lekapcsolja a lámpádat.</li>'),
 ('<li>When nobody can claim anything any more, the setup swaps run out and the player who made the last claim wins.</li>',
  '<li>Ha már senki sem tud semmit elfoglalni, az előkészítő cserék elfogynak, és az nyer, aki utoljára foglalt.</li>'),
 ('<h2>Starting boards</h2>', '<h2>Kezdőtáblák</h2>'),
 ('<p>Starting boards are randomly generated but need to meet the following requirements:</p>', '<p>A kezdőtáblák véletlenszerűen készülnek, de meg kell felelniük a következő feltételeknek:</p>'),
 ('<li><b>No ready-made roads.</b> The board starts with no roads on it.</li>', '<li><b>Nincsenek kész utak.</b> A táblán kezdetben nincs út.</li>'),
 ("<li><b>Limited first claim.</b> The first swap can't claim more than 6 tiles on a 7×7 board, 7 tiles on 8×8 and 8 tiles on 9×9.</li>",
  '<li><b>Korlátozott első foglalás.</b> Az első csere legfeljebb 6 mezőt foglalhat 7×7-es táblán, 7-et 8×8-ason és 8-at 9×9-esen.</li>'),
 ('<li><b>No unstoppable win.</b> No first swap can create a situation where one more swap is enough to win the game by connecting the sides and there is no way for the other player to block it.</li>',
  '<li><b>Nincs megállíthatatlan győzelem.</b> Egyetlen első csere sem hozhat létre olyan helyzetet, amelyben még egy csere elég az oldalak összekötéséhez és a győzelemhez, a másik játékos pedig nem tudja ezt megakadályozni.</li>'),
 ('<h2>Controls</h2>', '<h2>Kezelés</h2>'),
 ('<li>Tap a tile, then tap a second tile to swap them.</li>', '<li>Koppints egy mezőre, majd egy másodikra, hogy felcseréld őket.</li>'),
 ('<li>In an online game, tapping two tiles only selects them, and their numbers are outlined across the board. Press the green tick to make the swap, or tap a selected tile again to deselect it.</li>',
  '<li>Online játékban két mező megkoppintása csak kijelöli őket, és a számuk az egész táblán körvonalat kap. A cseréhez nyomd meg a zöld pipát, vagy koppints újra egy kijelölt mezőre, hogy megszüntesd a kijelölést.</li>'),
 ('<li>The player to move is highlighted above the board.</li>', '<li>A soron következő játékos ki van emelve a tábla fölött.</li>'),
 ('<li>The arrow buttons undo and redo moves, as far back as the start. They are not available in online games.</li>',
  '<li>A nyilakkal visszavonhatod és megismételheted a lépéseket, egészen a kezdésig. Online játékban nem érhetők el.</li>'),
 ('<li>When someone connects two sides, their road turns solid red or blue.</li>', '<li>Amikor valaki összeköt két oldalt, az útja teli pirosra vagy kékre vált.</li>'),
 ('<li><i>New game</i> reshuffles the board. In an online game, <i>Rematch</i> does this once both players have pressed it. To change the board size or the mode, tap <i>← Menu</i>.</li>',
  '<li>Az <i>Új játék</i> újrakeveri a táblát. Online játékban a <i>Visszavágó</i> teszi ezt, ha mindkét játékos megnyomta. A táblaméret vagy a játékmód megváltoztatásához koppints a <i>← Menü</i> gombra.</li>'),
]
for o, n in HTP: P(o, n)

# How to play pictures: labels (keep them short, the pictures have fixed widths)
SVG = [
 ('Before', 'Előtte'), ('After', 'Utána'), ('Swap the circled', 'Cseréld fel a bekarikázott'), ('1 and 4', '1-est és 4-est'),
 ('2-3-4 is a road:', 'A 2-3-4 egy út:'), ('Red claims it', 'Piros elfoglalja'),
 ('1-2-3 climbs', '1-2-3 emelkedik'), ('5-4-3-2 falls', '5-4-3-2 csökken'), ('3-4-5 works', 'A 3-4-5'), ('in a column too', 'oszlopban is jó'),
 ('1-2-4: steps must be exactly 1', '1-2-4: a lépés pontosan 1 legyen', 1), ('2-3-2: it turns back', '2-3-2: visszafordul'),
 ('3-4: too short', '3-4: túl rövid'), ('1-3-5: steps must be exactly 1', '1-3-5: a lépés pontosan 1 legyen'),
 ('Straight join', 'Egyenes folytatás'), ('1-2-3 and 3-2-1 share the middle 3', 'Az 1-2-3 és a 3-2-1 közös mezője'), ('(the circled tile)', 'a középső 3-as (bekarikázva)'),
 ('Turn', 'Kanyar'), ('A row and a column meet', 'Egy sor és egy oszlop'), ('at an end tile', 'végmezőn találkozik'),
 ('Crossing', 'Kereszteződés'), ('A row and a column both', 'Egy sor és egy oszlop is'), ('pass through the centre 2', 'átmegy a középső 2-esen'),
 ('Crossing is allowed', 'Keresztezni szabad'), ('Blue 2-3-4 and Red 4-3-2 share the 3', 'Közös 3-as: kék 2-3-4 és piros 4-3-2'),
 ('Continuing is not allowed', 'Folytatni nem szabad'), ("Red swaps a 4 in next to Blue's 1-2-3", 'Piros egy 4-est tesz a kék 1-2-3 mellé.'),
 ("Blue's road stays as it was.", 'A kék út nem változik,'), ('The 4 does not join it.', 'a 4-es nem csatlakozik hozzá.'),
 ('Touching is allowed', 'Érintkezni szabad'), ('Red claims 4-3-2 right next', 'Piros elfoglalja a 4-3-2-t közvetlenül'), ("to Blue's 1-2-3-4", 'a kék 1-2-3-4 mellett.'),
 ("Blue's tiles are left out,", 'A kék mezők kimaradnak,'), ("and Red's own 3 tiles are enough.", 'Piros saját 3 mezője elég.'),
 ("Red's setup swap light", 'Piros előkészítő-csere lámpája'), ('Off: setup swap', 'Nem ég:'), ('available', 'még elérhető'),
 ('On: used.', 'Ég: elhasználva.'), ('The next swap', 'A következő csere'), ('must claim a tile', 'foglaljon mezőt!'),
 ('Off again after', 'Újra kialszik'), ('any claim', 'foglalás után'),
]
for t in SVG:
    o, n = t[0], t[1]
    P('>' + o + '</text>', '>' + n + '</text>', s.count('>' + o + '</text>') or 1)

# How to play pictures: screen-reader labels
for o, n in [
 ('Swapping a 1 and a 4 creates the road 2-3-4, which Red claims', 'Egy 1-es és egy 4-es cseréje létrehozza a 2-3-4 utat, amelyet Piros elfoglal'),
 ('Valid roads: climbing, falling, in a row or in a column', 'Érvényes utak: emelkedő, csökkenő, sorban vagy oszlopban'),
 ('Not roads: 1-2-4, 2-3-2, 3-4 and 1-3-5', 'Nem utak: 1-2-4, 2-3-2, 3-4 és 1-3-5'),
 ('Straight join: 1-2-3 and 3-2-1 share the middle 3', 'Egyenes folytatás: az 1-2-3 és a 3-2-1 közös mezője a középső 3-as'),
 ('Turn: a row road and a column road meet at an end tile', 'Kanyar: egy sorbeli és egy oszlopbeli út egy végmezőn találkozik'),
 ('Crossing: a row road and a column road pass through the centre tile', 'Kereszteződés: egy sorbeli és egy oszlopbeli út átmegy a középső mezőn'),
 ('A Blue road and a Red road crossing at one tile', 'Egy kék és egy piros út egy mezőn keresztezi egymást'),
 ("A 4 next to Blue&#39;s 1-2-3 does not join Blue&#39;s road", 'Egy 4-es a kék 1-2-3 mellett nem csatlakozik a kék úthoz'),
 ("Red&#39;s 4-3-2 claimed right next to Blue&#39;s 1-2-3-4", 'Piros 4-3-2 útja közvetlenül a kék 1-2-3-4 mellett'),
 ('The setup swap light: off while available, on after a swap that claims nothing, off again after a claim', 'Az előkészítő csere lámpája: nem ég, amíg elérhető; ég egy semmit sem foglaló csere után; foglalás után újra kialszik'),
]: P('aria-label="' + o + '"', 'aria-label="' + n + '"')

# ---------- demo animation (screen readers) ----------
P("'Animated example: Red and Blue take turns swapping two tiles to claim roads. Red connects the top and the bottom of the board and wins.'",
  "'Animált példa: Piros és Kék felváltva cserél fel két mezőt, hogy utakat foglaljon. Piros összeköti a tábla tetejét és alját, és nyer.'")
P("'How to play. Animated example of a game; activate to open the rules.'", "'Játékszabály. Animált példa egy játékra; aktiváld a szabályok megnyitásához.'")

# ---------- game messages ----------
P("info=name(p)+': '+(n?nt+(nt==1?' tile':' tiles')+' claimed.':'claimed nothing.')", "info=name(p)+': '+(n?nt+' mezőt foglalt.':'nem foglalt semmit.')")
P("info='Two opposite sides are connected.'", "info='Két szemközti oldal összekötve.'")
P("info=name(p)+' had already used the setup swap and again claimed no tile.'", "info=name(p)+' már felhasználta az előkészítő cserét, és ismét nem foglalt mezőt.'")
P("info='No swap is left: '+name(p)+' claimed the last tile.'", "info='Nem maradt több csere: '+name(p)+' foglalta el az utolsó mezőt.'")
P("'The computer is thinking…'", "'A gép gondolkodik…'")
P("' <a href=\"#res\" class=\"sl\">Stats ↓</a>'", "' <a href=\"#res\" class=\"sl\">Statisztika ↓</a>'")
P("name(wn)+' wins!'+SL", "name(wn)+' nyert!'+SL")
P("(log.length&&log[log.length-1].r==4?'No winner':'Draw')", "(log.length&&log[log.length-1].r==4?'Nincs győztes':'Döntetlen')")
P("name(turn)+' must claim a tile.</div>'", "name(turn)+' következő cseréjének mezőt kell foglalnia.</div>'")
P("'<div class=\"fsn av\">One setup swap allowed</div>'", "'<div class=\"fsn av\">Egy előkészítő csere engedélyezett</div>'")
P("info='A locked tile cannot be swapped.'", "info='Zárolt mező nem cserélhető.'")
P("'You took back one move.'", "'Visszavontál egy lépést.'")
P("b.textContent=ok?'Copied ✓':'Select the text and copy it manually';setTimeout(()=>b.textContent='Copy'",
  "b.textContent=ok?'Másolva ✓':'Jelöld ki a szöveget, és másold ki kézzel';setTimeout(()=>b.textContent='Másolás'")
P("l.textContent='No hint available';", "l.textContent='Nincs elérhető tipp';")
P("l.textContent='Give me a hint';", "l.textContent='Kérek egy tippet';")
P("const LV=['','Archie','Bruno','Cal','Dana','Edgar','Fern','','Tutorial']", "const LV=['','Archie','Bruno','Cal','Dana','Edgar','Fern','','Gyakorló']")
P("$('cfn').textContent=no||'Stay';", "$('cfn').textContent=no||'Maradok';")
P("const cbName=b=>b&&b.name?b.name:'My custom bot';", "const cbName=b=>b&&b.name?b.name:'Saját bot';")
P("(CB?CB.name:'Your bot')", "(CB?CB.name:'A botod')")
P("'<div class=\"lvd\">Your bots</div>'", "'<div class=\"lvd\">Saját botok</div>'")
P("${pfWon(k)?'Show strategy':'Reveal strategy'}", "${pfWon(k)?'Stratégia megtekintése':'Stratégia felfedése'}")
P("'Your bot: '+oppNm():mode?'Computer: '+LV[mode]:'Two players';$('w2').textContent=N+'×'+N+(mode?' · you are Red':'')",
  "'A botod: '+oppNm():mode?'Gép: '+LV[mode]:'Két játékos';$('w2').textContent=N+'×'+N+(mode?' · te vagy a Piros':'')")
P("ask('Leave this game? Your progress will be lost.','Leave',showMenu)", "ask('Kilépsz ebből a játékból? Az állás elvész.','Kilépés',showMenu)")
P("ask('Start a new game? The current game will be lost.','New game',()=>go())", "ask('Új játékot kezdesz? A jelenlegi játék elvész.','Új játék',()=>go())")
P("'Game restored.'", "'Játék visszaállítva.'")
P('"Creating board..."', '"Tábla készül..."', s.count('"Creating board..."') or 1)
# bots in a game
P("const cbWhy=r=>r.kind=='illegal'?'gave an illegal answer':r.kind=='load'?'could not be loaded':r.kind=='nobot'?'has no bot function':r.kind=='budget'?'used its whole step budget':r.kind=='sandbox'?'cannot run in this browser':'stopped with an error';",
  "const cbWhy=r=>r.kind=='illegal'?'szabálytalan választ adott':r.kind=='load'?'nem tölthető be':r.kind=='nobot'?'nem tartalmaz bot függvényt':r.kind=='budget'?'elhasználta a teljes lépéskeretét':r.kind=='sandbox'?'nem futtatható ebben a böngészőben':'hibával leállt';")
P("info=CB.name+(det?' '+det:' broke the rules')+', so you win.';", "info=CB.name+(det?' '+det:' megszegte a szabályokat')+', így te nyertél.';")
P("const CB_AB={budget:'used its whole step budget of 100 million steps',stopped:'was stopped because it took too long to decide',sandbox:'cannot run in this browser'};",
  "const CB_AB={budget:'elhasználta a teljes, 100 millió lépéses keretét',stopped:'le lett állítva, mert túl sokáig gondolkodott',sandbox:'nem futtatható ebben a böngészőben'};")
P("info=CB.name+' '+(CB_AB[why]||'was stopped')+', so the game ended with no winner.'", "info=CB.name+' '+(CB_AB[why]||'le lett állítva')+', így a játék győztes nélkül ért véget.'")
P("(r.line?' – line '+r.line:'')", "(r.line?' – '+r.line+'. sor':'')")
P("info=CB.name+' is thinking…'", "info=CB.name+' gondolkodik…'")

# ---------- result panel ----------
RES = [
 ("roadF:'Sides connected · Forced'", "roadF:'Oldalak összekötve · Kikényszerített'"),
 ("roadA:'Sides connected · Avoidable'", "roadA:'Oldalak összekötve · Elkerülhető'"),
 ("roadU:'Sides connected'", "roadU:'Oldalak összekötve'"),
 ("setupF:'Setup swap lost · Forced'", "setupF:'Előkészítő csere szabály · Kikényszerített'"),
 ("setupA:'Setup swap lost · Avoidable'", "setupA:'Előkészítő csere szabály · Elkerülhető'"),
 ("setupU:'Setup swap lost'", "setupU:'Előkészítő csere szabály'"),
 (" draw:'Draw',", " draw:'Döntetlen',"),
 ("last:'Last tile claimed'", "last:'Utolsó mező elfoglalva'"),
 ("forfeit:'Bot broke the rules'", "forfeit:'A bot megszegte a szabályokat'"),
 ("aborted:'Game stopped'", "aborted:'Játék leállítva'"),
 ("out.push(ax==0?'top–bottom':'left–right')", "out.push(ax==0?'fent–lent':'bal–jobb')"),
 ("a.push(p==net.seat?'You':'Friend');else if(mode>0)a.push(p==1?'You':oppNm());if(R.end.w==p)a.push('Winner')",
  "a.push(p==net.seat?'Te':'Barát');else if(mode>0)a.push(p==1?'Te':oppNm());if(R.end.w==p)a.push('Győztes')"),
 ("'<h2>Game result</h2>", "'<h2>Eredmény</h2>"),
 ('aria-label="What does “${r.t}” mean?"', 'aria-label="Mit jelent: „${r.t}”?"'),
 ("`<div class=\"rt1 ${w==1?'rt':'bt'}\">${name(w)} won</div>`:'<div class=\"rt1\">'+(e.kind=='aborted'?'No winner':'Draw')+'</div>'",
  "`<div class=\"rt1 ${w==1?'rt':'bt'}\">${name(w)} nyert</div>`:'<div class=\"rt1\">'+(e.kind=='aborted'?'Nincs győztes':'Döntetlen')+'</div>'"),
 ("dt.push('Connected '+e.axes.join(' and '))", "dt.push('Összekötött oldalak: '+e.axes.join(' és '))"),
 ("dt.push(name(l)+' claimed nothing twice in a row')", "dt.push(name(l)+' kétszer egymás után nem foglalt semmit')"),
 ("dt.push(name(l)+' had no way to stop it')", "dt.push(name(l)+' nem tudta megakadályozni')"),
 ("name(l)+' had several ways to stop it':R.ed&&R.ed.ways==1?name(l)+' had a way to stop it':name(l)+'’s last swap made it possible'",
  "name(l)+' többféleképpen is megakadályozhatta volna':R.ed&&R.ed.ways==1?name(l)+' megakadályozhatta volna':name(l)+' utolsó cseréje tette lehetővé'"),
 ("dt.push('Too complex to tell if it could be stopped')", "dt.push('Túl bonyolult eldönteni, megakadályozható lett volna-e')"),
 ("dt.push(name(l)+' had no swap left that claims a tile')", "dt.push(name(l)+': nem maradt mezőt foglaló cseréje')"),
 ("dt.push(name(l)+' had '+R.ed.claims+(R.ed.claims==1?' swap that claims':' swaps that claim')+' a tile and played none')",
  "dt.push(name(l)+': '+R.ed.claims+' mezőt foglaló cseréje lett volna, de egyiket sem játszotta meg')"),
 ("dt.push('No free tiles left')", "dt.push('Nem maradt szabad mező')"),
 ("dt.push(name(l)+'’s bot gave an illegal answer or stopped with an error')", "dt.push(name(l)+' botja szabálytalan választ adott vagy hibával leállt')"),
 ("dt.push('The bot '+(CB_AB[e.ab]||'was stopped'))", "dt.push('A bot '+(CB_AB[e.ab]||'le lett állítva'))"),
 ("dt.push('Fewer than two free tiles are left, so no swap is possible')", "dt.push('Kettőnél kevesebb szabad mező maradt, így nincs több lehetséges csere')"),
 ("'<div class=\"rt3\">Checking…</div>'", "'<div class=\"rt3\">Ellenőrzés…</div>'"),
 ("'Analysing the game… '+R.done+' of '+R.n+' swaps'", "'A játék elemzése… '+R.done+' / '+R.n+' csere'"),
 ("'Some swaps were too complex to check completely, so the threat and missed-win numbers can be too low.'",
  "'Néhány cserét túl bonyolult volt teljesen ellenőrizni, ezért a fenyegetések és a kihagyott győzelmek száma a valósnál kisebb lehet.'"),
 ("{k:'sw',t:'Swaps',x:'How many swaps each player made.'}", "{k:'sw',t:'Cserék',x:'Hány cserét végzett az egyes játékos.'}"),
 ("{k:'rd',t:'Roads',x:'Roads each player claimed; a road that was later made longer counts once.'}",
  "{k:'rd',t:'Utak',x:'Az egyes játékosok által elfoglalt utak; egy később meghosszabbított út egynek számít.'}"),
 ("{k:'tl',t:'Tiles',x:'Tiles that belong to a road of the player; a tile where a Red and a Blue road cross counts for both.'}",
  "{k:'tl',t:'Mezők',x:'A játékos valamelyik útjához tartozó mezők; ahol egy piros és egy kék út keresztezi egymást, az a mező mindkettőnek számít.'}"),
 ("{k:'tps',t:'Tiles per swap',x:'The tiles a player owns divided by the swaps the player made.'}",
  "{k:'tps',t:'Mező cserénként',x:'A játékos mezőinek száma osztva a cseréi számával.'}"),
 ("{k:'su',t:'Setup swaps',x:'Swaps that claimed nothing and used up the one free setup swap.'}",
  "{k:'su',t:'Előkészítő cserék',x:'Semmit sem foglaló cserék, amelyek elhasználták az egyetlen szabad előkészítő cserét.'}"),
 ("{k:'ud',t:'Undos',x:'Swaps taken back with the undo button (against the computer all undos count for you, online games show n/a).'}",
  "{k:'ud',t:'Visszavonások',x:'A visszavonás gombbal visszavett cserék (a gép ellen minden visszavonás nálad számít, online játékban n/a).'}"),
 ("{k:'tm',t:'Threats made',x:'Times the player could win with the next swap, so the opponent had to stop it. A threat that is not stopped ends the game.'}",
  "{k:'tm',t:'Fenyegetések',x:'Ahányszor a játékos a következő cseréjével nyerhetett volna, így az ellenfélnek meg kellett akadályoznia. Az el nem hárított fenyegetés véget vet a játéknak.'}"),
 ("{k:'s1',t:'Threats stopped: 1 way out',x:'Threats of the opponent that the player stopped when exactly one swap could stop them.'}",
  "{k:'s1',t:'Elhárított fenyegetés: 1 kiút',x:'Az ellenfél fenyegetései, amelyeket a játékos akkor hárított el, amikor pontosan egy csere tudta elhárítani őket.'}"),
 ("{k:'s2',t:'Threats stopped: several ways out',x:'Threats of the opponent that the player stopped when several different swaps could stop them.'}",
  "{k:'s2',t:'Elhárított fenyegetés: több kiút',x:'Az ellenfél fenyegetései, amelyeket a játékos akkor hárított el, amikor több különböző csere is elháríthatta őket.'}"),
 ("{k:'m1',t:'Missed wins (1 swap)',x:'Times the player could have won with one swap but played something else.'}",
  "{k:'m1',t:'Kihagyott győzelem (1 csere)',x:'Ahányszor a játékos egy cserével nyerhetett volna, de mást lépett.'}"),
 ("{k:'m2',t:'Missed wins (2 swaps)',x:'Times the player could have set up a winning threat that the opponent could not stop, but played something else.'}",
  "{k:'m2',t:'Kihagyott győzelem (2 csere)',x:'Ahányszor a játékos olyan nyerő fenyegetést állíthatott volna fel, amelyet az ellenfél nem tudott volna elhárítani, de mást lépett.'}"),
]
for o, n in RES: P(o, n)

# ---------- strategies ----------
STRAT = [
 ('Archie always plays the swap that claims the most tiles right now, with a small preference for roads that reach new rows and columns. He never looks at what you are building, so he does not stop your threats: once you can win with one swap, he lets you.',
  'Archie mindig azt a cserét játssza, amely éppen most a legtöbb mezőt foglalja el, kis előnyben részesítve az új sorokba és oszlopokba érő utakat. Sosem nézi, mit építesz, ezért nem hárítja el a fenyegetéseidet: ha egy cserével nyerhetsz, hagyja.'),
 ('Bruno picks one direction with his first road, top to bottom or left to right, and keeps building that way for the whole game. He takes a winning swap when he has one and blocks your winning swap when you have one, but he looks only one move ahead, so he cannot see danger that is two moves away.',
  'Bruno az első útjával választ egy irányt, fentről lefelé vagy balról jobbra, és az egész játék alatt abba az irányba épít. Ha van nyerő cseréje, megjátssza, és ha neked van, elzárja, de csak egy lépéssel lát előre, így a két lépésnyire lévő veszélyt nem veszi észre.'),
 ('Cal looks two moves ahead: for each of his candidate swaps he checks every claiming reply you could make, and plays the swap that leaves him best off after your best answer. He knows the setup swap rule and blocks your winning swaps. His lookahead ends after your first reply, so a plan that needs two of your swaps is invisible to him.',
  'Cal két lépéssel lát előre: minden jelölt cseréjénél megnézi az összes mezőt foglaló válaszodat, és azt a cserét játssza, amely után a legjobb válaszod mellett is a legjobban áll. Ismeri az előkészítő csere szabályát, és elzárja a nyerő cseréidet. Az előrelátása az első válaszodnál véget ér, így az olyan terv, amelyhez két cseréd kell, láthatatlan számára.'),
 ('Dana searches up to four moves ahead (her swap, your reply, her swap, your reply), but only among the most promising swaps and only for a couple of seconds. If she can win at once, she does it. She claims tiles whenever she can, even when keeping a claim for later would be better, so in a long game she can run out of claims before you do.',
  'Dana legfeljebb négy lépéssel előre keres (az ő cseréje, a válaszod, az ő cseréje, a válaszod), de csak a legígéretesebb cserék között és csak néhány másodpercig. Ha azonnal nyerhet, megteszi. Amikor csak tud, mezőt foglal, akkor is, ha jobb lenne egy foglalást későbbre tartogatni, így egy hosszú játékban hamarabb elfogyhatnak a foglalásai, mint neked.'),
 ('Edgar plays like Dana until the board fills up. When about 18 free tiles are left, he calculates the rest of the game exactly, including swaps that claim nothing, because the end is decided by who makes the last claim. When you have a winning swap, he checks every swap and plays only one after which you cannot win at once. Your best chance is the middle game, before his exact calculation starts.',
  'Edgar úgy játszik, mint Dana, amíg a tábla meg nem telik. Amikor nagyjából 18 szabad mező marad, a játék hátralévő részét pontosan kiszámolja, a semmit sem foglaló cserékkel együtt, mert a végét az dönti el, ki foglal utoljára. Ha neked nyerő cseréd van, minden cserét megvizsgál, és csak olyat játszik, amely után nem nyerhetsz azonnal. A legjobb esélyed a középjáték, mielőtt a pontos számolása elkezdődik.'),
 ('Fern never builds toward the sides. She first stops any swap that would let you win. Otherwise she plays the swap that leaves her the most live open road ends: ends whose next tile is free and whose needed number can still be found on the board. She is betting on the late game, where the last player able to claim a tile wins.',
  'Fern sosem épít az oldalak felé. Először minden olyan cserét elzár, amellyel nyerhetnél. Egyébként azt a cserét játssza, amely után a legtöbb élő nyitott útvége marad neki: olyan útvégek, amelyek következő mezője szabad, és a szükséges szám még megtalálható a táblán. A késői játékra fogad, ahol az nyer, aki utoljára tud mezőt foglalni.'),
 ('Tutorial makes slow and steady progress, just trying to reach the other edge.', 'A Gyakorló lassan, de biztosan halad, csak a túlsó szélt próbálja elérni.'),
]
for o, n in STRAT: P("'" + o + "'", "'" + n + "'")
P("""h+='<p>Win at least one game against '+LV[k]+' to see the strategy.</p><p>'+(k<6?'If you win without using undo, you also unlock the next opponent, '+LV[k+1]+', and earn stars':'If you win without using undo, you earn stars')+': ★ with all tools, ★★ with one tool, ★★★ with no tools.</p>';""",
  """h+='<p>Nyerj legalább egy játékot '+LV[k]+' ellen, hogy lásd a stratégiáját.</p><p>'+(k<6?'Ha visszavonás nélkül nyersz, a következő ellenfelet is feloldod ('+LV[k+1]+'), és csillagokat szerzel':'Ha visszavonás nélkül nyersz, csillagokat szerzel')+': ★ minden eszközzel, ★★ egy eszközzel, ★★★ eszközök nélkül.</p>';""")
P("(pfClean(k)?'You beat '+LV[k]+' without undo, so '+LV[k+1]+' is unlocked.':'Beat '+LV[k]+' without using undo to unlock '+LV[k+1]+'.')",
  "(pfClean(k)?'Visszavonás nélkül legyőzted: '+LV[k]+', így '+LV[k+1]+' feloldva.':'Győzd le visszavonás nélkül: '+LV[k]+', hogy feloldd: '+LV[k+1]+'.')")
P("(pfClean(k)?'You beat Fern without undo.':'Can you beat Fern without using undo?')", "(pfClean(k)?'Visszavonás nélkül legyőzted Fernt.':'Le tudod győzni Fernt visszavonás nélkül?')")
P("$('rbv').textContent='Rules version '+RL+' · How to play revision '+HTP_REV;", "$('rbv').textContent='Szabályverzió: '+RL+' · Játékszabály-változat: '+HTP_REV;")

# ---------- tools ----------
TOOLS = [
 ("name:'Am I in danger?'", "name:'Veszélyben vagyok?'"),
 ("desc:'Shows every tile the opponent would claim with a swap that wins the game for them on this board, by connecting two sides or by claiming the last tile. Nothing lit: no swap wins for them right now.'",
  "desc:'Megmutatja az összes mezőt, amelyet az ellenfél egy olyan cserével foglalna el, amely ezen a táblán megnyeri neki a játékot – két oldal összekötésével vagy az utolsó mező elfoglalásával. Ha semmi sem világít: most egyik cseréje sem nyer.'"),
 ("name:'My swap with the most tiles'", "name:'A legtöbb mezőt foglaló cserém'"),
 ("desc:'Shows the two tiles of your swap that claims the most new tiles. Nothing lit: no swap claims a tile.'",
  "desc:'Megmutatja annak a cserédnek a két mezőjét, amely a legtöbb új mezőt foglalja el. Ha semmi sem világít: egyik csere sem foglal mezőt.'"),
 ("name:'Could be connected'", "name:'Összeköthető'"),
 ("desc:'Click any tile. Shows the tiles up to 4 steps away (up, down, left or right, turns allowed) whose number differs from it by exactly the number of steps, so roads stepping by 1 could connect the two. Opponent roads and locked tiles with the wrong number block the way.'",
  "desc:'Kattints bármelyik mezőre. Megmutatja a legfeljebb 4 lépésnyire lévő mezőket (fel, le, balra vagy jobbra, kanyarodni szabad), amelyek száma pontosan annyival tér el tőle, ahány lépés, így 1-esével lépő utak összeköthetik a kettőt. Az ellenfél útjai és a rossz számú zárolt mezők elzárják az utat.'"),
 ("name:'Simulate swap'", "name:'Csere szimulálása'"),
 ("desc:'Click two free tiles. Shows the tiles that swap would claim for you. Nothing lit: the swap claims nothing.'",
  "desc:'Kattints két szabad mezőre. Megmutatja, mely mezőket foglalná el neked ez a csere. Ha semmi sem világít: a csere nem foglal semmit.'"),
 ("name:'Partner finder'", "name:'Párkereső'"),
 ("name:'Live ends'", "name:'Élő útvégek'"),
 ("desc:'Shows the end tiles of roads (either player) that can still grow: the square just past the end, in the same line, is free, and a free tile with the next number is still on the board. A road ending in 1 or 5 cannot grow past that end.'",
  "desc:'Megmutatja azoknak az utaknak a végmezőit (bármelyik játékosét), amelyek még nőhetnek: a vég utáni mező ugyanabban a vonalban szabad, és a táblán még van szabad mező a következő számmal. Az 1-esre vagy 5-ösre végződő út azon a végén nem nőhet tovább.'"),
 ("desc:'Click a free tile. Shows every free tile that, swapped with it, would claim at least one tile for you. Nothing lit: no swap with this tile claims anything.'",
  "desc:'Kattints egy szabad mezőre. Megmutat minden szabad mezőt, amellyel felcserélve legalább egy mezőt foglalnál. Ha semmi sem világít: ezzel a mezővel egyik csere sem foglal semmit.'"),
]
for o, n in TOOLS: P(o, n)


# ---------- tools runtime and the tool workshop ----------
TW = [
 ("""const tlSetTxt=s=>(s.input==0?'No input':s.input==1?'Input: 1 '+(s.tiles=='free'?'free ':'')+'tile':'Input: 2 '+(s.tiles=='free'?'free ':'')+'tiles')+' · '+(s.style=='fill'?'yellow fill':'yellow digits');""",
  """const tlSetTxt=s=>(s.input==0?'Nincs bemenet':'Bemenet: '+s.input+' '+(s.tiles=='free'?'szabad ':'')+'mező')+' · '+(s.style=='fill'?'sárga kitöltés':'sárga számjegyek');"""),
 ("""'The tool returned '+shown+' instead of a list of tiles.'""", """'Az eszköz ezt adta vissza: '+shown+', mezőlista helyett.'"""),
 ("""'The tool returned '+shown+': tiles are whole numbers from 0 to '+(n*n-1)+'.'""", """'Az eszköz ezt adta vissza: '+shown+'. A mezők 0 és '+(n*n-1)+' közötti egész számok.'"""),
 ("""'The tool returned '+shown+': tile '+tn(i,n)+' is listed twice.'""", """'Az eszköz ezt adta vissza: '+shown+'. Ez a mező kétszer szerepel: '+tn(i,n)+'.'"""),
 ("""const ln=r.line?' (line '+r.line+')':'';""", """const ln=r.line?' ('+r.line+'. sor)':'';"""),
 ("""return 'It used its whole step budget.';""", """return 'Elhasználta a teljes lépéskeretét.';"""),
 ("""return 'The code could not be loaded: '+r.message+ln;""", """return 'A kód nem tölthető be: '+r.message+ln;"""),
 ("""return 'Error: '+r.message+ln;""", """return 'Hiba: '+r.message+ln;"""),
 ("""return 'The code could not be read to the end (is a comment or a bracket left open?).';""", """return 'A kód nem olvasható végig (nyitva maradt egy megjegyzés vagy egy zárójel?).';"""),
 ("""return 'Tools cannot run in this browser: '+r.message;""", """return 'Az eszközök nem futtathatók ebben a böngészőben: '+r.message;"""),
 ("""return r.message||'The tool could not be run.';""", """return r.message||'Az eszköz nem futtatható.';"""),
 ('throw new Error("The code has no function named run.")', 'throw new Error("A kódban nincs run nevű függvény.")'),
 ("""{err:'The code has no settings object named tool, like: const tool = { input: 0, tiles: "any", style: "digits" };'}""",
  """{err:'A kódban nincs tool nevű beállításobjektum, például: const tool = { input: 0, tiles: "any", style: "digits" };'}"""),
 ("""{err:'tool.input must be 0, 1 or 2 (the number of tiles to click).'}""", """{err:'A tool.input értéke 0, 1 vagy 2 lehet (a kattintandó mezők száma).'}"""),
 ("""{err:'tool.tiles must be "any" or "free".'}""", """{err:'A tool.tiles értéke "any" vagy "free" lehet.'}"""),
 ("""{err:'tool.style must be "digits" or "fill".'}""", """{err:'A tool.style értéke "digits" vagy "fill" lehet.'}"""),
 
 
 
 ("""n0:u?u.name:'My custom tool'""", """n0:u?u.name:'Saját eszköz'"""),
 ("""name=$('twn').value.trim().replace(/\\s+/g,' ')||'My custom tool'""", """name=$('twn').value.trim().replace(/\\s+/g,' ')||'Saját eszköz'"""),
 ("""(TW.id?'Edit your tool':'Create a tool')""", """(TW.id?'Eszközöd szerkesztése':'Eszköz létrehozása')"""),
 ("""h+='<h3>Name</h3><div class="pfr"><input type="text" id="twn" maxlength="30" value="'+esc(nm)+'" aria-label="Tool name" autocomplete="off"></div>';""",
  """h+='<h3>Név</h3><div class="pfr"><input type="text" id="twn" maxlength="30" value="'+esc(nm)+'" aria-label="Eszköz neve" autocomplete="off"></div>';"""),
 ("""h+='<h3>Code</h3><p class="pfx">Your code must define a settings object <b>tool</b> and a function <b>run(state, input)</b> that returns the tiles to light up, for example <b>[12, 13, 20]</b>. You play Red.</p>'""",
  """h+='<h3>Kód</h3><p class="pfx">A kódodnak meg kell adnia egy <b>tool</b> beállításobjektumot és egy <b>run(state, input)</b> függvényt, amely visszaadja a kivilágítandó mezőket, például <b>[12, 13, 20]</b>. Te a Piros vagy.</p>'"""),
 ("""+'<ul class="pfx bwl"><li><b>Settings:</b> <b>input</b> 0, 1 or 2 (how many tiles you click), <b>tiles</b> "any" or "free" (which tiles can be clicked), <b>style</b> "digits" (yellow digits) or "fill" (yellow square).</li>'""",
  """+'<ul class="pfx bwl"><li><b>Beállítások:</b> <b>input</b> 0, 1 vagy 2 (hány mezőre kattintasz), <b>tiles</b> "any" vagy "free" (bármelyik mezőre vagy csak szabad mezőre lehet kattintani), <b>style</b> "digits" (sárga számjegyek) vagy "fill" (sárga négyzet).</li>'"""),
 ("""+'<li><b>Code size:</b> at most 10 KB.</li>'""", """+'<li><b>Kódméret:</b> legfeljebb 10 KB.</li>'"""),
 ("""+'<li><b>Thinking:</b> at most 0.5 million steps per use on 7×7, 0.7 million on 8×8 and 1 million on 9×9, the same on every device.</li>'""",
  """+'<li><b>Gondolkodás:</b> használatonként legfeljebb 0,5 millió lépés 7×7-en, 0,7 millió 8×8-on és 1 millió 9×9-en, minden eszközön ugyanannyi.</li>'"""),
 ("""+'<li><b>No memory:</b> every use starts fresh.</li>'""", """+'<li><b>Nincs memória:</b> minden használat tiszta lappal indul.</li>'"""),
 ("""+'<li><b>If something goes wrong</b> (an error, a wrong tile list, or the steps run out), nothing lights up and the tool’s button gets a red mark.</li></ul>'""",
  """+'<li><b>Ha valami nem sikerül</b> (hiba, rossz mezőlista vagy elfogy a lépéskeret), semmi sem világít, és az eszköz gombja piros jelet kap.</li></ul>'"""),
 ("""+'<p class="pfx"><b>Download tool kit</b> gives you the tool guide, the code of the built-in tools and the rulebook, to read or to give to an AI chatbot.</p>';""",
  """+'<p class="pfx">Az <b>Eszközkészlet letöltése</b> letölti az eszközútmutatót, a beépített eszközök kódját és a szabálykönyvet (angolul), hogy elolvasd vagy odaadd egy MI-csevegőbotnak.</p>';"""),
 ('aria-label="Tool code">', 'aria-label="Eszköz kódja">'),
 ("""<span>Examples: '+TOOLS.map(""", """<span>Példák: '+TOOLS.map("""),
 ("""data-x="peek">After my swap</a>""", """data-x="peek">A cserém után</a>"""),
 ("""h+='<div class="pfr2"><button class="n bwg" id="tws">Save</button><button class="n" id="twt">Check</button><button class="n" id="twg">Download tool kit</button>'+(TW.id?'<button class="n" id="twd">Delete</button>':'')+'</div>';""",
  """h+='<div class="pfr2"><button class="n bwg" id="tws">Mentés</button><button class="n" id="twt">Ellenőrzés</button><button class="n" id="twg">Eszközkészlet letöltése</button>'+(TW.id?'<button class="n" id="twd">Törlés</button>':'')+'</div>';"""),
 ("""h+='<p class="pfx"><b>Save</b> only needs code that loads, with valid settings and a run function. <b>Check</b> runs the tool on 12 sample positions (7×7, 8×8 and 9×9, from the opening to the late game) with sample input, and reports problems, the tiles lit and the steps used.</p>';""",
  """h+='<p class="pfx">A <b>Mentés</b>hez elég, ha a kód betölthető, a beállításai érvényesek, és van run függvénye. Az <b>Ellenőrzés</b> 12 mintaálláson futtatja az eszközt (7×7, 8×8 és 9×9, a nyitástól a késői játékig) mintabemenettel, és jelenti a problémákat, a kivilágított mezőket és a felhasznált lépéseket.</p>';"""),
 ("""k.textContent=(b/1024).toFixed(1)+' KB of 10 KB';""", """k.textContent=(b/1024).toFixed(1).replace('.',',')+' KB / 10 KB';"""),
 ("""ask(TW.id?'Close without saving? Your changes will be lost.':'Close without saving? This tool will not be kept.','Close',()=>twClose(true),'Stay')""",
  """ask(TW.id?'Bezárod mentés nélkül? A módosításaid elvesznek.':'Bezárod mentés nélkül? Ez az eszköz nem marad meg.','Bezárás',()=>twClose(true),'Maradok')"""),
 ("""return {err:'There is no code.'};""", """return {err:'Nincs kód.'};"""),
 ("""return {err:'The code is '+(b/1024).toFixed(1)+' KB; the limit is 10 KB.'};""", """return {err:'A kód '+(b/1024).toFixed(1).replace('.',',')+' KB, a korlát 10 KB.'};"""),
 ("""twSay('You already have 5 tools. Delete one to make room.','bad')""", """twSay('Már 5 eszközöd van. Törölj egyet, hogy legyen hely.','bad')"""),
 ("""twSay('Checking that the code loads…');""", """twSay('A kód betöltésének ellenőrzése…');"""),
 ("""twSay('Not saved. '+v.err,'bad')""", """twSay('Nincs mentve. '+v.err,'bad')"""),
 ("""twSay('Not saved: this browser does not allow the game to store data (private mode or storage is full).','bad')""",
  """twSay('Nincs mentve: ez a böngésző nem engedi, hogy a játék adatot tároljon (privát mód, vagy megtelt a tárhely).','bad')"""),
 ("""'Saved. Close the workshop to find it under “Your tools” in the tools panel.'):'Saved.','ok')""",
  """'Mentve. Zárd be a műhelyt: az eszközpanelen a „Saját eszközök” között találod.'):'Mentve.','ok')"""),
 ("""'Saved. Close the workshop to find it in the tools card.'""", """'Mentve. Zárd be a műhelyt: az eszközkártyán találod.'"""),
 ("""ask('Delete this tool? This cannot be undone.','Delete',()=>{""", """ask('Törlöd ezt az eszközt? Ez nem vonható vissza.','Törlés',()=>{"""),
 ("""tlBuild();\n },'Keep');""", """tlBuild();\n },'Megtartom');"""),
 ("""TW.chk=C;$('twt').textContent='Stop';twSay('Preparing sample positions…');""", """TW.chk=C;$('twt').textContent='Leállítás';twSay('Mintaállások előkészítése…');"""),
 ("""twSay('Running sample '+(k+1)+' of '+S.length+'…');""", """twSay((k+1)+'. minta futtatása ('+S.length+' közül)…');"""),
 ("""TW.chk=null;$('twt').textContent='Check';""", """TW.chk=null;$('twt').textContent='Ellenőrzés';"""),
 ("""if(C.stop){twSay('Check stopped.');return}""", """if(C.stop){twSay('Ellenőrzés leállítva.');return}"""),
 ("""<tr><th>Board</th><th>Swaps made</th><th>Input</th><th>Result</th><th>Steps</th></tr>""", """<tr><th>Tábla</th><th>Cserék eddig</th><th>Bemenet</th><th>Eredmény</th><th>Lépések</th></tr>"""),
 ("""r.tiles.length+(r.tiles.length==1?' tile lit':' tiles lit')""", """r.tiles.length+' mező világít'"""),
 ("""fs(r.steps||0)+' of '+fs(tlBudget(x.n))""", """fs(r.steps||0)+' / '+fs(tlBudget(x.n))"""),
 ("""h+='<p class="pfx">Most steps: 7×7 '+fs(maxS[7])+' of 0.5 M, 8×8 '+fs(maxS[8])+' of 0.7 M, 9×9 '+fs(maxS[9])+' of 1 M.</p>';""",
  """h+='<p class="pfx">Legtöbb lépés: 7×7 '+fs(maxS[7])+' / 0,5 M, 8×8 '+fs(maxS[8])+' / 0,7 M, 9×9 '+fs(maxS[9])+' / 1 M.</p>';"""),
 ("""twSay(probs?probs+(probs==1?' sample had a problem.':' samples had a problem.'):'No problems found in the samples.',probs?'bad':'ok');""",
  """twSay(probs?probs+' mintánál volt probléma.':'A mintákban nem volt probléma.',probs?'bad':'ok');"""),
 ("""twSay('Example loaded: '+x.textContent+'. Change it, give it a name and save it as your own.')""", """twSay('Példa betöltve: '+x.textContent+'. Módosítsd, adj neki nevet, és mentsd el sajátként.')"""),
 ("""ask('Replace your code with this example?','Replace',go,'Keep mine')""", """ask('Lecseréled a kódodat erre a példára?','Csere',go,'Megtartom a sajátomat')"""),
 ('aria-label="Tool workshop"', 'aria-label="Eszközműhely"'),
 ("const fs=n=>n>=1e6?(n/1e6).toFixed(2)+' M':", "const fs=n=>n>=1e6?(n/1e6).toFixed(2).replace('.',',')+' M':"),
]
for o, n in TW: P(o, n)


# ---------- game modes and stars ----------
GM = [
 ('<div class="lbl gol">Start the game</div>', '<div class="lbl gol">Játék indítása</div>'),
 ('<span>All tools<i class="gst">', '<span>Minden eszköz<i class="gst">'),
 ('<span>One tool<i class="gst">', '<span>Egy eszköz<i class="gst">'),
 ('<span>No tools<i class="gst">', '<span>Eszközök nélkül<i class="gst">'),
 ("""'<p><b>One tool</b></p><p>Choose the one tool you will use in this game in the tools panel on the right. The board is created after your choice.</p>'""",
  """'<p><b>Egy eszköz</b></p><p>Válaszd ki a jobb oldali eszközpanelen azt az egy eszközt, amelyet ebben a játékban használsz. A tábla a választásod után készül el.</p>'"""),
 ("""'<p><b>Creating board...</b></p>'""", """'<p><b>Tábla készül...</b></p>'"""),
 ("""'<p class="tlc">Choose the one tool you will use in this game.</p>'""", """'<p class="tlc">Válaszd ki azt az egy eszközt, amelyet ebben a játékban használsz.</p>'"""),
 ("""'<div class="rts">Won with undo, so no stars this time.</div>'""", """'<div class="rts">Visszavonással nyertél, így most nincs csillag.</div>'"""),
 ("""const nm=['','Bronze','Silver','Gold'][r.n];""", """const nm=['','Bronz','Ezüst','Arany'][r.n];"""),
 ("""(r.prev?' – new best!':' – your first stars against '+LV[mode]+'!'):' – your best: '+starsTxt(r.prev))""",
  """(r.prev?' – új legjobb!':' – az első csillagaid '+LV[mode]+' ellen!'):' – a legjobbad: '+starsTxt(r.prev))"""),
 ("""'<span class="str" aria-label="'+n+' of 3 stars">'""", """'<span class="str" aria-label="'+n+' csillag a 3-ból">'"""),
 ("""note=LV[mode]+'’s strategy is now in the menu.'""", """note=LV[mode]+' stratégiája mostantól megtalálható a menüben.'"""),
 ("""(mode<6?'New opponent unlocked: '+LV[mode+1]+'.':'Congratulations, you beat the last opponent!')""", """(mode<6?'Új ellenfél feloldva: '+LV[mode+1]+'.':'Gratulálunk, legyőzted az utolsó ellenfelet!')"""),
 ("""<span class="sgt">Beat the previous opponent to unlock</span>""", """<span class="sgt">Feloldás: győzd le az előzőt</span>"""),
]
for o, n in GM: P(o, n)

# ---------- the tools card on narrow screens ----------
MC = [
 ("sd:'Lights up the tiles your opponent could claim with a winning swap.'", "sd:'Megmutatja azokat a mezőket, amelyeket az ellenfél egy nyerő cserével elfoglalna.'"),
 ("sd:'Lights up the two tiles of your swap that claims the most new tiles.'", "sd:'Megmutatja annak a cserédnek a két mezőjét, amely a legtöbb új mezőt foglalja el.'"),
 ("sd:'Lights up the tiles up to 4 steps away that a road stepping by 1 could connect with your tile.'", "sd:'Megmutatja a legfeljebb 4 lépésnyire lévő mezőket, amelyeket 1-esével lépő út összeköthet a meződdel.'"),
 ("sd:'Lights up the tiles that a swap of the two tiles would claim for you.'", "sd:'Megmutatja, mely mezőket foglalná el neked a két mező cseréje.'"),
 ("sd:'Lights up the free tiles that, swapped with your tile, would claim something for you.'", "sd:'Megmutatja azokat a szabad mezőket, amelyekkel a meződet felcserélve valamit elfoglalnál.'"),
 ("sd:'Lights up the ends of roads (either player) that can still grow.'", "sd:'Megmutatja azoknak az utaknak a végét (bármelyik játékosét), amelyek még nőhetnek.'"),
 ("""x.inp==1?(x.any?'Select a tile':'Select a free tile'):x.inp==2?(x.any?'Select two tiles':'Select two free tiles'):''""",
  """x.inp==1?(x.any?'Válassz egy mezőt':'Válassz egy szabad mezőt'):x.inp==2?(x.any?'Válassz két mezőt':'Válassz két szabad mezőt'):''"""),
 ("""{name:'My custom tool',sd:'Make your own tool in the tool workshop.',""", """{name:'Saját eszköz',sd:'Készíts saját eszközt az eszközműhelyben.',"""),
 
 
 
 ("""'<p>The board is created after you choose a tool.</p>'""", """'<p>A tábla az eszköz kiválasztása után készül el.</p>'"""),
 ('role="region" aria-label="Tools"', 'role="region" aria-label="Eszközök"'),
 ('aria-label="Close the tools"', 'aria-label="Eszközök bezárása"'),
 ("""'<div class="tld">Your tools</div>'""", """'<div class="tld">Saját eszközök</div>'"""),
 ("""tkSay('Tap to choose this tool','Click to choose this tool')""", """tkSay('Koppints, hogy ezt az eszközt válaszd','Kattints, hogy ezt az eszközt válaszd')"""),
 ("""tkSay('Tap to open the tool workshop','Click to open the tool workshop')""", """tkSay('Koppints az eszközműhely megnyitásához','Kattints az eszközműhely megnyitásához')"""),
 ("""tkSay('Tap to turn on','Click to turn on')""", """tkSay('Koppints a bekapcsoláshoz','Kattints a bekapcsoláshoz')"""),
 ('aria-label="Previous tool"', 'aria-label="Előző eszköz"'),
 ('aria-label="Next tool"', 'aria-label="Következő eszköz"'),
 ('id="tcb" hidden>Tools</button>', 'id="tcb" hidden>Eszközök</button>'),
]
for o, n in MC: P(o, n)
P('aria-label="Edit this tool" title="Edit this tool"', 'aria-label="Az eszköz szerkesztése" title="Az eszköz szerkesztése"', 2)


# ---------- GAME: parts that were hidden in the lab (Two players, online play, profile, bot workshop) and the new settings layer ----------
GX = [
 # menu and online screens
 ('id="m0"><span>Two players</span>', 'id="m0"><span>Két játékos</span>'),
 ('id="m2">Play a friend online</button>', 'id="m2">Játék egy baráttal online</button>'),
 ('id="mk">Create a game</button><div class="or">or</div>', 'id="mk">Új játék létrehozása</button><div class="or">vagy</div>'),
 ('placeholder="CODE" aria-label="Room code"', 'placeholder="KÓD" aria-label="Szobakód"'),
 ('id="jn">Join</button>', 'id="jn">Belépés</button>'),
 ('id="onote">Online play is coming soon.</div>', 'id="onote"></div>'),
 ('<button id="ob">← Menu</button>', '<button id="ob">← Menü</button>'),
 ('style="align-self:center">Online friend</div><div class="lbl" style="align-self:center">Room code</div>', 'style="align-self:center">Online barát</div><div class="lbl" style="align-self:center">Szobakód</div>'),
 ('id="cpy">Copy link</button><button class="n" id="shr">Share</button>', 'id="cpy">Link másolása</button><button class="n" id="shr">Megosztás</button>'),
 ('id="cnl">Cancel</button>', 'id="cnl">Mégse</button>'),
 ('style="align-self:center">Joining game</div>', 'style="align-self:center">Csatlakozás a játékhoz</div>'),
 ('id="jbk" hidden>Menu</button>', 'id="jbk" hidden>Menü</button>'),
 ('id="rmb">Rematch</button>', 'id="rmb">Visszavágó</button>'),
 ("$('cont').textContent='Continue: online game '", "$('cont').textContent='Folytatás: online játék '"),
 ('aria-label="Your profile" title="Your profile"', 'aria-label="Profilod" title="Profilod"'),
 ('aria-label="Your profile"><button class="n" id="pfx"', 'aria-label="Profilod"><button class="n" id="pfx"'),
 ('aria-label="Bot workshop"', 'aria-label="Botműhely"'),
 # settings layer
 ('aria-label="Settings" title="Settings"', 'aria-label="Beállítások" title="Beállítások"'),
 ('<div id="stp" hidden role="region" aria-label="Settings">', '<div id="stp" hidden role="region" aria-label="Beállítások">'),
 ('<span class="stl">Colour scheme</span>', '<span class="stl">Színséma</span>'),
 ('<span class="stl">Road connector</span>', '<span class="stl">Útösszekötő</span>'),
 ('<span class="stl">Language</span>', '<span class="stl">Nyelv</span>'),
 ('<span class="stl">Copy game log</span>', '<span class="stl">Játéknapló másolása</span>'),
 ('<span class="stl">Copy tool log</span>', '<span class="stl">Eszköznapló másolása</span>'),
 ("const TABS=['Round','Square','Triangle','None'];", "const TABS=['Kerek','Szögletes','Háromszög','Nincs'];"),
 ("{name:'Grey',", "{name:'Szürke',"),
 ("{name:'Green',", "{name:'Zöld',"),
 ("{name:'Plain',", "{name:'Egyszínű',"),
 ("$('logc').textContent='Copy';try{p.scrollIntoView", "$('logc').textContent='Másolás';try{p.scrollIntoView"),
 # How to play: the tools line
 ('<li>Against the computer you can use tools that light up tiles: in the panel on the right, or with the yellow Tools button on a phone. Choose all tools, one tool or none before the game; a win without undo earns ★, ★★ or ★★★.</li>',
  '<li>A gép ellen eszközöket használhatsz, amelyek mezőket emelnek ki: a jobb oldali panelen, telefonon a sárga Eszközök gombbal. A játék előtt válassz: minden eszköz, egy eszköz vagy egy sem; a visszavonás nélküli győzelem ★, ★★ vagy ★★★ csillagot ér.</li>'),
 # online play
 ("e.onerror=()=>no({msg:'Could not load the online service. Check your internet connection and try again.'})", "e.onerror=()=>no({msg:'Nem sikerült betölteni az online szolgáltatást. Ellenőrizd az internetkapcsolatot, és próbáld újra.'})"),
 ("return 'The server refused this action ('+c+'). The database rules may not be set up yet.';", "return 'A szerver elutasította ezt a műveletet ('+c+'). Lehet, hogy az adatbázis-szabályok még nincsenek beállítva.';"),
 ("return 'Could not connect. Check your internet connection and try again. ('+c+')';", "return 'Nem sikerült csatlakozni. Ellenőrizd az internetkapcsolatot, és próbáld újra. ('+c+')';"),
 ("$('onote').textContent='Connecting…'", "$('onote').textContent='Csatlakozás…'"),
 ("throw {msg:'No game with this code. Check the letters.'}", "throw {msg:'Nincs játék ezzel a kóddal. Ellenőrizd a betűket.'}"),
 ("throw {msg:'This game has ended or expired. Start a new one from the menu.'}", "throw {msg:'Ez a játék véget ért vagy lejárt. Indíts újat a menüből.'}"),
 ("throw {msg:'This game was started with a different version of 12321 (the rules differ). Reload the page; if that does not help, start a new game from the menu.'}",
  "throw {msg:'Ezt a játékot a 12321 egy másik változatával indították (eltérnek a szabályok). Töltsd újra az oldalt; ha ez nem segít, indíts új játékot a menüből.'}"),
 ("This game already has two players.", "Ebben a játékban már két játékos van.", 2),
 ("$('status').innerHTML=turn==net.seat?'<b>Your move</b>':`Waiting for <span class=\"${turn==1?'rt':'bt'}\">${name(turn)}</span>…`;",
  "$('status').innerHTML=turn==net.seat?'<b>Te lépsz</b>':`Várakozás: <span class=\"${turn==1?'rt':'bt'}\">${name(turn)}</span>…`;"),
 ("k=='ud'?(net?'n/a':", "k=='ud'?(net?'–':"),
 ("menuNote('This game was cancelled.')", "menuNote('Ezt a játékot törölték.')"),
 ("' joined. The game starts…'", "' csatlakozott. Indul a játék…'"),
 ("'<span class=\"dot\"></span>Waiting for your friend…'", "'<span class=\"dot\"></span>Várakozás a barátodra…'"),
 ("info='You are '+name(n.seat)+'. '+(first==n.seat?'You move first.':name(first)+' moves first.')+(g>0&&first==n.seat?' (the loser starts)':'');",
  "info='Te vagy a '+name(n.seat)+'. '+(first==n.seat?'Te kezdesz.':name(first)+' kezd.')+(g>0&&first==n.seat?' (a vesztes kezd)':'');"),
 ("info='Your move could not be sent ('+(e.code||'error')+'). The game was reloaded.'", "info='A lépésedet nem sikerült elküldeni ('+(e.code||'hiba')+'). A játékot újratöltöttük.'"),
 ("$('w1').textContent='Online friend · room '+n.code;", "$('w1').textContent='Online barát · szoba: '+n.code;"),
 ("+' · you are '+name(n.seat)+' · '", "+' · te vagy a '+name(n.seat)+' · '"),
 ("${name(opp)} ${here?'online':'away'}`:'<b>Reconnecting…</b>'", "${name(opp)} ${here?'online':'nincs itt'}`:'<b>Újracsatlakozás…</b>'"),
 ("n.vote?'Waiting for '+name(opp)+'…':'Rematch'", "n.vote?'Várakozás: '+name(opp)+'…':'Visszavágó'"),
 ("name(opp)+' wants a rematch'", "name(opp)+' visszavágót szeretne'"),
 ("$('info').textContent='Invite link copied.'},()=>{prompt('Copy the invite link:',u)}", "$('info').textContent='A meghívó link kimásolva.'},()=>{prompt('Másold ki a meghívó linket:',u)}"),
 ("text:'Play 12321 with me!'", "text:'Játssz velem 12321-et!'"),
 # profile
 ("no({msg:'The server did not answer. Check your internet connection and try again.'})", "no({msg:'A szerver nem válaszolt. Ellenőrizd az internetkapcsolatot, és próbáld újra.'})"),
 ("pfNote='Your saved progress was deleted (on this or another device), so a new profile was started.'", "pfNote='A mentett előrehaladásodat törölték (ezen vagy egy másik eszközön), ezért új profil indult.'"),
 ("const MN=(m,g)=>m==0?'Two players':m==7?'Online friend':m==CBM?'Your bot'+(g&&g.bn?' “'+g.bn+'”':''):LV[m]||'Computer';",
  "const MN=(m,g)=>m==0?'Két játékos':m==7?'Online barát':m==CBM?'Saját bot'+(g&&g.bn?' „'+g.bn+'”':''):LV[m]||'Gép';"),
 ("if(!g.w)return g.e=='a'?'Stopped':'Draw';\n if(g.m==0)return (g.w==1?'Red':'Blue')+' won';\n return g.w==g.me?'Won':'Lost';",
  "if(!g.w)return g.e=='a'?'Leállítva':'Döntetlen';\n if(g.m==0)return (g.w==1?'Piros':'Kék')+' nyert';\n return g.w==g.me?'Győzelem':'Vereség';"),
 ("const ENDT={c:'sides connected',s:'setup swap lost',l:'last tile claimed',f:'bot broke the rules',a:'stopped, no winner',x:'no swaps left'};",
  "const ENDT={c:'oldalak összekötve',s:'előkészítő csere szabály',l:'utolsó mező elfoglalva',f:'a bot megszegte a szabályokat',a:'leállítva, nincs győztes',x:'nem maradt csere'};"),
 ("let h='<h2>Your profile</h2>';", "let h='<h2>Profilod</h2>';"),
 ("'<p class=\"pfw\">The server cannot be reached right now. Your progress is kept on this device and will be saved when the connection is back.</p>'",
  "'<p class=\"pfw\">A szerver most nem érhető el. Az előrehaladásod ezen az eszközön megmarad, és elmentjük, amint újra lesz kapcsolat.</p>'"),
 ("h+='<p class=\"pfw\">Saving…</p>';", "h+='<p class=\"pfw\">Mentés…</p>';"),
 ("h+='<h3>Name</h3><div class=\"pfr\"><input type=\"text\" id=\"pfn\"", "h+='<h3>Név</h3><div class=\"pfr\"><input type=\"text\" id=\"pfn\""),
 ('aria-label="Display name" autocomplete="off"><button class="n" id="pfns">Save</button>', 'aria-label="Megjelenített név" autocomplete="off"><button class="n" id="pfns">Mentés</button>'),
 ("3–20 characters: letters, numbers, spaces, - _ . It doesn’t have to be unique, it is only a display name.", "3–20 karakter: betűk, számok, szóköz, - _ . Nem kell egyedinek lennie, ez csak egy megjelenített név."),
 ("<h3>Your save code</h3><p class=\"pfx\">Your progress (unlocked opponents and game history) is stored under this code. Keep it somewhere safe, for example in a password manager or on paper. Enter it on another device or browser to continue there, or here after clearing your browser data. Anyone with the code can see and change your progress, so don’t share it. A lost code can’t be recovered.</p>",
  "<h3>Mentési kódod</h3><p class=\"pfx\">Az előrehaladásod (feloldott ellenfelek és játékelőzmények) ezen a kódon van tárolva. Tartsd biztonságos helyen, például jelszókezelőben vagy papíron. Írd be egy másik eszközön vagy böngészőben, hogy ott folytasd, vagy itt, ha törölted a böngésző adatait. Aki ismeri a kódot, látja és módosíthatja az előrehaladásodat, ezért ne add oda senkinek. Az elveszett kód nem állítható vissza.</p>"),
 ('id="pfcc">Copy</button>', 'id="pfcc">Másolás</button>'),
 ('id="pfcs">Show</button>', 'id="pfcs">Mutasd</button>'),
 ('<h3>I already have a save code</h3>', '<h3>Már van mentési kódom</h3>'),
 ('aria-label="Save code" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"><button class="n" id="pfiu">Use it</button>', 'aria-label="Mentési kód" autocomplete="off" autocapitalize="off" autocorrect="off" spellcheck="false"><button class="n" id="pfiu">Ezt használom</button>'),
 ("This device then continues with that code. The current code is forgotten here, so copy it first if it holds progress you want to keep.",
  "Ez az eszköz ezután azzal a kóddal folytatja. A mostani kódot itt elfelejti, ezért előbb másold ki, ha olyan előrehaladás tartozik hozzá, amit meg akarsz tartani."),
 ("h+='<h3>Statistics</h3>';", "h+='<h3>Statisztika</h3>';"),
 ("<tr><th>Opponent</th><th>Games</th><th>Won</th><th></th></tr>", "<tr><th>Ellenfél</th><th>Játék</th><th>Nyert</th><th></th></tr>"),
 ("!pfAvail(k)?'locked':pfClean(k)?'won without undo':pfWon(k)?'strategy unlocked':''", "!pfAvail(k)?'zárolva':pfClean(k)?'visszavonás nélkül nyert':pfWon(k)?'stratégia feloldva':''"),
 ("h+='<tr><td>Online friend</td>", "h+='<tr><td>Online barát</td>"),
 ("h+='<tr><td>Two players</td>", "h+='<tr><td>Két játékos</td>"),
 ("h+='<h3>Game history</h3>';", "h+='<h3>Játékelőzmények</h3>';"),
 ("No finished games yet.", "Még nincs befejezett játék."),
 ("(g.sw==1?' swap':' swaps')+(g.ud>0?' · '+g.ud+(g.ud==1?' undo':' undos'):'')", "' csere'+(g.ud>0?' · '+g.ud+' visszavonás':'')"),
 ('id="pfha">Show all \'+G.length+\' games</button>', 'id="pfha">Mind a(z) \'+G.length+\' játék mutatása</button>'),
 ("h+='<h3>Download for analysis</h3>';", "h+='<h3>Letöltés elemzéshez</h3>';"),
 ('aria-label="How many games"><option value="10">Last 10 games</option><option value="25">Last 25 games</option><option value="0">All \'+nx+\' games</option></select><button class="n" id="pfdt">Text file</button><button class="n" id="pfdj">JSON file</button>',
  'aria-label="Hány játék"><option value="10">Az utolsó 10 játék</option><option value="25">Az utolsó 25 játék</option><option value="0">Mind a(z) \'+nx+\' játék</option></select><button class="n" id="pfdt">Szövegfájl</button><button class="n" id="pfdj">JSON-fájl</button>'),
 (' Put the rulebook at the top of the text file</label>', ' A szabálykönyv kerüljön a szövegfájl elejére</label>'),
 ("Finish a game to download it.", "Fejezz be egy játékot, hogy letölthesd."),
 ("The <b>text file</b> is best for reading and for giving to an AI chatbot. The <b>JSON file</b> holds the same data for building your own tool. The <a href=\"#\" id=\"pfrb\">analysis rulebook</a> explains the rules and the files exactly; a chatbot needs it to understand your games.'+(old>0?' '+old+(old==1?' older game was':' older games were')+' saved before this download existed and cannot be included.':'')",
  "A <b>szövegfájl</b> olvasásra és AI chatbotnak való átadásra a legjobb. A <b>JSON-fájl</b> ugyanezeket az adatokat tartalmazza saját eszköz építéséhez. Az <a href=\"#\" id=\"pfrb\">elemzési szabálykönyv</a> (angolul) pontosan leírja a szabályokat és a fájlokat; egy chatbotnak szüksége van rá, hogy megértse a játékaidat. A letöltött fájlok angol nyelvűek.'+(old>0?' '+old+' régebbi játék még a letöltés bevezetése előtt mentődött, ezek nem kerülhetnek bele.':'')"),
 ('<h3>Leave or delete</h3><div class="pfr2"><button class="n" id="pfff">Forget this device</button><button class="n pfd" id="pfdd">Delete my data</button></div>',
  '<h3>Kilépés vagy törlés</h3><div class="pfr2"><button class="n" id="pfff">Eszköz elfelejtése</button><button class="n pfd" id="pfdd">Adataim törlése</button></div>'),
 ("<b>Forget this device</b> removes the save code from this browser only. Your progress stays on the server, and you can come back with your code.<br><b>Delete my data</b> deletes your name, your save code and your game history on all devices.",
  "Az <b>Eszköz elfelejtése</b> csak ebből a böngészőből törli a mentési kódot. Az előrehaladásod a szerveren marad, és a kódoddal visszatérhetsz.<br>Az <b>Adataim törlése</b> minden eszközön törli a neved, a mentési kódod és a játékelőzményeidet."),
 ("<h3>What is stored</h3><p class=\"pfx\">Under your save code: your display name, which computer opponents you have beaten, and your finished games. Separately, every game is logged anonymously so that the game itself can be studied and improved; these logs carry a random player number that groups your games together but is linked to nothing else. If you delete your data, your name, save code and profile are deleted; the anonymous game logs are kept.</p>",
  "<h3>Mit tárolunk</h3><p class=\"pfx\">A mentési kódod alatt: a megjelenített neved, hogy mely gépi ellenfeleket győzted le, és a befejezett játékaidat. Ettől külön minden játékot névtelenül naplózunk, hogy magát a játékot tanulmányozni és fejleszteni lehessen; ezek a naplók egy véletlen játékosszámot tartalmaznak, amely összefogja a játékaidat, de semmi máshoz nem kapcsolódik. Ha törlöd az adataidat, a neved, a mentési kódod és a profilod törlődik; a névtelen játéknaplók megmaradnak.</p>"),
 ("pfSay('n','Use 3–20 letters, numbers, spaces or - _ .')", "pfSay('n','3–20 betű, szám, szóköz vagy - _ . használható.')"),
 ("pfSay('n','That is already your name.')", "pfSay('n','Már ez a neved.')"),
 ("pfMsg.n='Name saved.'", "pfMsg.n='Név mentve.'"),
 ("pfSay('c','Copied.'),()=>{prompt('Copy your save code:',c)}", "pfSay('c','Kimásolva.'),()=>{prompt('Másold ki a mentési kódodat:',c)}"),
 ("pfSay('i','That is not a save code. It has 8 letters and digits, and capital and small letters count as different, like aB3dE7gH.')", "pfSay('i','Ez nem mentési kód. 8 betűből és számjegyből áll, a nagy- és kisbetű különbözik, például aB3dE7gH.')"),
 ("pfNote='Your save code is now shorter: 8 characters. You find it in your profile.'", "pfNote='A mentési kódod most rövidebb: 8 karakter. A profilodban találod.'"),
 ('placeholder="8 characters"', 'placeholder="8 karakter"'),
 ("pfSay('i','This is already the code of this device.')", "pfSay('i','Ez már ennek az eszköznek a kódja.')"),
 ("pfSay('i','Checking…')", "pfSay('i','Ellenőrzés…')"),
 ("pfSay('i','No profile was found with this code. Check the letters.')", "pfSay('i','Nincs profil ezzel a kóddal. Ellenőrizd a betűket.')"),
 ("ask(has?'Switch to this save code? Your current progress ('+n+(n==1?' game':' games')+') stays under your current code '+PF.code+', which will be forgotten on this device. Copy it first if you want to keep it.':'Switch to this save code?','Switch',",
  "ask(has?'Átváltasz erre a mentési kódra? A mostani előrehaladásod ('+n+' játék) a mostani kódod alatt marad ('+PF.code+'), amelyet ez az eszköz elfelejt. Előbb másold ki, ha meg akarod tartani.':'Átváltasz erre a mentési kódra?','Átváltás',"),
 ("pfMsg={i:'Done. This device now uses the code you entered.'}", "pfMsg={i:'Kész. Ez az eszköz most a megadott kódot használja.'}"),
 ("ask('Forget the save code on this device? Your progress stays on the server, and you can come back by entering your code. Without the code it is lost. Copy it first: '+PF.code,'Forget',()=>pfReset(''),'Cancel')",
  "ask('Elfelejted a mentési kódot ezen az eszközön? Az előrehaladásod a szerveren marad, és a kódod megadásával visszatérhetsz. Kód nélkül elvész. Előbb másold ki: '+PF.code,'Elfelejtés',()=>pfReset(''),'Mégse')"),
 ("ask('Delete your data? Your name, your save code and your game history are deleted on all devices. This cannot be undone.','Delete',",
  "ask('Törlöd az adataidat? A neved, a mentési kódod és a játékelőzményeid minden eszközön törlődnek. Ez nem vonható vissza.','Törlés',"),
 ("pfSay('d','Deleting…')", "pfSay('d','Törlés…')"),
 ("pfSay('d','Nothing was deleted: '", "pfSay('d','Semmi sem törlődött: '"),
 ("pfMsg={d:'Your data was deleted. This device now has a new, empty profile.'}", "pfMsg={d:'Az adataid törlődtek. Ennek az eszköznek most új, üres profilja van.'}"),
 # bot workshop
 ("const L=e.line?' on line '+e.line:'';", "const L=e.line?' ('+e.line+'. sor)':'';"),
 ("return 'The code has an error'+L+': '+e.message+(/syntax|parser error|unexpected/i.test(e.message)?' Check the brackets and quotes on or just before that line.':'');",
  "return 'Hiba van a kódban'+L+': '+e.message+(/syntax|parser error|unexpected/i.test(e.message)?' Nézd át a zárójeleket és az idézőjeleket abban a sorban vagy közvetlenül előtte.':'');"),
 ("return 'The code must define a function named bot.';", "return 'A kódnak tartalmaznia kell egy bot nevű függvényt.';"),
 ("' Code outside functions runs once when the bot starts; keep it short.'", "' A függvényeken kívüli kód egyszer fut le, amikor a bot elindul; legyen rövid.'"),
 ("return 'Bots cannot run in this browser: '+e.message;", "return 'Ebben a böngészőben nem futhatnak botok: '+e.message;"),
 ("if(e.kind=='error')return 'Error'+L+': '+e.message;", "if(e.kind=='error')return 'Hiba'+L+': '+e.message;"),
 ("k.textContent=(b/1024).toFixed(1)+' KB of 50 KB';", "k.textContent=(b/1024).toFixed(1)+' KB / 50 KB';"),
 ("n0:b?cbName(b):'My custom bot'", "n0:b?cbName(b):'Saját bot'"),
 ("name:name||'My custom bot'", "name:name||'Saját bot'"),
 ("data-b=\"${esc(b.id)}\">edit</a>", "data-b=\"${esc(b.id)}\">szerkesztés</a>"),
 ("<input type=\"radio\" disabled>My custom bot</label><a href=\"#\" class=\"sg\" data-b=\"\">create</a>", "<input type=\"radio\" disabled>Saját bot</label><a href=\"#\" class=\"sg\" data-b=\"\">létrehozás</a>"),
 ("let h='<h2>'+(WS.id?'Edit your bot':'Create a bot')+'</h2>';", "let h='<h2>'+(WS.id?'A botod szerkesztése':'Bot készítése')+'</h2>';"),
 ("h+='<h3>Name</h3><div class=\"pfr\"><input type=\"text\" id=\"bwn\"", "h+='<h3>Név</h3><div class=\"pfr\"><input type=\"text\" id=\"bwn\""),
 ('aria-label="Bot name"', 'aria-label="A bot neve"'),
 ("h+='<h3>Code</h3><p class=\"pfx\">Your code must define <b>function bot(state)</b> and return the swap to play, <b>[a, b]</b>. In a game against you it plays Blue and you play Red.</p>'",
  "h+='<h3>Kód</h3><p class=\"pfx\">A kódodnak egy <b>function bot(state)</b> függvényt kell tartalmaznia, amely visszaadja a megjátszandó cserét: <b>[a, b]</b>. Ellened Kékkel játszik, te Pirossal.</p>'"),
 ("<ul class=\"pfx bwl\"><li><b>Code size:</b> at most 50 KB.</li><li><b>Thinking:</b> at most 100 million steps per move, the same on every device. Every function call and every round of a loop is a step; the game’s helpers and some built-ins count by the work they do. game.steps() tells your bot how many it has used.</li><li><b>An illegal answer or an error</b> loses the game at once.</li><li><b>Using the whole step budget</b> ends the game with no winner. So does stopping a bot that takes longer than 30 seconds.</li></ul>",
  "<ul class=\"pfx bwl\"><li><b>Kódméret:</b> legfeljebb 50 KB.</li><li><b>Gondolkodás:</b> lépésenként legfeljebb 100 millió számítási lépés, minden eszközön ugyanannyi. Minden függvényhívás és minden ciklusmenet egy lépés; a játék segédfüggvényei és néhány beépített függvény az elvégzett munka szerint számít. A game.steps() megmondja a botnak, mennyit használt el.</li><li><b>Szabálytalan válasz vagy hiba</b> esetén a bot azonnal elveszíti a játékot.</li><li><b>A teljes lépéskeret elhasználása</b> győztes nélkül fejezi be a játékot. Ugyanez történik, ha leállítasz egy botot, amely 30 másodpercnél tovább gondolkodik.</li></ul>"),
 ("<p class=\"pfx\"><b>Download for a chatbot</b> gives you the full bot guide and rulebook to read or to give to an AI chatbot.</p>",
  "<p class=\"pfx\">A <b>Letöltés chatbotnak</b> gomb a teljes bot-útmutatót és szabálykönyvet adja (angolul), elolvasásra vagy AI chatbotnak.</p>"),
 ('aria-label="Bot code"', 'aria-label="A bot kódja"'),
 ("<span>Examples: <a href=\"#\" class=\"bwx\" data-x=\"starter\">starter</a>", "<span>Példák: <a href=\"#\" class=\"bwx\" data-x=\"starter\">kezdő</a>"),
 ('<button class="n bwg" id="bws">Save</button><button class="n" id="bwt">Check</button><button class="n" id="bwy">Copy</button><button class="n" id="bwm">Import</button><button class="n" id="bwd">Download for a chatbot</button>\'+(WS.id?\'<button class="n pfd" id="bwdel">Delete</button>\'',
  '<button class="n bwg" id="bws">Mentés</button><button class="n" id="bwt">Ellenőrzés</button><button class="n" id="bwy">Másolás</button><button class="n" id="bwm">Importálás</button><button class="n" id="bwd">Letöltés chatbotnak</button>\'+(WS.id?\'<button class="n pfd" id="bwdel">Törlés</button>\''),
 ("<p class=\"pfx\"><b>Save</b> only needs code that loads and defines bot. <b>Check</b> plays one game of your bot against itself on the board size chosen in the menu ('+sz+'×'+sz+') and reports illegal answers, errors, steps and thinking time. Your bots are kept in this browser only.</p>",
  "<p class=\"pfx\">A <b>Mentés</b>hez elég, ha a kód betöltődik és tartalmazza a bot függvényt. Az <b>Ellenőrzés</b> egy játékot játszat a botoddal önmaga ellen a menüben választott táblaméreten ('+sz+'×'+sz+'), és jelzi a szabálytalan válaszokat, a hibákat, a lépésszámot és a gondolkodási időt. A botjaid csak ebben a böngészőben vannak tárolva.</p>"),
 ("ask(WS.id?'Close without saving? Your changes will be lost.':'Close without saving? This bot will not be kept.','Close',()=>wsClose(true),'Stay')",
  "ask(WS.id?'Bezárod mentés nélkül? A módosításaid elvesznek.':'Bezárod mentés nélkül? Ez a bot nem marad meg.','Bezárás',()=>wsClose(true),'Maradok')"),
 ("wsSay('Wait for the simulation to finish, or cancel it first.','bad')", "wsSay('Várd meg, amíg a szimuláció befejeződik, vagy előbb állítsd le.','bad')", 3),
 ("wsSay('You already have 5 bots. Delete one to make room.','bad')", "wsSay('Már 5 botod van. Törölj egyet, hogy legyen hely.','bad')"),
 ("wsSay('Checking that the code loads…')", "wsSay('Ellenőrzöm, hogy a kód betöltődik-e…')"),
 ("wsSay('Not saved. '+cbErr(e),'bad')", "wsSay('Nincs mentve. '+cbErr(e),'bad')"),
 ("wsSay('Not saved: this browser does not allow the game to store data (private mode or storage is full).','bad')", "wsSay('Nincs mentve: ez a böngésző nem engedi, hogy a játék adatot tároljon (privát mód, vagy megtelt a tárhely).','bad')"),
 ("wsSay(isNew?'Saved. Close the workshop and pick it in the menu to play it.':'Saved.','ok')", "wsSay(isNew?'Mentve. Zárd be a műhelyt, és válaszd ki a menüben, hogy játssz ellene.':'Mentve.','ok')"),
 ("$('bwt').textContent='Stop';wsSay('Creating a '+sz+'×'+sz+' board…');", "$('bwt').textContent='Leállítás';wsSay(sz+'×'+sz+'-es tábla készül…');"),
 ("wsSay('The bot is taking a long time to decide its move. Press Stop to end the check.','bad')", "wsSay('A bot sokáig gondolkodik a lépésén. Az ellenőrzést a Leállítás gombbal fejezheted be.','bad')"),
 ("wsSay('Playing move '+(hist.length+1)+' ('+name(p)+')…');", "wsSay((hist.length+1)+'. lépés ('+name(p)+')…');"),
 ("probs.push('Move '+(hist.length+1)+' ('+name(p)+'): '+cbErr(r));", "probs.push((hist.length+1)+'. lépés ('+name(p)+'): '+cbErr(r));"),
 ("if(wins(t,p))res={w:p,how:'connected the sides'};\n  else if(stk[p]>=CAPL)res={w:3-p,how:'won because '+name(p)+' claimed nothing twice in a row'};\n  else if(!hasMove(t))res={w:p,how:'claimed the last tile'};",
  "if(wins(t,p))res={w:p,how:'nyert: összekötötte az oldalakat'};\n  else if(stk[p]>=CAPL)res={w:3-p,how:'nyert, mert '+name(p)+' kétszer egymás után nem foglalt semmit'};\n  else if(!hasMove(t))res={w:p,how:'nyert: elfoglalta az utolsó mezőt'};"),
 ("if(WS&&WS.chk===C){WS.chk=null;$('bwt').textContent='Check'}", "if(WS&&WS.chk===C){WS.chk=null;$('bwt').textContent='Ellenőrzés'}"),
 ("let h='<h3>Check result</h3><p class=\"pfx\">One game of your bot against itself on '+sz+'×'+sz+' (Red and Blue are two copies of your bot).</p>",
  "let h='<h3>Az ellenőrzés eredménye</h3><p class=\"pfx\">A botod egy játéka önmaga ellen '+sz+'×'+sz+'-es táblán (Piros és Kék a botod két példánya).</p>"),
 ("h+=row('Moves',hist.length)+row('Illegal answers',K.illegal)+row('Errors',K.error)+row('Over the step budget',K.budget);",
  "h+=row('Lépések',hist.length)+row('Szabálytalan válaszok',K.illegal)+row('Hibák',K.error)+row('Lépéskereten túl',K.budget);"),
 ("h+=row('Steps per move',sp.length?'average '+BOTS.fmtSteps(Math.round(sav))+' · largest '+BOTS.fmtSteps(sx[0])+' (move '+sx[1]+', '+(sx[0]/BOTS.BUDGET*100).toFixed(sx[0]<BOTS.BUDGET/100?2:0)+'% of the budget)':'–');",
  "h+=row('Számítási lépések lépésenként',sp.length?'átlag '+BOTS.fmtSteps(Math.round(sav))+' · legtöbb '+BOTS.fmtSteps(sx[0])+' ('+sx[1]+'. lépés, a keret '+(sx[0]/BOTS.BUDGET*100).toFixed(sx[0]<BOTS.BUDGET/100?2:0)+'%-a)':'–');"),
 ("h+=row('Thinking time per move',ms.length?'average '+Math.round(avg)+' ms · slowest '+Math.round(mx[0])+' ms (move '+mx[1]+')':'–');",
  "h+=row('Gondolkodási idő lépésenként',ms.length?'átlag '+Math.round(avg)+' ms · leglassabb '+Math.round(mx[0])+' ms ('+mx[1]+'. lépés)':'–');"),
 ("h+=row('Result',res?name(res.w)+' '+res.how+' after '+hist.length+' swaps':C.stop?'stopped':'unfinished after '+hist.length+' swaps');",
  "h+=row('Eredmény',res?name(res.w)+' '+res.how+', '+hist.length+' csere után':C.stop?'leállítva':'befejezetlen, '+hist.length+' csere után');"),
 ("'<p class=\"pfx\"><b>Problems</b> (the check went on with a random swap each time):<br>'", "'<p class=\"pfx\"><b>Problémák</b> (az ellenőrzés minden alkalommal egy véletlen cserével folytatódott):<br>'"),
 ("'</p><p class=\"pfw\">In a real game, an illegal answer or an error loses the game at once, and using the whole step budget ends it with no winner.</p>'",
  "'</p><p class=\"pfw\">Valódi játékban a szabálytalan válasz vagy a hiba azonnali vereség, a teljes lépéskeret elhasználása pedig győztes nélkül fejezi be a játékot.</p>'"),
 ("h+='<p class=\"pfs\">No problems found.</p>';", "h+='<p class=\"pfs\">Nem találtam problémát.</p>';"),
 ("wsSay(C.stop?'Check stopped.':'Check finished.',", "wsSay(C.stop?'Az ellenőrzés leállt.':'Az ellenőrzés befejeződött.',"),
 ("ask('Delete the bot “'+cbName(b)+'”? Its code is removed from this browser. Keep a copy if you may want it again.','Delete',",
  "ask('Törlöd a(z) „'+cbName(b)+'” botot? A kódja törlődik ebből a böngészőből. Ments el egy másolatot, ha még szükséged lehet rá.','Törlés',"),
 ("  wsClose(true);\n },'Cancel');", "  wsClose(true);\n },'Mégse');"),
 ("wsSay('Code copied.','ok')", "wsSay('Kód kimásolva.','ok')"),
 ("wsSay('Select the code and copy it.')", "wsSay('Jelöld ki a kódot, és másold ki.')"),
 ("wsSay('The '+nm+' example is in the code box. Save to keep it.')", "wsSay('A(z) '+nm+' példa a kódmezőben van. Mentsd el, hogy megmaradjon.')"),
 ("ask('Replace your code with the '+nm+' example?','Replace',go,'Cancel')", "ask('Lecseréled a kódodat a(z) '+nm+' példára?','Csere',go,'Mégse')"),
 ("wsSay('That file is too big for a bot ('+(f.size/1024|0)+' KB).','bad')", "wsSay('Ez a fájl túl nagy egy bothoz ('+(f.size/1024|0)+' KB).','bad')"),
 ("wsSay('Imported '+f.name+'. Save to keep it.')", "wsSay('Importálva: '+f.name+'. Mentsd el, hogy megmaradjon.')"),
 ("wsSay('The file could not be read.','bad')", "wsSay('A fájlt nem sikerült beolvasni.','bad')"),
 ("' (your bot)</option>'", "' (saját bot)</option>'"),
 ("return '<h3>Simulate</h3><p class=\"pfx\">Your saved bot plays Red in a series against another opponent. Each board (start position) is played twice, once with each side moving first; a single game, or the last of 5, has your bot moving first. Nothing is stored: closing the workshop discards the games.</p>'",
  "return '<h3>Szimuláció</h3><p class=\"pfx\">A mentett botod Pirossal játszik egy sorozatot egy másik ellenfél ellen. Minden táblát (kezdőállást) kétszer játszanak le, egyszer az egyik, egyszer a másik fél kezd; egyetlen játékban, illetve 5 közül az utolsóban a botod kezd. Semmi sem tárolódik: a műhely bezárásával a játékok elvesznek.</p>'"),
 ('<label for="bwso">Opponent</label>', '<label for="bwso">Ellenfél</label>'),
 ("'<div class=\"bws\"><span>Board</span><span class=\"bwng\" role=\"group\" aria-label=\"Board size\">'", "'<div class=\"bws\"><span>Tábla</span><span class=\"bwng\" role=\"group\" aria-label=\"Táblaméret\">'"),
 ("'<div class=\"bws\"><span>Games</span><span class=\"bwng\" role=\"group\" aria-label=\"Number of games\">'", "'<div class=\"bws\"><span>Játékok</span><span class=\"bwng\" role=\"group\" aria-label=\"Játékok száma\">'"),
 ('id="bwsr">Start simulation</button>', 'id="bwsr">Szimuláció indítása</button>'),
 ('id="bwsc">Stop simulation</button>', 'id="bwsc">Szimuláció leállítása</button>'),
 ("const SIM_HOW={c:'sides connected',s:'setup swap rule',l:'last tile claimed',f:'the other bot gave an illegal answer or stopped with an error',a:'stopped',x:'unfinished'};",
  "const SIM_HOW={c:'oldalak összekötve',s:'előkészítő csere szabály',l:'utolsó mező elfoglalva',f:'a másik bot szabálytalan választ adott vagy hibával leállt',a:'leállítva',x:'befejezetlen'};"),
 ("pct=(x,n)=>n?x+' of '+n:'–'", "pct=(x,n)=>n?x+' / '+n:'–'"),
 ("return a.length?'average '+BOTS.fmtSteps(Math.round(a.reduce((x,y)=>x+y,0)/a.length))+' · largest '+BOTS.fmtSteps(Math.max(...a)):'–'", "return a.length?'átlag '+BOTS.fmtSteps(Math.round(a.reduce((x,y)=>x+y,0)/a.length))+' · legtöbb '+BOTS.fmtSteps(Math.max(...a)):'–'"),
 ("let h='<h3>'+(final?'Results':'Results so far')+': '+G+' game'+(G>1?'s':'')+' on '+S.cfg.n+'×'+S.cfg.n+'</h3>", "let h='<h3>'+(final?'Eredmények':'Eddigi eredmények')+': '+G+' játék, '+S.cfg.n+'×'+S.cfg.n+'</h3>"),
 ("<span class=\"bwc r\">Red</span>", "<span class=\"bwc r\">Piros</span>"),
 ("<span class=\"bwc b\">Blue</span>", "<span class=\"bwc b\">Kék</span>"),
 ("h+=row('Wins',p=>'<b>'+wins(p)+'</b>')+row('… moving first',p=>pct(wf(p),nf(p)))+row('… moving second',p=>pct(ws(p),G-nf(p)));", "h+=row('Győzelmek',p=>'<b>'+wins(p)+'</b>')+row('… kezdőként',p=>pct(wf(p),nf(p)))+row('… másodikként',p=>pct(ws(p),G-nf(p)));"),
 ("h+=row('Illegal / errors / over budget',p=>isBot(p)?probs(p):'–')+row('Steps per move',p=>isBot(p)?stepsOf(p):'–')+row('Average thinking time',think);",
  "h+=row('Szabálytalan / hiba / kereten túl',p=>isBot(p)?probs(p):'–')+row('Számítási lépések lépésenként',p=>isBot(p)?stepsOf(p):'–')+row('Átlagos gondolkodási idő',think);"),
 ("Average swaps per game: '+(R.reduce((s,r)=>s+r.swaps,0)/G).toFixed(1)+(stopped?' · '+stopped+' game'+(stopped>1?'s':'')+' stopped with no winner':'')",
  "Átlagos csereszám játékonként: '+(R.reduce((s,r)=>s+r.swaps,0)/G).toFixed(1)+(stopped?' · '+stopped+' játék győztes nélkül leállt':'')"),
 ("let t='Board '+(r.pair+1)+' · '+esc(nm(r.first))+' moved first · '+(w?'<b>'+esc(nm(w))+'</b> won: '+SIM_HOW[r.rec.e]:r.rec.e=='a'?'<b>no winner</b>: '+esc(nm(r.res.by))+' '+(r.res.ab=='budget'?'used its whole step budget':'could not run'):'unfinished')+' after '+r.swaps+' swaps';",
  "let t=(r.pair+1)+'. tábla · '+esc(nm(r.first))+' kezdett · '+(w?'<b>'+esc(nm(w))+'</b> nyert: '+SIM_HOW[r.rec.e]:r.rec.e=='a'?'<b>nincs győztes</b>: '+esc(nm(r.res.by))+' '+(r.res.ab=='budget'?'elhasználta a teljes lépéskeretét':'nem tudott futni'):'befejezetlen')+', '+r.swaps+' csere után';"),
 ('id="bwlt">Download current simulation logs (text)</button><button class="n" id="bwlj">Download as JSON</button>', 'id="bwlt">A szimuláció naplóinak letöltése (szöveg)</button><button class="n" id="bwlj">Letöltés JSON-ként</button>'),
 ("wsSay('Wait for the check to finish, or stop it first.','bad')", "wsSay('Várd meg, amíg az ellenőrzés befejeződik, vagy előbb állítsd le.','bad')"),
 ("wsSay(wsDirty()?'The simulation uses the saved code. Your unsaved changes are not included.':'');", "wsSay(wsDirty()?'A szimuláció a mentett kódot használja. A nem mentett módosításaid nincsenek benne.':'');"),
 ("$('bwst').textContent='Starting…';", "$('bwst').textContent='Indítás…';"),
 ("return m<1?' · under a minute left':' · about '+Math.round(m)+' min left'", "return m<1?' · kevesebb mint egy perc van hátra':' · kb. '+Math.round(m)+' perc van hátra'"),
 ("$('bwst').textContent='Game '+(d.gi+1)+' of '+G+(d.board?' · creating a board…':' · move '+d.move)+left();", "$('bwst').textContent=(d.gi+1)+'. játék / '+G+(d.board?' · tábla készül…':' · '+d.move+'. lépés')+left();"),
 ("+' is taking a long time to decide its next move. Press Stop simulation if you want to end the simulation.'", "+' sokáig gondolkodik a következő lépésén. Ha be akarod fejezni a szimulációt, nyomd meg a Szimuláció leállítása gombot.'"),
 ("wsSay('The simulation stopped: '+", "wsSay('A szimuláció leállt: '+"),
 ("wsSay(info.stopped?'Simulation stopped after '+S.res.length+' of '+G+' games.':'Simulation finished: '+G+' game'+(G>1?'s':'')+' in '+(secs<90?secs+' s':Math.round(secs/60)+' min')+'.','ok')",
  "wsSay(info.stopped?'A szimuláció leállt '+S.res.length+' / '+G+' játék után.':'A szimuláció befejeződött: '+G+' játék '+(secs<90?secs+' mp':Math.round(secs/60)+' perc')+' alatt.','ok')"),
]
for gx in GX:
    P(*gx)

open(dst, 'w', encoding='utf-8').write(s)
print('built', dst)
