# Grognard

An engine for *hex-and-counter wargames*, the kind played on a paper map
of hexagons with cardboard counters for regiments and battalions: zones
of control, stacking, a combat results table, supply lines, reinforcements
by turn and victory points for the towns that matter. It's written in
Python and Tk with nothing to install, and everything (the map, the
counters, the icon, the sound) is drawn in code, so there are no image or
sound files. The computer can play either side, or both; two people can
play at one screen.

It's a sibling of the [tilerpgs](../tilerpgs) and of
[blobber](../blobberrpg), and is built the same way: the whole screen is
drawn into one framebuffer in pure Python, and the front end only shows
the result, so a Kivy front end for Android is a few dozen lines. The one
exception is text: the window draws it over the picture in a real font,
so it stays smooth however big the window is (View, Text: pixels brings
back the bitmap font).

There are thirty-six games so far, in four kinds.

Twenty-three are historical battles, from the oldest to the newest:
Carrhae, where the Parthian horse archers shot Crassus's legions to
pieces in 53 BC; Tours, where the Frankish foot stood against the
horsemen of al-Andalus in 732; Hastings, Harold's shield wall on its
ridge against William's archers and knights in 1066; Agincourt, Henry
V's archers behind their stakes and the French men-at-arms struggling
toward them through the mud in 1415; Nagashino, the Takeda horse
charging Nobunaga's matchlocks behind their palisade in 1575; the
smallest, the Severn, a morning's fight in the woods of colonial
Maryland in 1655, sometimes called the last battle of the English Civil
War; Cowpens, Daniel Morgan's trap for Tarleton in 1781; a battle at
sea, Trafalgar, in 1805; Maida, British line against French column on
a plain in Calabria in 1806; a dawn rising in the streets of Belém in
Brazil's war of independence in 1823; Wisconsin Heights, Black Hawk's
rearguard on the bluffs above the Wisconsin River in 1832; the storming
of Chapultepec in the Mexican-American War in 1847; two days of
Gettysburg in 1863, Little Round Top, the fight for the left of the
Union line, and Pickett's Charge, the most famous charge of the
American Civil War; Rorke's Drift, a company of the 24th Foot behind a
wall of mealie bags against the Zulu reserve on the night of
Isandlwana in 1879; San Juan Hill, where Roosevelt and the Rough Riders
went up Kettle Hill outside Santiago de Cuba in 1898; Tanga, where an
Indian army landing in German East Africa in 1914 was beaten by the
askari and by swarms of bees; Belleau Wood, the Marines crossing the
wheat into the machine guns in June 1918; Cork, the National Army's
landing behind the republicans' lines in the Irish Civil War in August
1922; and three from 1944: Drvar,
the SS parachute raid on Tito's headquarters in the mountains of Bosnia
in May; Pegasus Bridge, the glider-borne company holding the bridges
over the Caen Canal and the Orne in the first hours of D-Day; and
Crossroads, Bastogne in December; and the last, Castle Itter, where
American tankers and Wehrmacht soldiers held a castle in the Tyrol
together against the Waffen-SS five days after Hitler's death in
1945.

Four are hypothetical, battles that were planned and never fought: Sea
Lion, the German invasion of Kent and Sussex in September 1940; Cuba,
the American invasion of the island in the missile crisis of October
1962; and two from a Soviet attack on West Germany in November 1983,
the Fulda Gap and the North German Plain.

Six are science fiction: Saltmarsh, a raid in a far-future war of
hovercraft and missile tanks in 2187 that uses the engine's optional
rules for fast mechanized combat; Hollow Station, a mining colony on
the ice in 2290 holding out against creatures that come up out of
burrows until the shuttle lands; Terminator Line, an attack on an
airless moon in 2311 that follows the line of dusk across it; Far
Suns, a game of exploring, settling and conquering a cluster of stars,
where you build your own units; Mandible, two hives of thinking
insects fighting over a valley of grain, where the dead are food too;
and the Quiet, a small Oregon town in 1957 taken over one neighbour at
a time by something that came down in the hills, where nobody knows
who is still themselves.

Three are fantasy: Nightspire, men, elves and dwarves storming a
witch-king's citadel against orcs, trolls, the walking dead and a spell
that turns regiments into sheep; the Ember Road, refugees fleeing
west ahead of a dragon that burns the map as it goes; and Dracula, Van
Helsing and his friends hunting the Count through London in 1893, a
game of hidden movement where the computer keeps his secrets.

```bash
./carrhae
```

```bash
./tours
```

```bash
./hastings
```

```bash
./agincourt
```

```bash
./nagashino
```

```bash
./severn
```

```bash
./cowpens
```

```bash
./trafalgar
```

```bash
./maida
```

```bash
./belem
```

```bash
./heights
```

```bash
./chapultepec
```

```bash
./roundtop
```

```bash
./pickett
```

```bash
./rorkes
```

```bash
./sanjuan
```

```bash
./tanga
```

```bash
./belleau
```

```bash
./cork
```

```bash
./drvar
```

```bash
./pegasus
```

```bash
./crossroads
```

```bash
./itter
```

```bash
./sealion
```

```bash
./cuba
```

```bash
./fulda
```

```bash
./northag
```

```bash
./saltmarsh
```

```bash
./hollow
```

```bash
./terminator
```

```bash
./farsuns
```

```bash
./mandible
```

```bash
./juniper
```

```bash
./nightspire
```

```bash
./emberroad
```

```bash
./dracula
```

If Python reports `No module named '_tkinter'`, install your Python's Tk
package (`brew install python-tk` with Homebrew Python on macOS, or
`sudo apt install python3-tk` on Debian and Ubuntu).

## Historical battles

### Carrhae: Mesopotamia, 53 BC

The oldest battle. Crassus, who shares the rule of Rome with Pompey and
Caesar, has marched seven legions into the open plain east of the
Euphrates. Surena meets him with nine thousand horse archers, a thousand
cataphracts and no infantry at all, and a train of a thousand camels
loaded with arrows.

- **Ten turns** of an hour, from noon. The Parthians move first. The
  Romans start in a square in the middle of the plain, and score each
  step that gets back to the gates of Carrhae at the north edge. Night
  falls at 8 PM: the Parthians can't shoot then and attack two columns
  worse.
- **Horse archers** shoot from 2 hexes away, alone or with the
  cataphracts, and can't be hurt doing it; they shoot into a Roman
  attack too. Each carries three volleys, and fills its quiver again
  at the start of the Parthian turn within 3 hexes of the camels.
  Take the camels and the arrows stop. By day, Roman foot entering a
  hex in range of a horse archer with arrows pays a point more, and
  Roman foot attacking only horse archers lose a column (they ride
  away).
- **The testudo**: a legion that neither moved nor fought in its last
  turn locks its shields, and arrows alone at it lose two columns. But
  cataphracts charging a legion in testudo gain a column, and charging
  anything else in the open gain one too.
- **Winning**: the Parthians score each Roman step, 2 more for each
  eagle (a legion destroyed), 3 for Publius Crassus and 5 for Crassus;
  the Romans each step that reaches Carrhae and each Parthian step.
  Publius's death costs the Romans a column, and Crassus's another.
  The Parthians must finish 8 VP ahead. Computer against computer
  the Parthians win 101 games in 200; the Romans get about half their
  steps to Carrhae.

It's an hour a turn and a legion a counter, so this is the battle much
simplified: the strengths are set for play, and the map is open plain,
the Balikh and Carrhae, not a survey. In 53 BC the Romans did reach
Carrhae in the night, leaving four thousand wounded behind, but Crassus
was killed at a parley a few days later and fewer than ten thousand
of his men got home.

### Tours: between Poitiers and Tours, October 732

Abd al-Rahman al-Ghafiqi, governor of al-Andalus, has raided over the
Pyrenees, beaten Duke Odo of Aquitaine and sacked Bordeaux, and his
horsemen are riding north for the abbey of Saint-Martin at Tours. On the
old Roman road between the Clain and the Vienne, Charles, mayor of the
palace of the Franks, waits for them on a wooded rise, his men on foot
and shield to shield.

- **Ten turns** of an hour, from eight in the morning until dusk. The
  Umayyads move first. The Franks are hidden in the trees: units are
  seen within 2 hexes, 1 in woods, and at dusk only next door.
- **The field**: the two rivers close in to the north, so the horsemen
  can't ride round. The rise is slow going for horses; where it's
  wooded it gives the defenders a column. The fight is hand to hand,
  on a table of its own: a charge that doesn't break the line still
  costs the defenders a step as often as not.
- **Horse against foot**: almost all the Umayyads are mounted (the
  emir's guard, Arab horse of the Yemeni and Qaysi tribes, the Syrian
  junds and al-Andalus, and Berber light horse), and gain a column
  attacking into the open; but not against Charles's household, the
  Austrasian veterans and the Neustrians, spearmen in close order,
  and against them an attack by horsemen alone loses a column (the
  shield wall). The Frankish foot move only 2.
- **The camp**: on turn 4 Duke Odo's Aquitanian and Gascon horse ford
  the Clain in the south-west and go for the Umayyad camp and the
  plunder of Aquitaine. The first time a Frankish unit gets into the
  camp the plunder is scattered, for 6 VP. If Abd al-Rahman is killed,
  Umayyad attacks lose a column for the rest of the day; if Charles
  is, Frankish attacks do.
- **Winning**: the Umayyads score the crest (6) and Moussais (2) if
  they hold them at the end, a point for every step that rides off the
  north edge for Tours, and every Frankish step destroyed; the Franks
  the camp (8), the plunder, and every Umayyad step. Each leader is
  worth 4 more. The Umayyads must finish ahead. Computer against
  computer the Franks win a little more often than not (34 games in
  60, 15 of them clearly), and when Odo appears the emir
  and his best horse ride back to save the camp, as they did.

How the battle went is known only in outline, and its date, its place
and the size of the armies are all argued over. The order of battle and
the map follow the usual account (Moussais-la-Bataille, north of
Poitiers), not a survey.

### Hastings: Senlac Hill, 14 October 1066

Harold Godwinson has beaten the Norwegians at Stamford Bridge and
marched the length of England to meet William of Normandy, who has
landed at Pevensey. On a ridge across the London road Harold forms his
army in a wall of shields; below it the duke forms his in three
divisions, archers in front, foot behind and the knights last. Harold
has only to stand until dark.

- **Nine turns** of an hour, from nine in the morning until dusk. The
  Normans move first. Both armies are in full view.
- **The field**: the crest of the ridge costs 2 to climb (3 for
  horses) and gives the defenders a column; the slope below it is open
  ground, and the valley is boggy at both ends, where horses can't go.
  Round Harold's standard the king's household gives another column,
  and its defenders never give ground: driven back, they lose a step
  instead.
- **The shield wall**: housecarls and thegns cancel the knights' shock
  even in the open; knights alone lose a column attacking them, and so
  do archers shooting alone until 3 PM, when William orders them to
  shoot high.
- **The levies**: at the start of the English turn, thegns or levies
  next to a Norman unit that attacked and lost a step run down the hill
  after it one time in two (one in three with Harold or an earl beside
  them, two in three once Harold is dead). From noon any knights that
  attacked will do: they run away on purpose. Those that run are out of
  the line for the turn, and levies caught in the open give the knights
  a column.
- **Winning**: the day turns on the standard and the king. The
  standard in Norman hands at the end with Harold dead is a Norman
  victory, either one a marginal one; otherwise the English win,
  clearly if the Normans aren't ahead on points (the standard, the ends
  of the ridge, steps destroyed, and the king, the earls, the duke and
  the bishop). Computer against computer the Normans win 44 games in
  100.

The armies are guesses, as every account of them is, and the counters
are divisions of the army, not regiments. The map follows the usual
account (the ridge where Battle Abbey stands, Telham Hill to the
south), not a survey.

### Agincourt: Saint Crispin's day, 25 October 1415

Henry V has taken Harfleur and is marching his sick and hungry army to
Calais, and the army of France, three or four times his number, is
across the road. After a night of rain the armies face each other across
a ploughed field between the woods of Azincourt and Tramecourt. Henry
moves first: his line goes forward to bowshot, and the archers hammer
their stakes into the mud.

- **Eight turns** of half an hour, from 11 in the morning. The French
  move first. Both armies are in full view.
- **The field**: the ploughed field is deep mud, 2 to cross (3 for
  horses), and the woods close in toward the English so the French
  can't go round. Round the king's banner the English never give
  ground.
- **The archers** shoot from 2 hexes and can't be hurt doing it, and
  gain a column shooting into the mud; up to 3 of them shoot into every
  French attack, adding their strength to the defence. Stakes guard
  their front: an attack across them loses a column, and horsemen lose
  another and pay 4 to cross.
- **The French**: the vanguard on foot and the horse on its wings go
  forward at once; the main battle is held until turn 3, the mounted
  rearguard until turn 6, and the Duke of Brabant arrives late on
  turn 5. An attack by 4 units or more loses a column (the press), and
  so does one by men-at-arms who have all moved this turn and stand in
  the mud (winded). On turn 4 Ysembart d'Azincourt and the peasants of
  the village come out of the woods for the English baggage at
  Maisoncelle.
- **Winning**: the French score 2 for each English step destroyed,
  the king's banner (6) and Maisoncelle (4), and Henry (8), York,
  Gloucester and the baggage; the English score each French step and
  the great lords. The French must finish 10 VP ahead. Computer against
  computer each side wins 30 games in 60.

The French losses at Agincourt were in thousands and the English in
hundreds; here an English step is worth two French, and the strengths
are set for play. The map follows the usual reconstruction (the
French on the higher ground by the Calais road, the English between
the woods with Maisoncelle behind them), not a survey.

### Nagashino: Shitaragahara, 28 June 1575

Takeda Katsuyori has besieged the castle of Nagashino, and Oda Nobunaga
and Tokugawa Ieyasu have come to relieve it. They dig in behind a
palisade along the Rengo stream with thousands of matchlock men behind
it, and the Takeda horse must charge.

- **Eight turns** of an hour from six in the morning. The Takeda move
  first, across rice paddies (2, 3 for horses) and the stream. The
  palisade runs the length of the field: an attack across it loses a
  column, horsemen lose another, and horses pay 4 to cross.
- **The guns** fire from next door and can't be hurt doing it, and up
  to 2 fire into each Takeda attack; but a gun that fires must reload.
  One that fired in the allies' turn can't fire into the next Takeda
  attack, and one that fired into an attack can't fire in the allies'
  next turn. The guns and the spearmen don't leave the palisade;
  spearmen cancel the horses' shock.
- **The castle and the raid**: Nagashino gives its defenders two
  columns and never gives ground. On turn 2 Sakai Tadatsugu's raiders
  come out of the hills behind the Takeda for the forts at Tobigasu.
  When three of the six old generals are dead, or Katsuyori, the Takeda
  attack a column worse.
- **Winning**: the Takeda score Nobunaga's and Ieyasu's camps, the
  castle, allied steps and the two commanders; the allies Takeda
  steps, Tobigasu, the generals and Katsuyori. The Takeda must finish 2
  VP ahead. Computer against computer they win 28 games in 60: either
  they break a hex of the palisade and ride for the camps, or the
  charge dies in front of it.

How the guns were fired at Nagashino (in three ranks, or not) is
argued over; the game's rule is only that a gun can't fire twice
running. The strengths are set for play, and the map is
Shitaragahara as the accounts describe it, not a survey.

### The Severn: Maryland, 25 March 1655

The Puritans of Providence, near present-day Annapolis, have taken the
government of Lord Baltimore's colony and put out its governor, William
Stone. Stone comes up the Chesapeake with Baltimore's men and Piscataway
allies, partly by land and partly in boats, to take it back; the
merchant ship Golden Lyon fires on his boats and he lands on a wooded
neck by the Severn. In the morning William Fuller marches out to meet
him under an English flag borrowed from the ship. Both sides say they
are loyal to Cromwell.

- **Ten turns** of a quarter of an hour. The Puritans move first,
  coming in from Providence to the west on the first two turns; Stone's
  force starts in the woods round its boats at the tip of the neck.
  Companies of twenty or thirty men, two to a hex, hidden in the woods
  until the enemy is next door.
- **Musketry** at close range, on a fire table of its own where even
  odds draw blood. The Puritan volley was far more effective: Puritan
  musketeers firing from the next hex gain a column. The Piscataway
  move through the woods as if they were open ground, and attacking
  them there costs a column.
- **The Golden Lyon** lies in the creek: her guns support Puritan
  attacks within 3 hexes and fire on attacks there. Stone's men can try
  to burn her from the shore (4 VP), but it takes most of his force.
- **Breaking**: at the start of its turn a side that has lost half its
  steps gives up (Stone orders his men to lay down their arms, or
  Fuller falls back on Providence), and so does Stone's force if Stone
  is down. Otherwise the score decides: the clearing, each step that
  gets down the path to Providence, the ship and Puritan steps for
  Stone; his boats, Stone himself and Stone's steps for the Puritans,
  who win ties. Computer against computer Stone wins a little over one
  game in four (17 in 60), and the Puritans, as in 1655, lose far fewer
  men than he does.

The record is two sets of partisan accounts that don't agree on much:
Stone had 130 men or 200 to 250, Fuller 100 to 170, and the hour isn't
known. The map and the companies are a guess, after the American
Battlefield Trust's account.

### Cowpens: South Carolina, 17 January 1781

Banastre Tarleton has marched all night to catch Daniel Morgan's little
army in a cattle pasture with the Broad River at its back. Morgan has
told his militia exactly what to do: fire two volleys at the men with
the epaulettes, then fall back behind the Continentals on the rise.

- **Eight turns** of ten minutes from seven in the morning. The
  Americans move first. Units are seen within 2 hexes, 1 among the
  trees; Washington's horse waits out of sight behind the second rise.
- **Volleys**: riflemen (range 2) and Pickens's militia (range 1) don't
  attack; they fire into attacks like guns, and can't be hurt firing.
  Each has two volleys, and loads again at the start of the American
  turn if it's within 2 hexes of Morgan and not next to a British unit.
  Up to 2 fire into each British attack.
- **The trap**: from 7:40 the British have been marching for nearly
  five hours and attack a column worse. An American attack made from 3
  hexes or more gains a column. The 71st is held back until turn 3;
  Washington's horse turns to the attack on turn 5, the Continentals
  on turn 6.
- **Winning**: the British score the rise (6) and Morgan's post (3),
  American steps and Morgan; the Americans British steps, Tarleton and
  the guns. The British must finish 4 VP ahead. Computer against
  computer each side wins 30 games in 60.

The counters are battalions and detachments, the strengths set for
play, and the map is the pasture and its two rises as the accounts
describe them, not a survey.

### Trafalgar: Nelson's last battle, 21 October 1805

The one battle at sea. Off Cape Trafalgar the Combined Fleet of France
and Spain, 33 ships of the line under Villeneuve, straggles north
towards Cádiz in a ragged crescent. Nelson's 27 ships come down on it
from the west in two columns, to break the line in two places and fight
it out ship against ship.

- **Thirteen turns** of half an hour, from 11:30 to 5:30. The British
  move first. Every counter is a ship, named, one to a hex: the
  Victory, the Royal Sovereign, the Santísima Trinidad, the Bucentaure,
  the Redoutable and the rest.
- **The wind** blows from the west. Sailing north-east or south-east,
  before it, costs 1 a hex; north or south, with the wind on the beam,
  1½; north-west and south-west, into it, can't be done. British ships
  move 3; the Combined Fleet, barely making steerage way, 1. A swell
  from 4:00 slows everyone. There are no zones of control: ships sail
  past one another, and through the gaps in the enemy line.
- **The fight**: ships next to each other fire, each once a turn, and
  several can gang up on one. Hits knock out steps; a ship that loses
  her last strikes her colours. A British ship firing from directly
  ahead of or astern of a Combined ship (the hex north or south of
  her) rakes her: a column. A British ship that didn't fire in her own
  turn is bow-on or turning and can't reply, so Combined attacks on her
  gain a column.
- **The fleets**: the British fire faster and harder (a British 74 is
  4-4, a French 74 3-3, a Spanish 2-3), but the French and Spanish ships
  are big and take a battering before they strike. Dumanoir's ten ships
  in the van wait for a signal until 1:30. The Africa comes down from
  the north on her own.
- **Winning**: the Combined ships taken, less two for each British ship
  lost. 18 or more (what Nelson got) is a decisive British victory, 16
  a British victory, 10 a marginal Combined victory, and fewer a
  Combined victory. Computer against computer the British win about
  three games in five.

The game starts with counters drawn as little ships; `P` switches to
NATO-style symbols.

### Maida: Calabria, 4 July 1806

Joseph Bonaparte has been made King of Naples, and Calabria is in
revolt. General Stuart lands about five thousand British and foreign
troops in the bay of Sant'Eufemia to help it along, and General Reynier,
with about six thousand French, Poles and Swiss, crosses the Lamato to
drive them back into the sea. It's the classic fight of the British line
against the French column.

- **Ten turns** of twenty minutes, from eight in the morning. The
  French move first. Battalions are the counters: Compère's,
  Peyri's and Digonet's brigades, the 9th Chasseurs à cheval and a
  battery against Kempt's light battalion, Acland's, Cole's and
  Oswald's brigades and a few guns. The 20th Foot lands on the beach
  behind the British left on turn 4.
- **Line against column**: on open ground, when only infantry attack
  infantry, the French lose a column to the British volley and the
  British gain one (the volley, then the bayonet). The Chasseurs
  charging into the open gain a column, and the British have no
  cavalry. From ten o'clock the heat costs every attack a column.
- **The ground**: a flat plain with patches of myrtle scrub and olive
  groves between the sea and the heights of Maida. The Lamato behind
  the French costs 2 to cross and halves attacks across it, except at
  the ford.
- **Winning**: an army that has lost half its steps leaves the field at
  the start of its turn. Otherwise each side scores the enemy steps it
  destroys, the British the ford (5) and the French the beach at
  Sant'Eufemia (5). The British must finish 3 VP ahead to win.
  Computer against computer each side wins 30 games in 60.

In 1806 the French broke within minutes of the first volley and lost
perhaps a third of their men; the British lost a few hundred. The
victory thresholds are set so the game is even, not so it repeats
history. The order of battle is simplified, the strengths are set for
play, and the map is a reasonable guess at the ground, not a survey.

### Belém: the rising of 14 April 1823

A small game: a morning's street fight between companies. Brazil has
declared its independence, but Grão-Pará, at the mouth of the Amazon,
stays loyal to Lisbon. A hundred conspirators meet at João Baptista
Balbi's house on the night of 13 April; at dawn they take the artillery
park and march to the Largo das Mercês to proclaim Dom Pedro. The
governor knew of the plot, and by full daylight his colonels had the
rebels surrounded.

- **Ten turns** of half an hour, from half past four in the morning.
  The Patriots move first. For the first two turns it's dark: units see
  only the next hex and every attack loses a column.
- **The city**: the Campina in the north, with the park, the Mercês and
  the barracks of the 3rd regiment; the Cidade Velha in the south, with
  the Forte do Castelo, the palace and the regiments' barracks; and the
  Piri swamp between them, crossed by the street along the river at
  the Ver-o-Peso or by going round its east end. Houses shift attacks a
  column, and so does the walled park; the palace and the fort two.
  Their defenders lose a step rather than retreat. Two companies to a hex in the
  streets.
- **The third regiment**: on each of turns 2 to 4 one of its companies
  turns out of its barracks, for the Patriots one time in four, plus
  one in four for each of the park and the Mercês they hold, less one
  if Loyalists stand next to the barracks; otherwise for the governor.
- **The Patriots**: Loureiro Barreto's men and the guns in the park,
  Boaventura Ferreira da Silva's soldiers and townsmen, Balbi's and Dias
  Cardoso's conspirators, Costa Rocha's men of the 3rd regiment and the
  crowd at the Mercês. At first light they lose a column attacking the
  regiments (Boaventura told his men to hold their fire).
- **The Loyalists**: the governor's guard, the fort's garrison and
  guns, Lieutenant-Colonel Nunes's gun, the 1st and 2nd regiments
  under Moura, Villaça and Barata (kept in barracks until turn 3), and
  sailors and a gun from the Arsenal.
- **Winning**: the palace or the fort in Patriot hands at the end is a
  Patriot victory (Pará declares for Dom Pedro four months early); the
  park and the Mercês both a marginal one; one of the two a marginal
  Loyalist victory, and neither (what happened) a Loyalist victory.
  Computer against computer the Patriots win about one game in four,
  always the marginal way.

The record of the rising is thin: who led it and roughly what happened,
but not the strength of the units or where in the city the park and the
barracks stood. The order of battle and the map are a reasonable guess
at a city of some twelve thousand people, not a survey.

### Wisconsin Heights: the Black Hawk War, 21 July 1832

Black Hawk's "British Band" of Sauk and Meskwaki, about a thousand
people, most of them families, has fled for weeks through what will be
Wisconsin, starving, with the militia on its trail. At the Wisconsin
River the families build rafts and cross, while Black Hawk and perhaps
fifty to eighty warriors hold six or seven hundred mounted volunteers
under Henry Dodge and James D. Henry on the heights above.

- **Ten turns**: six of the day, two of dusk and two of night (the
  sources don't give the hour). The militia move first: Dodge's and
  Ewing's battalions on turn 1, Henry's three Illinois regiments on
  turns 2 and 3, with Ho-Chunk scouts already ahead.
- **The crossing**: the families of the band (lodge counters, which
  can't fight and have no zone of control) must get down through the
  river bottoms to the crossing. From turn 3, when the rafts are ready,
  each group that ends its move there goes over.
- **The rearguard**: the warriors move through woods, tall grass and up
  the heights at 1 a hex and see 3 hexes; the heights and the knoll
  give a column, and attacking warriors in woods or tall grass costs
  the militia another. Militia attacking with three battalions or more
  charge with the bayonet and gain a column. At night the militia,
  who put off their attack until morning, attack two columns worse,
  and before dawn Neapope calls out from the knoll in a language no
  one left with them understands.
- **Winning**: the Sauk score 4 for each group of the band that gets
  across and 2 for each militia step; the militia each warrior step, 4
  for each group of the band overtaken, Black Hawk (4), and the knoll
  and the crossing if they hold them at the end. Computer against
  computer the Sauk win 95 games in 200: over half the families get
  across, and the warriors lose eight times as many steps as the
  militia.

The order of battle is simplified, and the map is a reasonable guess,
not a survey: the account it follows (Wikipedia's) gives the numbers
(600 to 750 militia, 50 to 80 warriors) but not the hour or the ground
in detail. Afterwards the band kept on to the Mississippi, where at Bad
Axe less than two weeks later hundreds of men, women and children were
killed.

### Chapultepec: the storming of the castle, 12-13 September 1847

Scott's army has reached the edge of Mexico City; the hill of
Chapultepec and its castle, the Military College, stand between it and
the western gates.

- **Twelve turns**: the 12th in two halves, while the American siege
  guns bombard the castle and the infantry wait; then the 13th hour by
  hour from 8 in the morning. Worth's division joins at 10, and Santa
  Anna's reserves may come out of the city in the afternoon.
- **The storm**: the castle is a fortress (two columns, and its
  defenders lose a step rather than retreat), its north face a cliff
  that can't be climbed or attacked across; the slopes cost 2 and give a
  column; the cypress grove below has a wall round it. Storming the
  castle without one of the two storming parties, who carry the scaling
  ladders, costs another column.
- **The causeways**: east of the hill the meadows are flooded, 3 to
  enter and nothing on wheels, so the fight for the Belén and San Cosme
  gates is along two raised roads. Once the castle has fallen the
  defenders are shaken, and American attacks gain a column.
- **The armies**: Pillow's and Quitman's divisions, with the Voltigeurs
  and the Marines, Worth's division, the storming parties and the siege
  guns; against Bravo's garrison with the cadets of the Military
  College, the San Blas battalion, the gate garrisons and their guns,
  Álvarez's cavalry and Santa Anna's reserve.
- **Winning**: the castle and both gates is an American victory, the
  castle and one gate a marginal one (unless the Americans have lost
  more steps than they destroyed); the castle alone a marginal Mexican
  victory, and a castle that holds a clear one. Computer against
  computer the castle always falls, and the Americans force a gate a
  little more often than not.

### Little Round Top: Gettysburg, 2 July 1863

The first of two at Gettysburg, the day before Pickett's Charge.
Longstreet's attack on the Union left opens with Hood's division going
east from Warfield Ridge toward Devil's Den and the two Round Tops.
Little Round Top looks down the whole Union line, and when the attack
begins there is no one on it but the signal station.

- **Twelve turns** of twenty minutes, from four in the afternoon. The
  Confederates move first. Regiments are the counters here, not
  brigades.
- **The race**: Law's Alabamians and Robertson's Texans and Arkansans
  go in at once, Benning's and Anderson's Georgians a turn later. Ward's
  brigade and Smith's battery hold Houck's Ridge and Devil's Den, with
  de Trobriand by the Wheatfield. Vincent's four regiments reach the
  hill on turn 2, O'Rorke's 140th New York and Hazlett's guns on turn 3,
  the rest of Weed's brigade on turn 4, and Crawford's Pennsylvania
  Reserves on turn 9.
- **The ground**: woods, boulders, slopes and the crest cost 2 to
  enter, Big Round Top 3, and Plum Run a point to cross. The boulders,
  woods, slopes and farms give the defender a column, the crest of
  Little Round Top two. Fog of war: in the trees and rocks you see a hex
  or two.
- **The 20th Maine**: from 6:00, with the enemy next to it, it's nearly
  out of ammunition and its next attack is Chamberlain's bayonet charge,
  two columns better. It charges once. Law's men, who had marched
  twenty-five miles and climbed Big Round Top without filling their
  canteens, attack a column worse on their own from 5:20.
- **Winning**: the Confederates score the summit (8), Hazlett's
  position and Vincent's Spur (3 each), Devil's Den (3), Houck's Ridge
  (2) and the Taneytown Road behind the hill (3) if they hold them at
  the end, and every Union step destroyed; the Union scores every
  Confederate step. The Confederates must finish 5 VP ahead. Computer
  against computer they win 29 games in 60, mostly by taking Devil's
  Den, Houck's Ridge or Vincent's Spur and wearing the Union down. The
  summit almost never falls, as it didn't in 1863.

The order of battle is simplified: most regiments are their own
counters, but Benning's, Anderson's, de Trobriand's and the
Reserves' brigades are one or two counters each, and the strengths are
set for play rather than counted from the returns. The map is drawn from
the battlefield's well-known landmarks, not surveyed.

### Pickett's Charge: Gettysburg, 3 July 1863

Lee's last throw at Gettysburg: three Confederate divisions against the
centre of the Union line on Cemetery Ridge, across nearly a mile of open
fields, aiming for a copse of trees behind a low stone wall.

- **Ten turns** of fifteen minutes, from two in the afternoon. The
  Confederates move first.
- **The cannonade**: for two turns the Confederate infantry wait in the
  woods of Seminary Ridge while their guns try to silence the Union
  batteries. Then Pickett's, Pettigrew's and Trimble's brigades go in,
  and Wilcox and Lang follow on the right. Bombardment is weak at long
  range (much of the real one went over the ridge), and once the
  infantry go the Confederate batteries are short of ammunition and fire
  only every other turn.
- **The field**: the fences along the Emmitsburg Road cost a point to
  climb; the stone wall, with its angle, shifts every attack made across
  it a column, the ridge another, and a battery in the hex attacked one
  more (canister). Brigades stack two to a hex and can lose three steps
  each.
- **The Union**: Gibbon's and Hays's divisions of the II Corps behind the
  wall, Stannard's Vermonters out in front on the left, Cushing's,
  Arnold's, Brown's and McGilvery's guns, Rittenhouse's on Little Round
  Top, and reinforcements from Hays's division, the Artillery Reserve
  and the VI Corps.
- **Winning**: the Confederates score the copse of trees (8), the Angle
  (6), Ziegler's Grove and Harrow's line (2 each) if they hold them at
  the end, and every Union step destroyed; the Union scores every
  Confederate step. The Confederates must finish 5 VP ahead. Computer
  against computer the Union holds a little more often than not, and
  the attackers lose about as many steps as the defenders, though they
  started with twice as many.

### Rorke's Drift: Natal, 22-23 January 1879

The smallest battlefield: a mission station by the drift over the
Buffalo River, a few acres a side. The afternoon the Zulus destroy
Chelmsford's camp at Isandlwana, their reserve, three or four thousand
men under Prince Dabulamanzi, comes on to the station. Lieutenants Chard
and Bromhead, with B Company of the 2nd/24th, a few commissariat men and
the sick, wall in the hospital and the storehouse with mealie bags and
biscuit boxes, and fight until dawn.

- **Twelve turns** of an hour, from 4:30 in the afternoon. The Zulus
  move first: the uDloko and inDluyengwe round Shiyane on turn 1, the
  uThulwana from the south-west on turn 2 and the inDlondlo from the
  north-west on turn 3, with riflemen in the caves of Shiyane. The
  British counters are sections of the company, Hook's men in the
  hospital, Dalton's commissariat men, the sick, and Chard and
  Bromhead. No fog of war.
- **The barricade**: the mealie bags round the station cost 2 to climb,
  and an attack made wholly across them is two columns worse; the line
  of biscuit boxes across the yard, one. The hospital and storehouse
  give a column more and their defenders lose a step rather than
  retreat. Chard or Bromhead in a hex costs a Zulu attack a column.
- **Volleys**: at the start of each Zulu turn every Zulu unit within 2
  hexes of a British section, outside the bush, loses a step on a 1 or
  2 (a 1 at night away from the firelight), at a box of cartridges a
  shot. There are 100 boxes; when they're gone, Zulu attacks gain a
  column. From 7:30 it's dark, and Zulu attacks away from the firelight
  lose a column.
- **The hospital**: from 6:30 a Zulu next to it sets the thatch alight.
  No one may go in after that, and British units still inside lose a
  step at the start of each Zulu turn. Once the Zulus reach the
  hospital, Hook and Williams cut through the walls and the sick are
  carried to the storehouse at the start of a British turn. The fire
  lights the ground for 4 hexes round.
- **Winning**: the Zulus score the storehouse (8), its door (3), the
  yard (3) and the kraal (2) if they hold them at dawn, 3 for every
  British step, 4 for the sick and 3 for each officer killed; the
  British score every Zulu step. The British must hold the storehouse
  and finish 3 VP ahead. Computer against computer the Zulus win 32
  games in 60. The kraal always falls, as it did; the storehouse
  hardly ever does, and the sick get out alive in nearly every game.

In 1879 the Zulus lost about 350 killed and the British 17. The strengths
are set for play, the counters are sections rather than men, and the
map is the station's few buildings and the ground round them as the
accounts describe it, not a survey.

### San Juan Hill: Santiago de Cuba, 1 July 1898

Shafter's V Corps comes down the one jungle road from El Pozo toward
Santiago, where Cervera's squadron lies in the harbour. Between them
stand the San Juan Heights, with a blockhouse on San Juan Hill and
Kettle Hill in front, and the San Juan River at the end of the road. The
Cavalry Division fights on foot, and among it are the 1st US Volunteer
Cavalry, the Rough Riders, and Lieutenant Colonel Theodore Roosevelt,
the only man on a horse.

- **Ten turns** of half an hour, from noon. The Americans move first.
  Regiments are the counters, and the Spanish battalions are in
  companies.
- **The ford**: the river can be crossed only at the Bloody Ford on
  the road, and from 12:30, when the balloon has found the trail to
  it, at a lower ford to the south. While the Spanish hold San Juan
  Hill, entering either bank of the Bloody Ford costs a point more.
- **The cavalry** starts across the river in the tall grass, held
  until the order to advance at 1:00. Hawkins's brigade is at the ford;
  Wikoff's arrives at 12:30, Pearson's and Parker's Gatlings at 1:00,
  and Bates's brigade from El Caney at 3:00. The Spanish get the
  Santiago volunteers at 1:30, Bustamante's sailors at 2:30 and the
  Asia battalion at 3:00.
- **Hell's Pocket**: at the start of each American turn every American
  unit in the open within 3 hexes of a Spanish rifle on the hills has a
  1 in 6 chance of losing a step to smokeless Mausers it can't see.
  Spanish attacks on Americans in the open gain a column.
- **Roosevelt** is a counter of his own. Attacking with other units he
  gains a column; he takes losses last, but if he's killed the Spanish
  score 5 VP and the Rough Riders attack a column worse. Parker's
  Gatlings support from 3 hexes and give an attack a column more.
- **Winning**: the Americans score San Juan Hill (8), Kettle Hill (4)
  and the north and south heights (3 each) if they hold them at the
  end, and every Spanish step; the Spanish every American step. The
  Americans must finish 4 VP ahead. Computer against computer they win
  30 games in 60: they take San Juan Hill most games, but lose about
  twice as many steps as the Spanish, as they did in 1898.

The order of battle is simplified and the strengths are set for play.
The map is drawn from the landmarks (El Pozo, the ford, the pond
between the hills, the blockhouse), not surveyed. Lawton's fight at El
Caney the same day is off the map.

### Tanga: German East Africa, 4 November 1914

Indian Expeditionary Force B has landed at Ras Kasone to take the port
of Tanga, the end of the Usambara railway. Lettow-Vorbeck has a few
companies of askari in the town and more coming down the line by train,
and between the beach and the town there are rubber plantations, thick
bush and wild bees.

- **Eight turns** of an hour from noon. The British move first.
  Plantations hide what's in them; the bush hides it too, costs 2 and
  gives the defenders a column; the railway cutting in front of the
  town gives one more. At dusk units see only next door.
- **The bees**: seven hives are hidden in the plantations and the bush,
  in different places each game. A unit that moves into one rouses it
  two times in three, and every unit in that hex and next to it, of
  either side, scatters for the rest of its turn and the next. The
  half-trained battalions lose a step one time in two.
- **The forces**: the 13th Rajputs, the 61st, the 63rd and the 98th
  lose a column attacking alone; the Loyal North Lancs and the
  Kashmiris gain one fighting in the town. The cruiser Fox shells
  anything within 3 hexes of her. German companies arrive by train
  from turn 2, machine guns fire into attacks on their neighbours, and
  from dusk every German attack gains a column.
- **Winning**: the British score Tanga (8) and the station (4) and
  German steps; the Germans British steps. The British must finish 5
  VP ahead. Computer against computer they win 32 games in 60.

The forces are close to the real ones, the strengths are set for play,
and the map is the peninsula between Tanga and Ras Kasone as the
accounts describe it, not a survey.

### Belleau Wood: the Marne, 6 June 1918

The German spring offensive has reached the Marne. The 4th Marine
Brigade has stopped it in front of Lucy-le-Bocage, and on 6 June it
attacks: Hill 142 at dawn, and in the evening the wood itself and the
village of Bouresches, across open wheat.

- **Ten turns** of two hours from four in the morning. The Marines
  move first. The wood is dense trees and boulders: 2 to enter, a
  column to its defenders (two among the boulders), and nothing in it
  is seen from more than next door. At dawn, dusk and night units see
  only next door.
- **The wheat**: by daylight a Marine unit that moves through wheat
  within 2 hexes of a German machine gun loses a step one time in
  three. Machine guns fire from 2 hexes and can't be hurt doing it, and
  up to 2 fire into each attack. Marines attacking anything in the open
  gain a column (aimed rifle fire).
- **The day**: two battalions of the 5th Marines go for Hill 142 at
  dawn; the three for the evening attack are held until 4 PM. German
  reserves come down from the north at dusk, and by night German
  attacks gain a column.
- **Winning**: the Marines score Hill 142 (4), Bouresches (6) and the
  south (4) and north (6) of the wood, and German steps; the Germans
  Marine steps. The Marines must finish 10 VP ahead. Computer against
  computer they win 27 games in 60.

It took the Marines until 26 June to clear the wood; this is only the
first day. The battalions are the real ones, the strengths are set for
play, and the map follows the ground, not a survey.

### Cork: the Irish Civil War, 8-10 August 1922

The republicans, the part of the IRA that would not have the Treaty,
hold Munster behind a line of their best men at Kilmallock. Emmet Dalton
of the National Army goes round it by sea: at two in the morning he
lands at Passage West, seven miles from Cork, with 450 men, an
18-pounder and some armoured cars, and the trains start back from
Kilmallock.

- **Fifteen turns**, four hours each by day and one for each night, to
  the evening of the 10th. The National Army moves first. Among small
  fields and hedges, woods and streets a unit is seen only from the next
  hex. At night every attack loses a column. The fight is on a table of
  its own, where a position is given up more often than fought to the
  end.
- **The road to Cork** runs through Rochestown, under the Capuchin
  friary's woods, and over the heights to Douglas. The republicans have
  a few sections there to begin with, and a post at Carrigaloe that
  fires across the water at the quays; columns come in by train on turns
  3, 5 and 7. Their Lewis guns fire at the next hex. Dalton gives
  attacks next to him a column; Sandow O'Donovan takes one off attacks
  on his hex. The republicans' armoured car, the River Lee, breaks down
  one turn in four.
- **The bridges**: republican infantry can blow them (the city's only in
  the evacuation). Men on foot cross the wreckage at the cost of a
  turn's movement; cars and the gun wait for the pioneers to mend it.
- **The evacuation** is ordered when Douglas falls, or at dawn on the
  10th. From then republican infantry can burn Victoria Barracks and
  Union Quay Barracks and wreck the Cork Examiner's presses, and units
  on the west edge get away towards Macroom.
- **Winning**: the National Army scores the places it holds (Patrick
  Street 8, City Hall 5, the others 2 to 4) and republican steps; the
  republicans score National Army steps, 2 for each burning, 1 for each
  step that gets away, 1 for each turn from turn 10 that they're still
  in the city, and 3 for Dalton. The National Army must finish ahead.
  Computer against computer it wins 289 games in 600.

In 1922 Rochestown station was taken on the first evening and the
heights above Douglas on the second, the last republicans left at five
on the 10th, and the National Army marched in about seven. The fighting
killed fourteen to seventeen men, depending on who is counting; a step
here is mostly men scattered, or with no more fight in them. How many
landed (450 or 800), how many guns and cars they had, and what was at
Passage to meet them differ from account to account. The companies and
columns are set for play, as are the strengths, the pioneers and the
map.

### Drvar: Bosnia, 25-26 May 1944

A fight with partisans: Operation Rösselsprung, the Knight's Move. At
seven in the morning on Tito's birthday the 500th SS Parachute Battalion
comes down by parachute and glider on Drvar, the little sawmill town
that is the capital of the Partisans' liberated territory, to take Tito
dead or alive. He is in a cave in the cliff across the Unac with his
escort; the cadets of the officers' school are up the road at
Šipovljani, and the youth congress has been celebrating his birthday in
the town all night.

- **Fourteen turns**: an hour each from 7:00 AM to 3:00 PM, then three
  hours each through the night to 6:00 AM. The Germans move first.
  The paratroopers start on the map: five glider assault groups named
  for their targets and three parachute companies, with a second wave
  at noon. The Partisans have the escort, the town guard, the youth
  delegates and the cadets, and the 3rd Lika Brigade's battalions come
  in from 8:00, the 1st Proletarian and 5th Krajina Brigades at dusk
  and in the night. The German ground columns from Bihać and Petrovac
  arrive at dawn on the 26th.
- **Tito** is a counter of his own, held in the cave until 9:00, when
  the escort has cut a way out through its floor. If he's killed the
  Germans win at once; if he gets off the east edge, over the mountains,
  the Partisans score 8.
- **Day and night**: in daylight the Luftwaffe gives German attacks a
  column and drops them supplies. From dusk units see only the next
  hex, the Partisans gain a column attacking and the Germans lose one,
  and paratroopers cut off from the Petrovac road are out of supply.
  The cemetery's walls give its defenders two columns, and they lose a
  step rather than retreat. The Unac costs 2 to cross and halves an
  attack over it, except at the bridge.
- **Winning**: each side scores every enemy step destroyed and the
  places it holds at the end (Drvar 5, the cemetery 4, the cave 3,
  Šipovljani 2). The Germans must finish 1 VP ahead. Computer against
  computer they win 32 games in 60. Tito gets away in every one, as he
  did; a German player who pushes over the Unac at once may catch him.

The order of battle is simplified and the strengths set for play; the
assault groups' names and targets are as the accounts give them, but
which Partisan battalions came when is a guess. The map is the valley
as the accounts describe it (the town, the cemetery on its knoll, the
cave over the river, the road to Šipovljani), not a survey.

### Pegasus Bridge: Normandy, 6 June 1944

A small game: two bridges a few hundred yards apart, over the Caen Canal
at Bénouville and over the Orne, the only way between the beaches and
the 6th Airborne Division east of the river. Just after midnight Major
Howard's D Company of the Ox and Bucks, with a party of sappers, lands
beside them in six gliders and takes both in minutes. The game begins
with the codewords Ham and Jam going out, and the company has to hold
until relieved.

- **Fourteen turns** of an hour, from 12:30 in the morning to 1:30 in
  the afternoon. The Germans move first. The British counters are D
  Company's platoons, Sergeant Thornton's PIAT, the sappers and Howard
  himself; the 7th Parachute Battalion's companies come over the Orne
  from 2:30, and Lovat's No. 6 and No. 45 Commandos up the Colleville
  road at 12:30. The 21st Panzer Division's tanks and panzergrenadiers
  come up from Caen and in from the west from 1:30, the 716th
  Division's grenadiers down from Ouistreham at 4:30, assault guns at
  7:30, and von Luck's men up the east bank of the Orne from 5:30.
- **The bridges**: the canal and the river can be crossed only on
  them, and an attack over a bridge is at half strength. The canal
  bridge's objective is the Café Gondrée at its western end, where the
  defenders lose a step rather than retreat.
- **The night**: until 5:30 units see only the next hex and every
  attack is a column worse. Howard in a hex costs a German attack on it
  a column. The first commando over the canal bridge scores the British
  2 VP (Lovat apologises for being two and a half minutes late).
- **Winning**: each side scores the objectives it holds at the end (the
  canal bridge 10, the Orne bridge 6, Le Port and Bénouville 3 each)
  and every enemy step, Howard 3 more. The British must hold the canal
  bridge and finish 13 VP ahead. Computer against computer they win 31
  games in 60. The canal bridge almost never falls, as it didn't in
  1944; the game turns on the Orne bridge and the villages.

The German order of battle round the bridges that night is uncertain,
and the counters here (which companies, how many tanks, when they came)
are a guess set for play. The map is drawn from the landmarks (the
café, the T-junction, Le Port's church, the château), not surveyed,
and the strip between the canal and the river is wider than it was.

### Crossroads: Bastogne, December 1944

The sample game. Seven roads meet at Bastogne, and the German offensive
in the Ardennes needs them all. The 101st Airborne Division and three
armoured teams of the 10th Armored must hold the town until Patton's 4th
Armored Division breaks through from the south.

- **Sixteen turns**, morning and afternoon from 19 to 26 December. The
  Germans move first each turn.
- **The map**: 26 by 20 hexes of snow, pine forest, villages, the road
  net, the railway to Gouvy, and the Sûre and Ourthe rivers.
- **The Germans**: the 2nd Panzer and Panzer Lehr divisions, the 26th
  Volksgrenadiers, the 5th Fallschirmjäger coming up from Wiltz, and the
  15th Panzergrenadiers on Christmas Eve.
- **The Americans**: the 501st, 502nd and 506th Parachute and the 327th
  Glider Infantry, Teams Desobry, Cherry and O'Hara, the remnants of the
  9th Armored, the 705th Tank Destroyers, the guns, and from the 22nd
  the 4th Armored Division.
- **The weather**: fog on the 19th; snow from the 21st, which slows
  everything off the roads; on the 23rd the sky clears, the 101st is
  supplied by air and American fighter-bombers shift every American
  attack a column.
- **Winning**: if the Germans hold Bastogne at the end of any turn they
  win at once. Otherwise the Germans score for the villages they take,
  American steps destroyed, and 2 VP a step for each unit they get off
  the western edge on the road to the Meuse; the Americans for German
  steps destroyed, Assenois, and holding Bastogne. The Germans must
  finish 11 VP ahead to win.

### Castle Itter: Tyrol, 5 May 1945

The strangest battle of the war, a small one. Schloss Itter, on a crag
above the Brixental, was an SS prison for French notables: the former
prime ministers Reynaud and Daladier, Generals Weygand and Gamelin, the
tennis champion Jean Borotra and others. Its guards ran on 4 May.
Lieutenant Jack Lee of the 23rd Tank Battalion came up with his
Sherman, Besotten Jenny, and a handful of men; Major Josef Gangl, a
Wehrmacht officer gone over to the Austrian resistance, brought his own
soldiers, and an SS captain on leave in the village joined them. At
dawn on the fifth the Waffen-SS attacked.

- **Twelve turns** of an hour, from 5:00 AM to 4:00 PM. The SS move
  first. They have seven groups of panzergrenadiers with Panzerfausts,
  a machine-gun and mortar group, and from 8:00 an 88 on the
  Schatzberg. The defenders are Lee's men, Gangl's two groups,
  Schrader, the French with rifles, Lee and Gangl themselves, and two
  counters of prisoners who never leave the keep.
- **The castle**: a wall that costs 2 to climb and that tanks can't
  cross; an SS attack wholly across it, or through the gate, is a
  column worse. The keep and the gatehouse are a column more and are
  held, not given up. Lee and Gangl in a hex cost an SS attack on it a
  column. At dawn every attack is a column worse.
- **Besotten Jenny** starts at the gate. The 88 fires on her at the
  start of every SS turn, a step on a 1 or 2, and shells the castle
  only once she's gone.
- **The relief**: the 142nd Infantry, its Shermans and Austrian
  resistance fighters come up the Wörgl road at 4:00 PM. At 10:00 the
  telephone line is cut and Borotra may go over the wall: if he gets
  off the west edge they come an hour sooner.
- **Winning**: the SS win if they hold the keep at the end or both
  prisoner counters are lost. Otherwise the SS score the rest of the
  castle, defenders' steps, and the prisoners, Jenny and the officers
  if they're lost; the defenders score SS steps and Borotra. The
  defenders must not finish more than 8 VP behind. Computer against
  computer they win 32 games in 60; Borotra gets through in about a
  third of them.

The counters are a guess at the men on each side (perhaps fourteen
Americans, ten of Gangl's men and a hundred or more SS), and the map is
the castle and its crag as the photographs show them, with woods and
fields round about, not a survey.

## Hypothetical battles

### Sea Lion: Kent and Sussex, September 1940

An invasion that wasn't tried. In the summer of 1940 the German army
planned to cross the Channel in river barges towed by tugs and land on
the beaches between Folkestone and Bexhill, Operation Sea Lion; it was
put off when the Luftwaffe failed to win the air over England. Here the
first wave lands at dawn on 22 September, and the rest must cross a
Channel the Royal Navy still commands.

- **Twelve turns**, day and night from 22 to 27 September. The Germans
  move first.
- **The map**: 26 by 18 hexes from the High Weald behind Hastings to
  Dover and Deal, with the North Downs along the top from Maidstone to
  Dover, Ashford in the Stour valley, Romney Marsh behind the coast from
  Hythe to Rye with the Royal Military Canal along its back, and the
  Channel. The canal costs 2 or 3 to cross off the roads and halves an
  attack across it.
- **The Germans**: a regiment of each of the six first-wave divisions
  (the 17th and 35th between Hythe and Dymchurch, the 7th and the 1st
  Mountain from Dungeness to Rye, the 34th and 26th at Hastings and
  Bexhill) with a battalion of submersible tanks on each beach, and two
  parachute regiments of the 7th Flieger Division on the Downs behind
  Folkestone. The rest of the six divisions cross on turn 3, two panzer
  divisions on turn 5, and motorized troops on turn 7. Reinforcements
  land at a port the Germans hold, or on the beaches; supply runs 7
  hexes from them. On clear days the Luftwaffe gives every German attack
  a column.
- **The British**: two brigades of the 1st London Division and one of
  the 45th on the coast, the Dover garrison and its guns, and the Home
  Guard in the towns; then Brooke's reserve, which counterattacks: the
  New Zealanders on turn 2, two tank brigades of the 1st Armoured
  Division on turn 3, the 1st Canadian Division on turn 4 and the 43rd
  (Wessex) on turn 6.
- **The Channel**: from turn 2 two destroyer flotillas are in the
  Channel, and fire on the coast like guns. Each sinks a crossing unit,
  and all its steps, one time in six by day and one time in three at
  night. In the gale of turns 7 and 8 the barges don't sail at all.
- **Winning**: only the Germans score ground: the places they hold at
  the end (Dover 6, Folkestone 5, Ashford and Canterbury 4, Hastings 3,
  the rest 1 or 2) and the British steps they destroy. The British
  score every German step destroyed, ashore or at sea. The Germans must
  finish 2 VP ahead. Computer against computer they win 28 games in 60.

The German divisions and their beaches are those of the plan as it
stood in September, and the British formations were in or near Kent
that month; the timing of the waves, the strengths and the navy's toll
are set for play.

### Cuba: Havana, October 1962

The invasion planned in the missile crisis, OPLAN 316. While Kennedy
and Khrushchev bargained, a quarter of a million men were readied in
Florida and Georgia to land on Cuba. Here the bargaining fails, and at
dawn on 30 October the Marines land east of Havana and the paratroopers
drop on its airfields. Washington doesn't know that the Soviet
regiments waiting for them have nuclear rockets.

- **Twelve turns**, day and night from 30 October to 4 November. The
  Americans move first.
- **The map**: 26 by 15 hexes from Mariel to Santa Cruz del Norte and
  from the Straits of Florida to the swamps on the Gulf of Batabanó:
  Havana and its bay, the beaches at Tarará and Guanabo, José Martí
  airport and the airfields at San Antonio and Baracoa, Bejucal, and
  the Escaleras de Jaruco. Sugar cane, like woods and towns, lets units
  see only the next hex.
- **The Americans**: the 2nd, 6th and 8th Marines and a tank battalion
  on the beaches, three battle groups of the 82nd Airborne on José
  Martí and San Antonio, two of the 101st on Baracoa; more paratroopers
  and the Marines' guns on turn 2, a regiment of the 5th Marine
  Expeditionary Brigade on turn 3, and the 1st Armored Division over the
  beaches on turns 4 and 5. The cruiser Newport News and a destroyer
  squadron fire on the coast. On clear days American air power gives
  every American attack a column.
- **The Cubans and Soviets**: eight Cuban divisions, two tank
  battalions, guns and militia, and two Soviet motorized rifle regiments
  with tanks, which counterattack the airheads; a Soviet guard holds the
  warhead bunker at Bejucal. Each Cuban turn up to three militia
  battalions turn out in towns the Cubans still hold, until twenty
  have.
- **The Lunas**: two batteries of Luna rockets are hidden near the
  Soviet regiments, somewhere different each game, and fog of war hides
  them until an American comes close. They can't move or fight (the
  game stops short of their use); each destroyed is worth 6 VP to the
  Americans.
- **Winning**: the Americans score the places they hold at the end
  (Havana 8, Bejucal 5, José Martí, San Antonio and Mariel 3, the rest 1
  or 2), the Cuban and Soviet steps they destroy (militia don't count)
  and the Lunas; the Cubans score every American step destroyed twice,
  for a war that mustn't cost too much. The Americans must finish
  11 VP ahead. Computer against computer they win 29 games in 60.

The American formations are those of the plan, and the Soviet regiments
and their Lunas were really there, though nobody in Washington knew it
until long after; where they stood, and the Cuban order of battle, are
set for play, as are the strengths.

### Fulda Gap: Hesse, November 1983

A battle that wasn't fought. In November 1983 NATO rehearsed the release
of its nuclear weapons in a command post exercise, Able Archer 83, and
in Moscow some took it for cover for a real first strike. Here they act
on the fear: on the night of 10 November the Group of Soviet Forces in
Germany attacks first, without nuclear weapons, through the Fulda Gap
toward Frankfurt, hoping to reach the Rhine before NATO decides to use
its own.

- **Twelve turns**, day and night from 11 to 16 November. The Soviets
  move first.
- **The map**: 26 by 18 hexes from the inner-German border on the east
  edge to the Wetterau on the west: the Seulingswald north of the gap,
  the Rhön south of it, the Vogelsberg, the Spessart, the city of Fulda
  behind the Fulda river, and the Kinzig valley down to Gelnhausen and
  Hanau.
- **The Soviets**: the 8th Guards Army. The 39th and 57th Guards Motor
  Rifle Divisions cross at Rasdorf and Tann on the first day, with the
  army's guns and Hinds and an air assault battalion already landed on
  the Fulda bridges; the 79th Guards Tank Division follows on the
  second day, the 27th Guards on the third, and a division of the 1st
  Guards Tank Army on the fourth. Counters are regiments.
- **NATO**: the three ground squadrons and the air cavalry of the 11th
  Armored Cavalry Regiment on the border, a Heimatschutz battalion in
  Fulda, and the 2nd Brigade of the 3rd Armored Division at Gelnhausen.
  The rest of the 3rd Armored, the V Corps artillery and the
  Bundeswehr's Panzerbrigade 14 come on the second turn, and the
  brigades of the 8th Infantry Division up the Kinzig from the fourth.
- **Helicopters**: the Cobras, the Blackhorse's air cavalry and the
  Hinds are support units that fly a point a hex over anything, add
  their strength to fights within two hexes, and don't fly at night or
  in fog.
- **Day and night**: on the first day the Soviets have surprise and the
  air, and every Soviet attack gains a column. At night units see only
  the next hex and Soviet attacks lose a column to NATO's thermal
  sights. On clear days after the first, the A-10s give NATO's attacks
  a column.
- **Winning**: if the Soviets hold Gelnhausen at the end of a turn, or
  get 4 steps off the west edge by the Kinzig valley, they win at once:
  the road to Frankfurt is open, and SACEUR asks for nuclear release.
  Otherwise each side scores the enemy steps it destroys and the towns
  it holds (Fulda 6, Gelnhausen 4, Bad Hersfeld and Schlüchtern 3, the
  rest 2), and the Soviets 3 VP a step they get off the west edge. The
  Soviets must finish 6 VP ahead. Computer against computer they win
  28 games in 60.

Everything here is a guess, since it never happened. The formations
are those of 1983 and in the places they were based, but the Soviet
regiments are numbered by division rather than by their real numbers,
the timing of each echelon is a planner's, not a historian's, and the
strengths are set for play. The map follows the country, not a survey.
The game stops at the nuclear threshold and doesn't go past it.

### The North German Plain: Lower Saxony, November 1983

The same war as the Fulda Gap, two hundred kilometres to the north. The
3rd Shock Army attacks the British I Corps on the best tank country in
Europe, the open plain from the border at Helmstedt to the Weser at
Hameln, and most of the corps is still in its barracks on the far side
of the Weser.

- **Twelve turns**, day and night from 11 to 16 November. The Soviets
  move first.
- **The map**: 26 by 18 hexes from the Weser on the west edge to the
  inner-German border and a strip of East Germany in the south-east:
  Hanover on the Leine, Braunschweig on the Oker, Hildesheim, Salzgitter,
  the Mittelland Canal north of them all, the Lüneburg Heath, the Deister,
  the Elm and the Harz. The canal can be crossed only on the roads'
  bridges.
- **The Soviets**: the 47th Guards Tank Division down the autobahn and
  the 207th Motor Rifle Division south of the Elm on the first day, with
  an air assault battalion on the Oker west of Braunschweig; the 12th
  and 10th Guards Tank Divisions on the second day, the 10th round the
  Harz, and the 7th Guards Tank Division, the army's operational
  manoeuvre group, on the fourth.
- **NATO**: a covering force of British and German armoured
  reconnaissance, the border police at Helmstedt, Panzerbrigade 2 in
  Braunschweig, Panzergrenadierbrigade 1 in Hildesheim and Lynx
  helicopters. The British 1st Armoured Division comes over the Weser on
  turn 2, the 4th on turn 3, the 3rd on turn 5 and the 2nd Infantry on
  turn 7; the American 2nd Armored Division arrives on turns 8 and 9 and
  counterattacks.
- **The bridges**: at the start of every Soviet turn each bridge over
  the Leine, the Oker or the canal with a Soviet unit within 3 hexes is
  blown two times in three and marked with a red cross; then the river
  costs what it would anywhere and the canal is closed there, to supply too. A bridge
  with Soviets on either end is taken whole.
- **Day and night**: on the first day the Soviets have surprise and
  every Soviet attack gains a column; at night units see only the next
  hex, helicopters don't fly, and Soviet attacks lose a column. On clear
  days after the first the RAF gives NATO's attacks a column.
- **Winning**: if the Soviets hold Hanover at the end of a turn, or get
  8 steps off the west edge between the Deister and the canal, they win
  at once. Otherwise each side scores the enemy steps it destroys and
  the towns it holds (Hanover 8, Braunschweig 6, Hildesheim, Salzgitter
  and Hameln 3, Goslar and Helmstedt 1, the rest 2), and the Soviets 3
  VP a step off the west edge. The Soviets must finish 8 VP ahead.
  Computer against computer they win 33 games in 60.

As with the Fulda Gap, it's all a guess. The divisions are those of
1983, the Soviet regiments are numbered by division, the British
brigades too, and the strengths and timings are set for play.

## Science fiction

### Saltmarsh: a hover raid on the Iver Delta, 2187

The Highland Directorate's hover raiders come down out of the western
hills onto the Iver Delta, a drowned plain of salt marsh, tidal channels
and saltpans crossed by one causeway, to cut the Littoral Compact's
convoys on the road north and destroy its forward command post at Port
Iver.

- **Twelve turns**, an hour each, through one night. The Directorate
  moves first.
- **Move, fire, move again**: each turn has a second movement phase after
  combat, and only skimmers (hovercraft) have a second move, so they can
  dash out of the marsh, shoot and slip back.
- **Fire at range**: every unit shoots out to its range (in brackets on
  the counter); missile tanks and mortars reach far. Results disable (no
  moving or firing next turn; a second disable destroys) or destroy;
  attackers never take losses.
- **Overruns**: in the first move a unit can drive into an enemy hex and
  fight there and then.
- **Terrain that favours the hovercraft**: skimmers cross water and
  marsh as easily as flats but can't enter the scrub woods; tanks can
  cross water only at the causeway's bridges; convoys keep to the road.
  There are no zones of control.
- **The Compact**: the command post, Bastion heavy tanks, Harpoon missile
  tanks, Petrel skimmers, mortar carriers, Delta Guard infantry dug into
  the villages, and four convoys coming up the road from the south.
- **The Directorate**: Kestrel skimmers, Corsair heavy skimmers, Javelin
  missile skimmers and Ram light tanks, in two waves.
- **Winning**: every unit is worth points to whoever destroys it (the
  command post 12, convoys 4), the Directorate scores the villages and
  Port Iver if it takes them, and the Compact scores 4 for each convoy
  off the north edge. The Directorate wins if it ends no more than 1 VP
  behind. Computer against computer it comes out about even.

The setting, the units, their numbers and the map are all new; the
mechanics are the genre's common stock, built into the engine so any
game can use them.

### Hollow Station: the siege of a mining colony on Calyx, 2290

The miners of Hollow Station cut into a cavern under the ice and woke
what lived there. Now the Chorus is coming up out of the burrows, more
of it every hour, and the relief shuttle Petrel is nine hours out.

- **Twelve turns** of an hour. The Chorus moves first.
- **The Chorus**: each open burrow no colony unit stands on may give
  up a creature at the start of each Chorus turn (a chance in three):
  drones, spitters that fire 2 hexes, or brutes. No more than 26 are
  above the ice at once, and their losses score nothing.
- **The station**: five domes, the colonists in Operations, four
  squads of security, two miner gangs, a cargo loader in a work frame,
  and two sentry turrets that fire into every assault and sweep every
  creature within 2 hexes at the start of each Chorus turn (40 rounds).
  The domes give a column (Operations two), and their defenders lose a
  step rather than fall back.
- **Sealing**: a miner gang next to an open burrow with none of the
  Chorus in it can bring it down with charges (Orders): no more comes
  out of it, it's worth 2 VP, and one time in three the gang loses a
  step doing it.
- **Winning**: the Petrel lands at 09:00; from then colonists on the
  landing pad at the start of a colony turn go aboard, for 6 VP each.
  The Chorus scores the domes it holds at the end and 6 for each group
  of colonists it takes. The colony must finish 4 VP ahead. Computer
  against computer it wins 30 games in 60.

### Terminator Line: the dusk offensive on Tarn, 2311

Tarn is an airless moon that turns once in thirty days, so the line
between its day and its night crawls across the ground at a walking
pace. The Inner Concord's landing force comes down on the night side and
attacks west behind the dusk, toward the mass driver at Sable Port that
throws the Free Holds' ore into orbit.

- **Fourteen turns** of six hours. The Concord moves first, landing at
  the east edge over the first three turns.
- **The terminator**: the night side is shaded on the map, and it moves
  west a column at the start of every turn. A unit in the dark is seen
  only from next door; one in the sunlight is seen from 5 hexes off,
  and any attack or barrage on a hex in the sunlight gains a column.
  The dusk reaches Kell Dome on turn 4, Orrin's Pit on turn 8 and Vesta
  Dome on turn 12, and never reaches the port.
- **The ground**: Concord jump troops bound over crater rims and
  boulder fields at a point a hex; Holders on foot pay 2. The Long
  Rille can be crossed by tracked units only on the haul road, and
  attacks across it are at half strength. The domes and the mine give a
  column, and their defenders lose a step rather than retreat; the
  mass driver gives two, and its blast walls one more.
- **The Holders**: militia in the domes, at the mine and at the port,
  armed ore haulers, and mining lasers that fire 3 hexes. Vane's Free
  Company of mercenaries lands at the west edge on turn 6.
- **Winning**: the Concord wins outright if it holds Sable Port at the
  end. Otherwise it scores Kell Dome (3), Orrin's Pit (4) and Vesta Dome
  (4) and Holder steps, the Holders Concord steps, and the Concord must
  finish 10 VP ahead. Computer against computer the Concord wins 27
  games in 60, 6 of them by taking the port.

### Far Suns: exploration and conquest among the stars

The one game where you build your own units. Two empires, the Concord
and the Kesh, each begin on a homeworld somewhere in a cluster of forty
suns, and neither knows where the other is.

- **Forty turns**, the Concord moving first. The cluster is the same
  every game, but what circles each sun is dealt afresh, and so are the
  homeworlds: two of eight places far apart, so you don't know which
  way the enemy lies.
- **The stars**: yellow and orange suns often have good worlds, red
  dwarfs and blue giants mostly ice and bare rock. A world is a garden,
  ocean, jungle, desert, ice world or barren rock, with room for 2 to 8
  billion people and some ore. A star is explored once a ship of yours
  has passed next to it (two hexes off, for a scout); a coloured dot by
  it shows its world, and the Star panel tells what you know. Nebulae
  cost 2 to cross, hide what's in them, and make it harder to hit.
- **Industry**: every turn each of your worlds pays its people and its
  ore, less the upkeep of your warships. Select a world of 3 people or
  more and *Build*: scouts, colony ships, escorts, cruisers,
  dreadnoughts (from a world of 6) and starbases, which guard a world
  and never move. New ships can move at once.
- **Settling**: a colony ship at a star with a free world can
  *Colonize* it: a colony of 1, growing by 1 every third turn up to
  what the world holds. At one of your colonies it can *Settle*,
  adding 1.
- **Natives**: many worlds are inhabited (mammals, birds, reptiles,
  sea-dwellers, insect hives, machines). Their star can't be entered
  until warships have pacified them; a colony on a pacified world
  starts with 2. They never attack, but fight back.
- **War**: there are no zones of control and no retreats; warships next
  to an enemy hex attack it together. A world loses people only once
  the ships over it are gone, and a world with enemy warships next to
  it is blockaded: it pays nothing, builds nothing and doesn't grow.
- **Winning**: take the enemy's homeworld (its last person) and you win
  at once. If neither falls, the empire with more people wins at the
  end. Computer against computer the two sides win about equally
  often, four games in five end with a homeworld taken, on turn 34 on
  average.

### Mandible: the harvest war of the hives of Kessa

Kessa is a world of long years and short autumns, and the thinking
insects of its hive-cities store all summer for the winter. Between the
Ochre Mound and the Cinder Mound lies a valley of wild grain, and every
autumn both hives send their harvest columns into it. The hive with
the fuller larder at the first frost wins.

- **Fifteen turns** of a day. The Ochre Hive, from the north edge,
  moves first; the Cinder Hive comes from the south. Both are in full
  view. The map is the same turned about, and so are the armies, with
  each caste moved one along the cycle.
- **Food**: grain lies in the fields (5, or 10 in the two rich ones and
  on the island at the ford), and everything that dies leaves a body
  where it fell (a Crusher 4, other warriors and Voices 3, a worker 1),
  for either hive. A worker on food can Gather up to 8 of it (Orders),
  which ends its move; laden, it pays half as much again for every hex,
  and it Unloads on any hex of its own mound. A cut field turns to
  stubble.
- **Workers** can't fight, have no zone of control, take no room and
  are hit last in a stack; they can't go into an enemy zone of control
  unless a warrior of theirs is there already. Each mound keeps six in
  the valley. A dead worker drops what it carried.
- **The castes**: Crushers break Scythers, Scythers cut down Rippers,
  Rippers gut Lancers, and Lancers pierce Crushers. Each attacker adds 1
  if a defender is of the caste it's good against, and 1 more if it
  comes from the defenders' rear (each hive faces the other). Castes
  don't share a hex. Crushers wade the Sallow for 1, Rippers scuttle
  through sporewood and scree for 1.
- **Charges and command**: a Crusher or Lancer that hasn't moved can
  Charge: 2 more to move and double strength in its attacks, then it's
  winded through its next turn (every hex costs double). Warriors more
  than 3 hexes from a Voice of their hive, or cut off from it, are out
  of command: half speed and strength, and no charging. Overruns need 5
  to 1, and a D result stuns a stack for its next turn.
- **Winning**: the fuller larder at the end; by 15 or more, a great
  harvest. Computer against computer the Ochre Hive wins 28 games in
  60, the Cinder Hive 30, and 2 are drawn; about a third are great
  harvests. The grain is mostly gone by the sixth day, and the rest of
  the game is a fight over the dead in the middle of the valley.

The game is after Howard Thompson's *Chitin: I*, a Metagaming
microgame of 1977: its rock-paper-scissors castes, its harvest and its
cannibal arithmetic. The world, the names, the map and the numbers are
new.

### The Quiet: Juniper Falls, Oregon, October 1957

A week after Sputnik went up, something else came down in the hills
above Juniper Falls: a mill, a depot, a main street and the people who
run them. Now some of the townsfolk have gone quiet. One side is the
Quiet, the things growing in them; the other is the town, the Sheriff,
the deputy and the doctor and whoever they can win over.

- **Twelve turns** of four hours, from Saturday morning to dawn on
  Monday. The Quiet move first. Everyone is in plain sight, but the
  town can't tell the taken from anyone else: every resident not with
  the town is drawn the same and moves for the Quiet. The Quiet move
  (or hold, with Stay put) five of them a turn; the rest wander about
  their business afterwards, so the town only knows that some of the
  ones that moved were steered. Each person has an influence (from the
  paperboy's 2 to the pastor's 19), a strength and a speed.
- **Taking people**: a taken resident next to a free one can take them
  over (Orders), once a turn, harder the more influence the victim
  has. The town's people within 3 hexes (only next door indoors, half
  as often at night) may see it, and expose both; free townsfolk who see
  it turn wary, and so does a victim who fights it off. The Quiet can't
  steer the wary or take them.
- **Talking**: a town unit next to a resident can talk to them, which
  ends its turn: the odds depend on both influences, and are better
  with the wary and worse with the skeptical. A free resident won over
  joins the town (and a wary one tells who they saw); a taken one may
  give itself away. Either kind turns skeptical if it doesn't work, so
  a failure tells nothing.
- **Fighting**: the town lays hands only on the exposed and on the
  Pod; the Quiet may fall on anyone with the town, but a taken resident
  who fights is exposed. Beaten Quiet are mostly taken alive and tied
  up, and work free if no townsman is beside them at the end of a
  turn; a beaten townsman may be dragged off and come back taken.
- **Captives and the Pod**: next to a captive the town can Ask (it may
  rule out buildings, or give up the Pod's) or Treat (the doctor is
  better at it): one freed joins the town, and the evidence makes
  everyone easier to convince. The Mother Pod is hidden in one of ten
  buildings, chosen afresh each game; a town unit that walks into one
  searches it.
- **Winning**: kill the Pod (strength 12, two hits) and the town wins
  at once. Otherwise at dawn on Monday the town wins if its people hold
  at least half the influence of everyone left in Juniper Falls, free,
  taken and captive alike. Computer against computer each side wins
  about half of 600 games; the town kills the Pod in about a third of
  them.

The game is after Michael Price's *They've Invaded Pleasantville*, a
TSR minigame of 1980: its secret take-overs, the townsfolk who wander
when the invader doesn't steer them, influence and observation, and the
hidden headquarters. The town, its people, the map and the numbers are
new.

## Fantasy

### Nightspire: the storming of the Witch-King's citadel

For three hundred years Malgrith the Witch-King has ruled the Ash Wastes
from Nightspire, a black citadel among dead mountains. Now his horde is
over the Greywater and on the road to Aldermere, and the men of
Aldermere, the elves of Silverwood and the dwarves of Ironhold march the
other way to end him.

- **Twelve turns**, three days of dawn, day, dusk and night. The
  Alliance moves first. At night units see only the next hex and the
  dead gain a column attacking.
- **The map**: 24 by 14 hexes from Aldermere on the west edge to
  Nightspire in the east: Silverwood, where elves move freely, the
  Ironhills, where dwarves do, the Greywater and its bridge at
  Greyford, the Fenmire, the Barrows, the Black Tower and the Ash
  Wastes. Nightspire can be attacked from only three hexes.
- **The Alliance**: knights, men-at-arms, longbowmen and outriders of
  Aldermere; wardens, archers and riders of the elves; and from the
  second turn the dwarves' axes and crossbows, with a siege engine on
  the third. Archers support attacks from two or three hexes.
- **The Dark Host**: orc warbands and wolf riders, the Black Guard in
  the citadel, hill and cave trolls, a wyvern that flies over
  anything, skeleton legions, barrow-wights and dread riders.
- **Heroes**: Prince Aldric, Lady Elowen and Brokk Stonehelm against
  Malgrith, Uzgar, Vesska and Morrowgast. They don't count for
  stacking and can't attack alone; with an attacking unit they give
  their lead in columns (the Witch-King 2, the rest 1), and in a hex
  attacked they take it away. Brokk gives one more against walls.
- **Spells**: Malgrith, Vesska the hag and Morrowgast the lich each
  cast one spell a turn from a pool of power that comes back a point a
  turn. Sheep turns a regiment or a hero within three hexes into a
  sheep, on 4 or more (Malgrith 3, and one more near Elowen); Bolt
  takes a step; Raise brings up a band of skeletons. Sheep can't
  fight: the Dark Host scores 2 for each one it kills (4 for a hero)
  and the Alliance 1 for each it drives off the west edge, so sheep
  want an escort. A sorcerer's spells die with the sorcerer: kill
  Vesska and her sheep are themselves again, and the same for
  Morrowgast or Malgrith.
- **Winning**: holding Nightspire, or for the Dark Host Aldermere, at
  the end of a turn wins at once. Otherwise each side scores enemy
  steps, places held (Aldermere and Nightspire 10), sheep and heroes;
  Malgrith is worth 10. The Dark Host must finish 10 VP ahead to win.
  Computer against computer it wins 33 games in 60. The end of the
  game tells what became of every hero who was turned into a sheep.
- **Music**: a jig on pipes and tabor while the Alliance is winning, a
  slow dirge while the Dark Host is (10 VP ahead or more), a sad sting
  when an Alliance hero is slain and a fanfare when a Dark one is. `M`
  or Options > Music turns it off, apart from the sound effects.

The world, its people and its numbers are all made up; the mechanics
are the engine's, with spells built on a game's own orders.

### The Ember Road: the flight from the dragon

Ashkarr the Ember Wyrm has woken under the Cinder Peaks and the Dale of
Corrow is burning. Its people load their carts and take the Ember Road
west to Wardenford, the keep on the one bridge over the Lenn, while
Margravine Isolde's knights and militia hold off the kobold horde behind
them. It is a race, not a siege: the Dalesfolk win by getting away.

- **Eight turns**, two days of morning, afternoon, evening and night.
  The Dalesfolk move first. In the evening units see two hexes, at
  night only the next.
- **The map**: 28 by 14 hexes from the far bank of the Lenn in the west
  to the Cinder Peaks in the east: Hollin, Thornwick, Brackenmoor and
  Ashby, the Greenwold, and the road and the trail that cross the river,
  at Wardenford and Miller's Ford. Nothing else crosses it, except what
  flies.
- **The Dalesfolk**: six columns of refugee carts and the Lantern of
  Hollin, which can't fight and take losses last; knights, men-at-arms,
  militia, crossbows and the rangers of the Greenwold; the Wyrmbane, a
  great crossbow on the keep; Margravine Isolde and old Hallam the
  wyrm-hunter, heroes who lead attacks as in Nightspire.
- **The Ember Horde**: Ashkarr, who flies, and attacks a column up
  unless Hallam is in the hex; drakes; eight kobold warbands and two of
  slingers; and the Cinder-sworn, coming over the peaks on turn 2.
- **Fire**: once a turn, except at night, the dragon breathes fire at
  a hex up to two away. Each unit there may lose a step (carts on a 3,
  troops on a 4, inside Wardenford only on a 6), and meadow, farmland,
  woods and villages catch fire. A hex on fire can't be entered by
  carts, even along the road, and costs everyone else two more. On the
  Horde's next turn it burns out and stays burnt: scorched earth,
  charred woods that hide nobody and give no cover, villages in ruins.
  A wood on fire may set the next wood alight. The map is painted again
  as it burns, and the burnt hexes are kept in the save.
- **Winning**: if the Horde holds Wardenford at the end of a turn it
  wins at once. Otherwise the Dalesfolk score 2 VP for each step of
  carts off the west edge and 4 more for the Lantern; the Horde 3 for
  each cart destroyed, 6 for the Lantern and 1 for every hex it sets
  alight. Both score enemy steps and the villages they hold; the
  dragon is worth 12. The Horde wins if it finishes no more than 8 VP
  behind. Computer against computer it wins 30 games in 60.

The world and its numbers are made up. The fire is built on the
engine's `alter(hex, terrain)`, which any game can use to change the
map in play.

### Dracula: the hunt through London, October 1893

Lucy Westenra is dead and does not rest, and the Count is in London
with his boxes of Transylvanian earth, scattered across the city by
his carters. Professor Van Helsing, Dr Seward, Jonathan and Mina
Harker, Lord Godalming and Quincey Morris mean to find the boxes, and
him. One side is the Count, whom nobody sees; the other the hunters,
who see only what he leaves behind. The computer is the referee that
keeps his secrets, whichever side it plays, so the game needs no third
player; two people can play at one screen, passing it over between
turns.

- **Fourteen turns**, nights and days, from the night of 1 October.
  The Count moves first. He is not on the map for the hunters unless
  he shows himself: when a hunter walks into his hex (and stops next
  to him), when he fights, when he passes next to a hunter standing
  watch, or when he is caught by day away from his earth.
- **The map**: London, 22 by 14 hexes from Bayswater and Chelsea to
  Seward's asylum and Carfax on the Essex marshes, with the Thames
  across it. Nobody crosses the running water but by a bridge, and
  there are none below London Bridge.
- **The Count**: by night he moves 6 as a man, who may feed, as a wolf,
  who fights hard, as a bat, who flies 9, or as a mist, who can't be
  fought. By day he walks 3 as a man, and must end the day on a box of
  his earth, where he sleeps and heals; if he doesn't, he is seen, and
  loses a step (the game warns you before you end the move). Unfed for
  two nights, he weakens. Once a day, from a box, he can send a box or an empty crate
  to another house; the hunters only hear that the carters delivered
  something.
- **Victims**: a bite in houses, mansions or slums makes a victim, who
  sickens at dawn unless a hunter is with her, dies at three, and
  rises at the next dusk as a bride unless a hunter stands in her
  room. The morning papers report each bite, except in the slums,
  where only half are noticed. Brides fight by night and lie helpless
  by day. Lucy is one already.
- **The hunters** go 5 by day, in cabs, and 4 on foot by night. A hunter standing on a crate can search it,
  and earth there is sterilised with the Host. Van Helsing and Seward
  give transfusions; Jonathan can ask the carters' books about one
  crate; a hunter who stands still keeps watch. If Mina is ever alone
  at night beside the Count he may visit her, but after that Van
  Helsing can hypnotise her, and she tells them the district he is in.
  Renfield raves in his cell when his Master is near.
- **Fighting**: by night the hunters lose two columns against the
  Count (one with Van Helsing's crucifix); by day they gain one, and
  three against brides asleep in their coffins. The undead lose two columns
  attacking Van Helsing.
- **Winning**: the hunters win if they destroy the Count, or sterilise
  every box so that he must flee. The Count wins with three brides
  walking at once, or if Mina is his (three visits), or if he is still
  in London after the seventh day. Computer against computer the
  hunters win about half the games (289 in 600), nearly always by
  finding him; the Count wins mostly by lasting the week.
- **Music**: a waltz by night and a march by day, and stings when a
  bride rises or the undead are staked.

The game is after Steve Jackson's *Undead* (1981): the Count and the
hunters moving in secret on a map of London, the boxes and the empty
crates, bites that turn into brides, transfusions and watches by the
bed, the Count's shapes and day moves. The computer takes the place of
its referee. The map, the rules and the numbers are new; the people
are Bram Stoker's, from *Dracula* (1897).

## Playing

The screen is laid out like the wargames of the early '90s: a menu bar
on top, the map, a column of panels on the right (the date, the weather,
the score, the objectives and who holds them, the phase, and an arrow
pad), and a row along the bottom (the selected unit, the orders and the
log).

The screen fills the window. The window enlarges the game's pixels by a
step that keeps them crisp (1½, 2, 2½... times), and the game lays its
screen out at whatever size is left: the panels keep their size and the
map takes the rest, so a bigger window shows more of the map, and one
big enough moves up a step to bigger counters and text. A window taller
than it is wide gets the upright layout: the map on top and the panels
in columns underneath.

- **Moving**: tap one of your units; what it can't reach goes dark. Tap
  a lit hex to move there. Roads are quickest. Moving next to an enemy
  unit (into its *zone of control*) stops a unit, unless a friendly unit
  is already there, and a unit can't move straight from one enemy zone to
  another. Select a stack and all its units show in a strip in the corner
  of the map; tap one there (or the stack again) to pick it, or *Whole
  stack*.
  *Undo* takes back moves until you bump into the enemy.
- **Fighting**: enemy hexes you can attack are shaded red. Tap one and
  every unit that can join is outlined in green; tap your hexes to leave
  them out. Artillery joins from up to its range (in brackets on the
  counter), and the defender's guns in range help defend. The bottom
  panel shows the odds, the column shifts (terrain, rivers, armour in the
  open, air power) and what each roll of the die would do. *Attack!*
  rolls it. A city's defenders don't retreat: they lose a step instead.
  Win a hex and you may advance into it.
- **Steps**: most units can lose a step and fight on weaker (a pale band
  across the top of the counter); the last loss destroys them.
- **Supply**: a unit cut off from its side's map edges (by the enemy or
  their zones of control) gets a red corner: it moves at half speed and
  attacks at half strength.
- **Fog of war**: you only see enemy units near your own. Where you last
  saw them is marked with a faded counter and a `?`.

| Key | |
| --- | --- |
| Arrows, or drag the map | scroll |
| `+` `-` | zoom (three sizes, from the whole map to big counters with hex numbers) |
| `N` | next unit (or next target in combat) |
| `U` | undo a move |
| `E`, Space | end the phase |
| `A`, Enter | attack |
| `K` | the whole stack |
| `C` | find the selected unit |
| `T` | the combat results and terrain charts |
| `L` | the log |
| `G` | hex grid on or off |
| `P` | NATO symbols or pictures on the counters |
| `M` | music on or off (in a game that has music) |
| Esc | cancel, or the menus |
| `?` | help |

The Options menu sets how well the computer plays (Easy, Normal, Hard),
how fast it moves, the sound effects, the music (in a game that has
some), and which sides it plays. The game saves
itself to `~/.crossroads.json` at the start of every player turn and
when you quit; Continue on the title screen picks it up.

### Apps

```bash
./crossroads --build-app ~/Applications
```

writes `Crossroads.app` with the game's icon. It holds a copy of the game
and the engine and starts with the Python that built it.

```bash
./crossroads --build-android ~/crossroads-android
```

writes a Buildozer project for an Android app, with the same `build.sh`
(Docker) and `tar` as blobber and the tilerpgs. The app uses the Kivy
front end (`grognard/kivyshell.py`); `--kivy` runs that on the desktop
too, if Kivy is installed. Held upright, a phone gets the upright layout:
the map on top and the panels in columns underneath.

The APK is signed with a debug key kept in
`~/.android-keys/org.grognard.<game>/` (shared with blobber and the
tilerpgs, one folder per app), made by the game's first build and used by
every one after, so a new build installs over the old. Back that folder up: with a different key,
a phone won't take the new build without uninstalling the old one first.

## The engine

`grognard/` holds the engine, which knows nothing about any one game:

| Module | What it does |
| --- | --- |
| `hexgrid.py` | flat-topped hexes in columns (odd columns half a hex down), named `CCRR` as on a printed map; distances, neighbours, lines, rings, and the pixel shape of a hex at each zoom |
| `terrain.py` | the stock terrain, river and road tables, and the patterns they're painted with (grass, fields, trees, pines, hills, rough, marsh, water, villages, cities, snow) |
| `units.py` | units and unit types: NATO symbol, movement class, zone of control, armour, anti-tank, artillery |
| `rules.py` | the board, and the Engine: the sequence of play, movement, zones of control, stacking, supply, reinforcements, exits, combat, retreats, advances, victory points, fog of war, saving |
| `ai.py` | the computer player |
| `counters.py` | the counters: NATO symbols or little pictures, unit sizes, the numbers in a 3×5 font, reduced and out-of-supply marks |
| `render.py` | paints the whole map once per zoom: terrain, grid, terrain edges, rivers along hexsides, roads and railways |
| `view.py` | the map on screen: scrolling, zoom, units, highlights, flags, names |
| `widgets.py` | the panels, each a widget, and how they're laid out wide and upright at any size, and how big a screen a window gets |
| `game.py` | the menu bar, the modes (title, play, dialogs, menus, charts), input, animation, the computer's turns, saving and settings |
| `gfx.py`, `font.py`, `png.py` | the framebuffer, the bitmap font and PNG screenshots (from blobber) |
| `textfont.py` | the size of the smooth font the windows draw text in |
| `sound.py` | synthesized effects and music (blobber's players) |
| `tkshell.py`, `kivyshell.py` | the Tk and Kivy windows |
| `build.py` | the icon, the macOS app and the Android project |

### Text

The game lays out its text in its own pixels (640×480 at the least). When the window
can draw text itself (Tk and Kivy both can), the framebuffer doesn't draw
text into its pixels; it records each string, where it goes, its colour
and its shadow, and the window draws them over the scaled-up picture in
a real font (Tk's default font, Roboto on Kivy), sized so capitals are
about 7 of the game's pixels tall. The window also measures text for the
game, so wrapping and centring fit the font. A box drawn over recorded
text (a dialog over the map) hides it, as it would hide pixels. The
counters' tiny numbers stay pixels: they're part of the counter.
Screenshots (`--shot`) and the tests without a window use the bitmap
font. A game can choose a font with `FONT = dict(family='Georgia',
size=1.0, bold=False)`.

### The rules

The rules are the classic ones, and each part can be changed by a game:

- **Sequence**: each turn every side in `ORDER` has a player turn:
  reinforcements arrive, supply is traced, it moves, then it attacks.
  `ON_TURN(engine, side)` and `ON_END_TURN(engine)` hook in, and can
  keep their own state in `engine.flags`, a dict that's saved with the
  game. If `ON_END_TURN` ends the game, `SUDDEN_DEATH` isn't looked at.
- **Movement**: movement points, terrain costs by movement class, roads
  at their own cost (and over rivers: bridges), rivers adding to the cost
  of crossing (or forbidding it), weather multiplying costs off the
  roads. A unit may always move one hex if it hasn't moved. Entering an
  enemy zone of control ends a move; moving from one to another isn't
  allowed; friendly units cancel enemy zones where they stand.
  `ENTER_COST(engine, unit, a, b, cost)` can change the cost of any
  step, along a road or not, or forbid it with None (Trafalgar's wind). `ROAD_CUT(engine, a, b)` says when the road
  between two hexes can't be used (a blown bridge): movement and supply
  then go as if it weren't there.
- **Stacking**: `STACK` units a hex (HQs don't count), or the terrain's
  own `stack`. `ROOM(engine, hex, unit)` can forbid a unit a hex
  besides (Mandible's castes, which don't share).
- **Combat**: adjacent units attack one hex together, each once a turn,
  each hex once a phase. Artillery adds its strength from up to its
  range, or bombards alone (and can't be hurt doing so). Up to
  `DEFENSIVE_FIRE` (2) of the defender's guns in range add their
  strength to the defence against an assault (not a bombardment).
  `CAN_SUPPORT(engine, unit)` can keep a gun from firing at all (out of
  arrows, in the dark). Attacks across a river (`halve`) and by units
  out of supply are at half strength. The odds, rounded down, give a
  column of `CRT`; terrain `shift`s it (and an objective's own `shift`:
  fortifications), armour attacking into the `open` without anti-tank
  or armour defending shifts it one right, air power one right when the
  weather allows, and `COMBAT_SHIFTS(engine, hex, attackers, support)`
  adds any others. `ATTACK_STRENGTH(engine, hex, attackers, support,
  att, notes)` can change the attack's strength before the odds are
  worked out (one kind of unit good against another), adding words to
  `notes` for the odds panel. `CAN_ATTACK(engine, unit)` can keep a
  unit out of every attack (a bystander), and `CAN_TARGET(engine, hex)`
  can rule a hex out as a target (the Quiet's neighbours, whom the town
  won't touch on a hunch). Results are step losses, retreats, exchanges and
  eliminations. Defenders who can't retreat stand and lose another step
  between them; in terrain that says `stand` (cities) they lose a step
  instead of retreating at all. Attackers may advance into an emptied
  hex.
- **Supply**: traced from `SUPPLY[side]['from']` (map edges `'N'`, `'S'`,
  `'E'`, `'W'` or hexes) up to `range`, through hexes free of the enemy
  and of their zones (unless friendly units hold them); roads count half.
  Out of supply: half movement, half attack. A weather's `airdrop` names
  a side that's supplied regardless. `SUPPLY_SOURCES(engine, side)`
  gives `(hexes, range)` instead, for sources that move (commanders a
  unit must be in reach of; with none left, nothing is supplied);
  `SUPPLY_WORD` names it in the log and the unit panel ('command'); and
  a unit type with `supply: False` never runs short.
- **Fog of war** (`FOG = True`): enemy units show within 2 hexes of your
  own (`spot`, 3 for reconnaissance), or 1 where they're in terrain that
  blocks sight (`los: False`), or in weather with its own `spot`; units
  that fought are seen for the rest of the turn. `SPOT(engine, spotter,
  unit, spot)` can set how far each unit is seen from each other one
  (the night side of a moon), or return None for a unit that isn't seen
  at all, even next door (a vampire in a crowd).
- **Walls and fences**: a hexside kind with a `shift` (the stock
  `wall`, -1) shifts an attack when every unit attacking from next door
  comes across one; the stock `fence` (drawn with `posts`) only slows
  movement.
- **Held units**: a unit with `release` set to a turn sits where it is,
  not moving or attacking, until that turn (Pickett's infantry during
  the cannonade).
- **Optional rules for fast mechanized war** (Saltmarsh uses them all):
  - `PHASES = ['move', 'combat', 'move2']` adds a second movement phase
    after combat, for units with a second movement allowance `m2`;
    `PHASE_NAMES` renames phases.
  - `RANGED = True`: every unit attacks anything within its `range` (at
    least the next hex), not only its neighbours.
  - `OVERRUN = True`: in the first movement phase a unit can move into
    an enemy hex and attack it there, alone; if the hex is cleared it
    moves in, if not it stops next to it. Either way its move and its
    attack for the turn are spent. A type or unit with `overrun: False`
    can't.
  - `ZOC = False`: no zones of control.
  - Combat results `D` (disabled: no moving or attacking in the unit's
    next turn; disabled again, it's destroyed) and `X` (destroyed) for a
    game's own `CRT`.
  - A unit's `vp` is what destroying it is worth to the enemy, and
    `EXITS` can name the `types` that may leave (convoys).
- **Victory**: objectives held (each with `vp`, `owner` at the start, and
  `for`, the side it counts for), `STEP_VP` for each enemy step
  destroyed, `EXITS` for units leaving by an edge, and `SUDDEN_DEATH`
  hexes; `VICTORY(engine)` decides, returning (winner, words), or the
  side with more VP wins. `SCORE(engine, side)` sets what the panels
  show; `HIDDEN_SCORE = True` shows the player only their own until
  the end.
- **Production** (Far Suns uses it): each side has a treasury
  (`TREASURY` at the start), and `INCOME(engine, side)` is added to it
  at the start of its turn. `BUILDS` names what can be built: each a
  dict with `name`, `cost`, `about` and `unit`, the unit's spec. In
  the first movement phase a side builds at its yards (any unit whose
  type says `factory`, or `BUILD_SITES(engine, side)`), unless
  `CAN_BUILD(engine, side, kind, hex)` gives a reason not to; the
  orders panel shows *Build...* when a unit at a yard is selected, and
  the `treasury` widget the money and the income. Built units can move
  at once; `ON_BUILD(engine, unit)` can name them.
- **Units made in play**: `engine.spawn(spec)` puts a new unit on the
  map, and saves keep it; `SETUP(engine)` is called once at the start
  of a new game to deal out a map afresh (Far Suns' worlds and
  homeworlds, using `engine.rng`), and `engine.remove(unit)` takes one
  off without a fight.
- **Terrain changed in play**: `engine.alter(hex, terrain)` makes a
  hex another of the game's terrains (the Ember Road's woods burnt to
  stumps). Saves keep the change, the map is painted again, and a new
  game starts from the map as it was.
- **A game's own orders**: `ACTIONS(engine, unit)` gives the active
  side's unit buttons, `[(label, key, why not)]` (`why not` None when
  it can), and `ACT(engine, unit, key)` carries one out (Colonize,
  Nightspire's spells). `ACT` can add `('sound', name)` and
  `('popup', hex, text, colour)` to `engine.events` for the screen.
- **Sides that never move**: a side in `SIDES` but not in `ORDER` has
  no turns and no player (Far Suns' natives); its units are everyone's
  enemy. `BRIEFING = False` keeps each side from knowing where the
  other starts.
- **A last word**: `END_WARNING(engine)` gives a reason for a human
  player to think again before ending a phase (the Count away from his
  earth by day), or None; they can end it anyway or go back.
- **Hooks**: `ON_MOVE(engine, unit, path)` after every move (exploring),
  `ON_ELIMINATE(engine, unit, hex)` when a unit is destroyed (a
  homeworld falling ends the game), and `engine.say(text, side)` for a
  line in the log only that side reads.

### The computer player

`ai.py` plays through the same Engine calls as a person, one action at
a time, so the screen shows each move. It sees only what its side can see,
remembering where it last saw each enemy unit (and it begins knowing the
enemy's starting positions, as the player does).

Moving, it first chooses garrisons for the objectives it must hold (the
strongest defenders in reach, as many as the danger calls for), then
scores every hex each unit can reach: closeness to the objectives it
wants to take or hold and to the exit edge; the terrain; supply; the
enemy strength that could reach the hex against the strength of the
stack there; and, for artillery, how many enemy hexes and held
objectives it would cover. Fighting, it works out the expected value of
every attack it could make (from the combat table's outcomes, weighing
steps lost on each side, retreats and ground taken), makes the best,
looks again, and stops when nothing is worth it.

With the fast rules it also weighs overruns among the places a unit can
move, keeps in range of targets rather than next to them, and after the
fight (the second move) thinks first of getting clear. Attacking sides
hunt enemy units worth 4 VP or more (Saltmarsh's convoys), and units
whose job is to leave the map (`EXITS` with `types`) head steadily for
the edge.

Far Suns has its own computer player (`Strategist`, in the game's
script): it builds what it lacks (scouts while there are stars to
explore, colony ships while there are free worlds, warships while
there's income to keep them), sends scouts to the nearest unexplored
stars and colony ships to the best worlds for the trip, and gives its
warships missions: defend the homeworld, then, once it's strong
enough, take the enemy's; defend colonies, raid the enemy's, and
pacify the natives on the best worlds. A fleet gathers two hexes from
its target, where it can see what's there, and goes in together.

A side's `posture` ('attack' or 'defend') sets the balance; a unit can
have its own (the 4th Armored attacks while the rest of the Americans
defend), or one that starts on a given turn: `posture=('attack', 9)`.
Skill (Options) adds noise to its judgement and makes it settle for
worse odds.

```bash
./crossroads --simulate 20
```

plays 20 games between computer players and reports who won: a measure
of a scenario's balance (Crossroads comes out about even).

### Making a game

A game is a script that defines a handful of names and calls
`grognard.run()`. See `crossroads` for a complete one; `saltmarsh` for
one with the optional rules, its own unit types, NATO symbols drawn with
`@grognard.symbol`, counter pictures, terrain with a hovercraft movement
class, and its own panel colours; `pickett` for walls, fences, held
units, its own combat table, combat shifts and a turn hook (ammunition
running short), and its own font; `chapultepec` for a fortress
terrain, cliffs, a walled grove worked out in code, a side that gets
stronger when an objective falls, and victory decided by ground rather
than points; `belem` for units that join whichever side is
winning (two copies of each, one brought on by `ON_TURN`) and weather
that changes how far units see; `trafalgar` for a game at sea:
ships on a map of open water, the wind worked out in `ENTER_COST`, its
own widget (the wind) and its own counter symbol and picture; and
`farsuns` for production, units made in play, a map dealt out by
`SETUP`, its own orders, a side that never moves, and its own computer
player; and `tours` for a unit type of its own (spearmen who cancel the
cavalry's shock), `ON_ELIMINATE` (a leader's death), and a VP bonus
kept in `engine.bonus` (the plunder); and `severn` for a side that
gives up when it has lost half its steps (`engine.finish` from
`ON_TURN`), a ship that supports from the water, and a movement class
of its own for moving through woods; and `heights` for units that can't
fight and must get away (`EXITS` with `types`), a crossing closed until
a given turn (`ENTER_COST`), and night; and `roundtop` for a
one-time rule kept in `engine.flags` (the 20th Maine's charge: made
ready in `ON_TURN`, used in `COMBAT_SHIFTS`, spent once the unit has
attacked) and terrain of its own (the crest, Big Round Top, Plum Run);
and `maida` for a river worked out in code from the row where its south
bank begins, and both sides able to break (`engine.finish`); and
`carrhae` for horse archers made as a support type that runs out of
arrows (`CAN_SUPPORT`, with the quivers in `engine.flags`), a march
slowed under fire (`ENTER_COST`), its own sounds of battle, and the
stock computer player taught to ride back to the camels (`AI_CLASS`);
and `sanjuan` for a river that can be crossed only at fords (one of
them closed until a given turn, in `ENTER_COST`), a leader as a
counter of his own who helps the attacks he joins, and losses dealt
out at the start of a turn (`engine.take_losses` from `ON_TURN`); and
`rorkes` for a barricade and an inner wall worked out in code from the
hexes they enclose, ammunition that runs out (in `engine.flags`), a
building set on fire, a unit carried out of it by `ON_TURN`, and
the stock computer player taught to keep out of the flames (`AI_CLASS`);
and `pegasus` for a canal and a river that can be crossed only on
their bridges (hexsides of their own with no cost but along a road),
night, and a bonus for crossing a bridge (`ON_MOVE`); and `drvar` for
a leader who must escape off the map (`EXITS` with `types`) and whose
death ends the game (`ON_ELIMINATE` and `ON_TURN`), turns of different
lengths (`TURN_NAME`), and weather that supplies one side from the air;
and `fulda` for helicopters (a support type with a movement class of
its own that flies over everything, grounded at night by
`CAN_SUPPORT`), a sound of its own added to `sound.EFFECTS`, exits
from only part of an edge, and a game ended by `ON_END_TURN`; and
`hastings` for units that leave the line by themselves (moved and
disabled from `ON_TURN`, after the Norman steps were counted in
`engine.flags`), an objective with its own `shift` and `stand`, and
victory decided by an objective and a leader rather than points; and
`agincourt` for a hexside of its own (stakes, which horses pay more to
cross and attack across worse), a game built on `DEFENSIVE_FIRE`,
`STEP_VP` that differs by side, and a computer player that keeps its
line (`AI_CLASS`); and `cowpens` for support units that fire a set
number of volleys and must fall back to a leader to load again, and
postures that change on a given turn; and `tanga` for hidden things
dealt out by `SETUP` (the hives) and set off by `ON_MOVE`, a sound of
its own, popups, and a ship supporting from the harbour; and
`nagashino` for guns that must reload (a turn's firing recorded in
`ON_TURN`, checked in `CAN_SUPPORT`), units that never move (`m=0`),
and hexsides worked out in code along a column; and `belleau` for
losses taken while moving (`ON_MOVE` and `engine.take_losses`) and
units held until a given turn for an evening attack; and `terminator`
for light that differs from hex to hex and moves every turn (`SPOT`,
`COMBAT_SHIFTS` and the shading drawn by `DRAW_MAP`), a movement class
that bounds over rough ground, and a computer player that keeps to the
dark (`AI_CLASS`); and `hollow` for an enemy made in play every turn
(`engine.spawn` from `ON_TURN`) out of places that can be closed with
an order (`ACTIONS`), units that score by being taken off the map on
a given turn, turrets that sweep the ground round them, and a
computer player that sends its miners out and its colonists to the
pad (`AI_CLASS`); and `itter` for a castle wall worked out in code
round the hexes it encloses, with a gate of its own, a runner whose
escape brings the relief sooner (`arrive` changed from `ON_TURN`), and
a gun that shells the walls only once the tank it was hunting is gone
(`CAN_SUPPORT`); and `northag` for rivers and a canal worked out in
code from where their banks lie, bridges blown in play (kept in
`engine.flags`, taken off the roads by `ROAD_CUT`, drawn by `DRAW_MAP`), a
border drawn as a hexside that costs nothing, and a strip of enemy
country as a terrain of its own; and `sealion` for reinforcements
sunk or held back on their way in (`ON_END_TURN`, before they arrive),
ships on a sea that land units can't stop in (water with `stack` 0,
ships that take no room) and objectives that only one side scores; and
`cuba` for units hidden in a different place each game (`SETUP`),
militia raised every turn (`engine.spawn`), losses that score
differently by side (`STEP_VP`) and some that don't score at all
(`ON_ELIMINATE`); and `mandible` for food carried by units (picked
up and put down with `ACTIONS`, the load kept in the unit's spec and
shown by its type's `values`), units made in play every turn and from
`SETUP`, stacks of one kind only (`ROOM`), strength added in code
(`ATTACK_STRENGTH`: castes, facing and charges), command traced from
units that move (`SUPPLY_SOURCES`), overruns only at long odds
(`ENTER_COST`), terrain changed in play (`engine.alter`), a widget of
its own, and a computer player that harvests (`AI_CLASS`); and
`juniper` for secret identities: every unit made by `SETUP`, so that
a change of side (its spec's `side`) and of colour is kept in saves, a
side whose units are drawn like everyone else's (each counter's own
`colour`, which the minimap uses too), what may attack and be attacked
(`CAN_ATTACK`, `CAN_TARGET`), a limit on how many units a side moves
(`ENTER_COST`) while the rest wander (`ON_TURN`), units seen from
anywhere (`SPOT`), and one computer player for both sides, the town's
working only from what the town can see (`AI_CLASS`); and `dracula`
for hidden movement: a unit nobody sees even next door (`SPOT`
returning None), taken off the map during the other side's turn and
put back on it in its own (`ON_TURN`), met by enemies who walk into
its hex (`ON_MOVE`), things on the map that aren't units (crates and
victims, kept in `engine.flags` and drawn by `DRAW_MAP` differently
for each side), changes of shape in the unit's spec, and a computer
player that tracks where he could be from what the hunters have seen;
and `cork` for bridges blown and mended with orders (`ACTIONS`;
the crossing costed by `ENTER_COST`), a way off
the map that opens in play (`ON_END_TURN` rather than `EXITS`), places
burnt for VP, and a computer player that falls back from line to line
and knows when to go (`AI_CLASS`).

- `ID`, `TITLE`, `SUBTITLE`, `INTRO` (pages), `HELP` (pages added to the
  engine's), `ICON` (a function registered with `@grognard.icon`)
- `SIDES`: each a dict with `id`, `name`, `adj`, `colour` and `ink` for
  its counters, `posture` for the computer, and `about`, told to whoever
  plays it; `singular: True` for a name that takes a singular verb
  ("the Union takes the Angle")
- `ORDER`, `TURNS`, `START` (a date) and `TURN_PARTS` (`['AM', 'PM']`),
  or `TURN_NAME(turn)`
- `MAP`: rows of characters, one a hex, and `LEGEND` for any not in the
  stock one (`.` clear, `:` fields, `f` woods, `F` forest, `h` hills, `r`
  rough, `m` marsh, `t` town, `C` city, `~` water, space for off the map)
- `TERRAIN`, `HEXSIDES` and `ROAD_TYPES`: changes to the stock tables
  (each entry merged over the stock one)
- `ROADS`: `(kind, [waypoints])`, each leg running straight from one hex
  to the next
- `RIVERS`: `(kind, [sides])` for rivers, streams, walls and fences,
  each side `'0603/0703'` (between two hexes), `'1417:SW,S,SE'` (a
  hex's sides by direction) or a pair of hexes (`pickett` works its
  fences out in code)
- `LABELS`, `OBJECTIVES`, `SUDDEN_DEATH`, `EXITS`, `STEP_VP`, `VICTORY`,
  `SCORE`
- `UNITS` (see `units.py` for every field), with `hex` to start on the
  map or `arrive` and `at` to come later; `UNIT_TYPES` to add or change
  types
- `WEATHER` (by turn) and `WEATHER_TYPES`, `AIR` (who has air power),
  `SUPPLY`, `STACK`, `FOG`, `CRT`, `DEFENSIVE_FIRE`, `COMBAT_SHIFTS`
- `PANELS`: the widgets on the right and along the bottom (`date`,
  `weather`, `victory`, `objectives`, `phase`, `scroll`, `minimap`,
  `treasury`, `unit`, `orders`, `log`), and `CHROME`, their colours. A game can add
  widgets of its own with `@grognard.widget('name')`, terrain patterns
  with `@grognard.pattern('name')` and NATO symbols with
  `@grognard.symbol('name')`.
- `COMBAT_SOUND`: the sound of a fight when no unit has its own
  (`'gun'` by default; `'swords'` for blades). A unit or type's `fight`
  is its own (`'bow'` for archers); a barrage booms.
- `MUSIC`: tunes by name, synthesized and cached in `~/.cache/<game>`
  (the notation is described in `sound.py`), and `MOOD(engine)`, the
  name of the loop that should play now (without it, `'main'`). A tune
  with `loop: False` is a sting: an `('music', name)` event in
  `engine.events` plays it once, the loop stopping for it (Nightspire's
  fallen heroes). The Options menu and `M` turn music off; `--mute`
  turns off both.
- `STYLE = 'pictures'` for little pictures on the counters instead of
  NATO symbols; `ZOOM` for the zoom a game starts at; `FONT` for the
  smooth text's font.
- `REACH = colour` tints the hexes a selected unit can reach, for a
  map too dark for the usual darkening of the rest to show (Far Suns).
- A terrain's `glyph`, `fn(surface, cx, cy, scale, hex)`, draws a
  picture in the middle of each of its hexes (Far Suns' suns), and
  `DRAW_MAP(game, surface)` draws over the map every frame (what a side
  knows of each star). A unit type's `values(unit)` says what its
  counter's numbers are (a world's people), and `under: True` puts it
  beneath the other units in its hex, and last to take losses.
- `AI_CLASS`: a computer player of the game's own, a subclass of
  `grognard.ai.AI`, for a game the stock one can't play. Besides moves
  and attacks its `next_action()` may return `('build', kind, hex)` and
  `('act', unit id, key)`.

### Testing

```bash
./run_tests.py
```

runs the engine's tests (hex geometry, and the rules on a tiny scenario),
then each game's in its own Python: the map and units checked, computer
games played out, every screen and widget drawn wide and upright, a
player's moves, undo and attack through the screen, saving and loading,
a fuzz of random keys and taps, and the Tk window. `--long` fuzzes more,
`--no-gui` skips the window, and `KIVY_PYTHON` names a Python with Kivy
to test that window too.

```bash
./crossroads --selftest
```

checks the map, the units and the supply sources, draws every screen and
plays a computer game.

```bash
./crossroads --shot out.png --keys "new:us,enter,enter,enter,enter,enter,+"
```

plays a list of keys without a window and saves the screen as a PNG
(`new:SIDE` starts a game against the computer, `watch` one between
computers, `tap:X:Y` taps, `wait:N` lets N seconds pass). Other flags are
`--mute`, `--kivy` and `--scale 2`.
