"""J6868: one picture per cut for HOS 136 picture plan v02 (narration hos136_long_natural_v03, 603.565 s).

Keyed by cut id P<part>:<line><letter>, where <line> is the line number in LINES_v03.json. `starts` = the first
words the cut must sit on (checked against WORD_TIMINGS by the retime tool, so a timing change can't shift pictures).
Kinds: F = Flow plate (Nano Banana 2.1 still 0 cr, then one Veo 3.1 - Lite clip), C = our own code diagram (0 cr),
A = credited archive picture with parallax (0 cr), K = chapter or end card (0 cr).

Rules carried from 128 (CHIEF_RULING_PICTURES_v03.md) and the J6620 Lite test:
- Flow text is one continuous shot, names its year and place, never asks for text, and never names a person
  (people by look and dress: the constants below). All text is added in the edit.
- Each clip: one slow camera move and at most one small motion. Nobody picks up, turns over, hands over, tears,
  peels or pours anything. Rows marked {'hold_still': True} already show the action in the still and stay still
  (slow push in the edit, no clip, 0 cr).
- No people shown harmed; the fireball is never shown over people; weapon pictures are conceptual, no blueprints.
- Labels four words or fewer; text cards at most 3.8 s (the retime tool enforces both).
- A and C rows name their backdrop. Diagrams sit on the paper texture or a darkened clip, never blurred or slowed.
"""

OPP = 'a very thin American physicist in his late thirties with close-cropped dark hair and a narrow face, in a loose grey suit'
TELLER = 'a heavy-browed Hungarian-born physicist in his mid-thirties with thick dark eyebrows and wavy dark hair, in a tweed jacket'
BETHE = 'a broad-faced German-born physicist in his late thirties with a high forehead and swept-back dark hair, in a rumpled cardigan'
KONO = 'a young bespectacled American theorist in his early thirties with neat dark hair, in shirtsleeves and a narrow tie'
COMPTON = 'a tall American physicist in his fifties with a neat grey moustache, in a dark three-piece suit'
SEGRE = 'a compact Italian-born physicist in his late thirties with receding dark hair and thick eyebrows, in a white lab coat'
BAIN = 'a lean American physicist in his early forties with short fair hair, in a khaki field shirt'
FERMI = 'a short balding Italian-born physicist in his mid-forties with a long nose, in a khaki field jacket'

PAPER = 'full-frame house diagram on the moving period-paper texture of the house code-graphic kit'
DARK = lambda cut, what: f'{cut} Lite clip ({what}) at normal speed, darkened 45% under the diagram (no blur, no slow motion)'
HOLD = {'hold_still': True}

# ARCHIVE keys -> wanted picture. Every one is opened and looked at before it is used (retime tool step 3).
ARCHIVE = {
 'TRINITY_FIREBALL_016S': 'Trinity fireball about 0.016 s after detonation, Berlyn Brixner / LANL, US government, public domain',
 'TRINITY_TOWER': 'Trinity 100-foot shot tower, July 1945, LANL / US Army, public domain',
 'LA602_COVER': 'Los Alamos report LA-602 cover sheet, August 1946 (declassified), US government, public domain',
 'LOS_ALAMOS_1940S': 'Los Alamos Tech Area street, c. 1944: wartime huts, parked cars and a few people walking (US Army, public domain)',
 'TRINITITE': 'trinitite sample, green glass from the Trinity site, Commons free licence',
 'BASE_CAMP_1945': 'Trinity Base Camp huts, 1945, LANL / US Army, public domain',
 'TRINITY_CLOUD': 'Trinity cloud rising, seconds after detonation, LANL, public domain',
}

# J6868 run 3 (claudecode, 23 Dec 2026): every ARCHIVE picture downloaded, opened and looked at. Files are kept off git
# (images are gitignored) in ~/_desk/J6868cc3/dl; source + SHA-256 let anyone re-fetch the same bytes.
ARCHIVE_OPENED = {
 'TRINITY_FIREBALL_016S': dict(source='https://commons.wikimedia.org/wiki/File:Trinity_Test_Fireball_16ms.jpg', px='1483x1000', sha256='4051fb602835982a83618266dedb87a773a9033e598870dfc0c7f2fb08d4d3e6',
   licence='Public domain (US government; Berlyn Brixner / LANL, PA-98-0520)', looked='Black-and-white dome of the fireball on a flat horizon, dust skirt at its foot, black sky. No people, no structures. Matches.'),
 'TRINITY_TOWER': dict(source='https://commons.wikimedia.org/wiki/File:Trinity_tower.jpg', px='800x954 (portrait)', sha256='ad89eaa458cb9f45905d27056eb826ef6585726fa6aac09c97a4648c53c6856e',
   licence='Public domain (US government), July 1945', looked='Steel lattice tower with the shot cab on top, cumulus sky, mountains behind, two Army trucks and a jeep at the base. Matches. Only 800 px wide: show as a framed print on a dark backdrop, not full frame.'),
 'LA602_COVER': dict(source='https://web.archive.org/web/2020id_/https://fas.org/sgp/othergov/doe/lanl/docs1/00329010.pdf (FAS copy of the LANL report, page 2)', px='PDF 22 pages, 603x783 pt', sha256='59d8b38647354c91731a147e6fc26d2c64016e88dc7d3a4e894ac3ca13683a45',
   licence='Public domain (US government report, approved for public release)', looked='Page 1 is a stamp/routing sheet only (do not use). Page 2 is the title page: "LA-602", "August 14, 1946", "IGNITION OF THE ATMOSPHERE WITH NUCLEAR BOMBS", report written by E. J. Konopinski, C. Marvin, E. Teller; black redaction bars and stamps. Use page 2: P2:29b whole page, P2:30a the title line only.'),
 'LOS_ALAMOS_1940S': dict(source='https://commons.wikimedia.org/wiki/File:Los_Alamos_Tech_Area.jpg', px='635x391', sha256='69a471581b65a3bc236f4456689e005bcda00b67efccd39462fe5941f096c899',
   licence='Public domain (United States Army, c. 1944)', looked='Street in the Tech Area: wooden huts, two-storey lab blocks, 1940s cars and trucks, a few people walking. Matches the period. REPLACES the first pick File:Los_Alamos_aerial_view.jpeg, which when opened turned out to be a modern colour aerial (1990s buildings, full car parks) and is rejected. Small: framed print on a dark backdrop.'),
 'TRINITITE': dict(source='https://commons.wikimedia.org/wiki/File:Trinitite_from_Trinity_Site.jpg', px='1920x1083 (thumb of 4000x2256)', sha256='a1e17a0dd86d400430e65a0f23dd40032e313a7699667cb98fc6b428b867eb6c',
   licence='CC BY-SA 3.0 (Commons uploader; credit in the description)', looked='One green, bubbled glassy lump on a plain white sheet with a soft shadow. Matches.'),
 'BASE_CAMP_1945': dict(source='https://commons.wikimedia.org/wiki/File:Trinity_basecamp.jpg', px='1920x1539 (thumb of 2188x1754)', sha256='5d6911ec68e2bcc636f39d6721e326705e7bdef1e2b053ab3bdf36a6e8774dd0',
   licence='Public domain (US government), c. May 1945', looked='High view of Base Camp: rows of huts, trucks, an Aermotor windmill bottom right, flat desert and mountains. Negative number in the bottom-right corner: crop it out. Matches.'),
 'TRINITY_CLOUD': dict(source='https://commons.wikimedia.org/wiki/File:Trinity_Detonation_T%26B.jpg', px='1624x956', sha256='d6668f4da5e221b3606b43d91f4a38a27f022814865eb2317e029cf3d08f7464',
   licence='Public domain (US Department of Energy), 16 July 1945', looked='Orange-tinted cloud rising on its stem seconds after detonation, low dust along the horizon. No people. Matches.'),
}

BEATS = {
 # ---------------- Part 01: The Chalkboard Scare (no chapter card) ----------------
 'P1:01a': ('F', 'Could the', 'Pre-dawn New Mexico desert, July 1945: a lone hundred-foot steel tower stands on flat scrubland under a deep blue sky with distant mountains; the camera pushes in slowly toward the tower.', {'label': ['COULD IT IGNITE?']}),
 'P1:02a': ('F', 'No and', 'A 1942 university seminar room in Berkeley, California: a green chalkboard covered in neat chalk equations in warm lamplight, chalk dust hanging in the beam; slow push in.', {}),
 'P1:03a': ('C', 'Three years', 'Own house diagram, chalk on slate: a small hot patch of air glows; heat arrows pour out of it into cold darkness faster than one small spark arrow adds heat; the patch fades.', {'label': ['AIR COOLS FASTER']}, {'backdrop': PAPER}),
 'P1:03a2': ('C', 'physicists proved', 'Same diagram, next step: the cooling arrows grow longer than the spark arrow can ever be; the patch goes dark.', {}, {'backdrop': PAPER}),
 'P1:04a': ('F', 'Yet before', 'A 1944 Los Alamos, New Mexico timber laboratory at night: a small metal sample sits under a glass cover on a wooden bench beside a brass counter whose needle flickers; slow push in.', {}),
 'P1:04b': ('F', 'forcing a', 'Base Camp in the New Mexico desert at dawn, July 1945: small white paper scraps hang in the still air above packed sand, lit low and gold by the sunrise; the camera holds, then eases in.', {}, HOLD),
 'P1:05a': ('F', 'Nearly four-fifths', 'A sunny park in New Mexico today: a person in a light jacket breathes in calmly, soft visible air swirling gently around their face; slow push in.', {}),
 'P1:05b': ('C', 'seventy-eight percent', 'Own house diagram: a glass cylinder of air fills with blue nitrogen pairs to the 78% mark, with oxygen and a thin sliver of other gases above.', {'data': ['78% nitrogen']}, {'backdrop': PAPER}),
 'P1:06a': ('F', 'In July', 'Sunlit exterior of a 1942 stone university building in Berkeley, California, eucalyptus trees in the summer haze; the camera drifts slowly toward one open upstairs window.', {'when': ['Berkeley, July 1942']}),
 'P1:06b': ('F', 'leading theorists', f'Inside a 1942 Berkeley seminar room, {OPP} sits at the head of a long oak table among a few seated colleagues, listening, a chalkboard of notes behind them; slow push in.', {'who': ['J. Robert Oppenheimer (1904–1967)']}),
 'P1:06b2': ('F', 'test whether', 'Berkeley, California, July 1942: close-up of a chalk-dusted green slate with neat rows of chalk equations beside an open window, summer light falling across it; slow push in.', {}),
 'P1:07a': ('F', 'Then Edward', f'Berkeley, 1942: {TELLER} stands at a green chalkboard beside two chalk circles drawn close together, his chalk hand resting still against the slate; the room behind him silent; slow push in.', {'who': ['Edward Teller (1908–2003)']}),
 'P1:08a': ('F', 'Nobody feared', 'Berkeley, California, 1942: close-up of a single wooden match burning with a small steady orange flame on a dark desk; the camera holds and eases in slowly.', {'label': ['NOT ORDINARY FIRE']}),
 'P1:09a': ('C', "Teller's mystery", 'Own house diagram, chalk on slate: two small nuclei drawn as circles move together and merge with a bright flash.', {'label': ['NUCLEAR FUSION']}, {'backdrop': PAPER}),
 'P1:10a': ('C', 'What if', 'Own house diagram: a small glowing core at centre; a thermometer bar beside it climbs to tens of millions of degrees as a ring of air around it turns orange.', {'data': ['tens of millions °C']}, {'backdrop': PAPER}),
 'P1:11a': ('C', 'Could two', 'Own house diagram: two nitrogen-14 nuclei (7 protons each) slam together and fuse, releasing a burst of energy arrows.', {'label': ['NITROGEN FUSION?']}, {'backdrop': PAPER}),
 'P1:11b': ('C', 'release fresh', 'Same diagram, next step: the energy heats the next ring of air, and a dotted question-mark arrow asks whether that ring fuses too, ring after ring.', {'label': ['A RUNAWAY CHAIN?']}, {'backdrop': PAPER}),
 'P1:11b2': ('C', 'air in', 'Same diagram: the rings spread outward one after another across a sketched globe, each one a question mark.', {}, {'backdrop': PAPER}),
 'P1:12a': ('F', 'Imagine standing', 'Berkeley, 1942, at eye level beside a green chalkboard full of chalk circles and arrows in warm lamplight, chalk dust hanging in the beam; the camera slowly slides along the board.', {}),
 'P1:12b': ('F', 'realizing one', 'A calm night sky over the dark California hills in 1942, stars bright and still above a quiet town; the camera tilts slowly up into the stars.', {}),
 'P1:13a': ('F', 'Oppenheimer paused', f'A 1942 university office at dusk: {COMPTON} sits at a wooden desk under a green study lamp reading a typed page, a black telephone beside him; slow push in.', {'who': ['Arthur Compton (1892–1962)']}),
 'P1:13b': ('F', 'then handed', 'A 1942 Berkeley study: a typed memo lies on a wooden desk beside two sharpened pencils and a slide rule under a warm lamp; slow push in.', {}),
 'P1:14a': ('F', 'Why did', 'Night over the California coast in 1942: a deep calm sky with a thin band of dawn light at the horizon; slow pan along the horizon.', {}),
 # ---------------- Part 02: Checking the Sky ----------------
 'P2:K': ('K', '', 'Chapter card: Checking the Sky (case file desk)', {}),
 'P2:15a': ('F', 'Hans Bethe', f'A sunlit 1942 physics room: {BETHE} writes slowly with chalk across a green slate while {KONO} sits at a wooden desk beside a mechanical calculator; slow push in.', {'who': ['Hans Bethe (1906–2005)']}),
 'P2:16a': ('C', 'For the', 'Own house diagram: a balance scale; on one pan "fusion heat in", on the other "cooling out".', {'label': ['HEAT IN, HEAT OUT']}, {'backdrop': PAPER}),
 'P2:16b': ('C', 'in hot', 'Same diagram, next step: the sky ignites only if the heat-in pan sinks; arrows show both sides growing.', {}, {'backdrop': PAPER}),
 'P2:17a': ('F', 'So they', f'1942 physics room: {KONO} reads a printed table of numbers at a desk beside a brass slide rule and a stack of scratch pads under a lamp; slow push in.', {'who': ['Emil Konopinski (1911–1990)']}),
 'P2:18a': ('C', 'Nitrogen nuclei', 'Own house diagram: two nitrogen nuclei, each marked with seven plus signs, approach and swerve apart along curved paths.', {'label': ['7 PROTONS EACH']}, {'backdrop': PAPER}),
 'P2:18a2': ('C', 'so they', 'Same diagram, next step: curved repulsion arrows push the two nuclei apart before they touch.', {'label': ['THEY REPEL']}, {'backdrop': PAPER}),
 'P2:19a': ('C', 'Only a', 'Same diagram, many pairs: of a hundred colliding pairs, only one tiny pair fuses with a small flash; the rest bounce away.', {'label': ['FEW COLLISIONS FUSE']}, {'backdrop': PAPER}),
 'P2:20a': ('C', 'Meanwhile, as', 'Own house diagram: hot air becomes plasma; free electrons drawn as small dots stream between larger charged nuclei.', {'label': ['HOT PLASMA']}, {'backdrop': PAPER}),
 'P2:20b': ('C', 'electrons whip', 'Same diagram, next step: an electron bends sharply past a nucleus and gives off a wavy arrow of X-ray light.', {}, {'backdrop': PAPER}),
 'P2:20b2': ('C', 'brake, pouring', 'Same diagram: wavy X-ray and light arrows stream out of the plasma in every direction.', {'label': ['X-RAYS AND LIGHT']}, {'backdrop': PAPER}),
 'P2:21a': ('C', 'Physicists call', 'Same diagram: the wavy arrows multiply in every direction away from the plasma.', {'label': ['BREMSSTRAHLUNG']}, {'backdrop': PAPER}),
 'P2:22a': ('C', 'Along with', 'Same diagram, next step: light bounces off fast electrons and carries away more energy (inverse Compton).', {'label': ['INVERSE COMPTON']}, {'backdrop': PAPER}),
 'P2:22b': ('C', 'bleeds heat', 'Same diagram: a glowing ball loses heat outward through wavy arrows into a dark cold sky and dims.', {}, {'backdrop': PAPER}),
 'P2:23a': ('F', 'Here was', 'A 1943 physics room at Los Alamos, New Mexico, at night: a green slate covered in neat curves and equations under one lamp, an empty chair in front of it; slow push in.', {}),
 'P2:24a': ('C', 'At every', 'Own house diagram: a steep golden heat-loss curve climbs like a wall; a faint fusion-gain curve stays below it at every temperature.', {'label': ['LOSSES ALWAYS WIN']}, {'backdrop': PAPER}),
 'P2:24a2': ('C', 'energy faster', 'Same diagram, next step: a shaded gap opens between the two curves at every temperature.', {}, {'backdrop': PAPER}),
 'P2:24b': ('C', 'keeping a', 'Same diagram, next step: a safety-factor bar stays above the line at 1 even when the worst-case gain curve is drawn.', {'data': ['safety factor > 1']}, {'backdrop': PAPER}),
 'P2:25a': ('F', 'Trying to', 'A frozen mountain lake in New Mexico under a winter dawn in 1943, thick blue ice stretching to the far shore; slow pan across the ice.', {}),
 'P2:25b': ('F', 'to boil', 'Close-up, New Mexico mountains, winter 1943: a single small spark lands on thick lake ice and winks out at once in dawn light; the camera holds.', {}),
 'P2:26a': ('F', 'Wait then', 'A 1950s American living room at evening: a folded Sunday newspaper magazine lies on a coffee table under a lamp; slow push in.', {'label': ['"THREE IN A MILLION"?']}),
 'P2:26a2': ('F', 'the story', 'A 1950s American kitchen table at evening: the folded magazine lies open beside a cup of coffee under a hanging lamp, columns of unreadable print; slow drift across the page.', {}),
 'P2:27a': ('F', 'Fourteen years', 'A 1959 American library reading room: an open glossy magazine supplement lies on a long wooden table under a green reading lamp; slow push in.', {'when': ['1959']}),
 'P2:27b': ('F', 'a magazine', 'Close-up, 1959 American library: the open magazine page with columns of unreadable print and a black-and-white photo of a desert, warm lamp light; slow drift across the page.', {}),
 'P2:28a': ('F', 'Hans Bethe', 'A 1960s university study in Ithaca, New York: a scholarly journal lies open on a desk beside a typewriter and a pipe under warm light; slow push in.', {}),
 'P2:28b': ('C', 'atmospheric ignition', 'Own house diagram: the heat-loss wall again, with the fusion curve far below it.', {'label': ['IGNITION: IMPOSSIBLE']}, {'backdrop': PAPER}),
 'P2:28b2': ('F', 'their wartime', 'Los Alamos, New Mexico, 1943: a quiet office with a green slate of neat chalk curves and a lamp left on over an empty chair at night; slow push in.', {}),
 'P2:29a': ('F', 'After the', 'A Los Alamos, New Mexico archive office in August 1946: a cream report folder rests on an oak desk beside a desk lamp and a rubber stamp; slow push in.', {'when': ['Los Alamos, August 1946']}),
 'P2:29b': ('A', 'Teller, and', 'LA602_COVER', {'fact': ['Report LA-602']}, {'backdrop': DARK('P2:29a', 'report folder on desk')}),
 'P2:29b2': ('F', 'LA-six-oh-two.', 'Los Alamos, New Mexico, August 1946: a closed cream report folder rests squarely on an oak desk under a lamp, a rubber stamp beside it; the camera holds, then eases in.', {}),
 'P2:30a': ('A', 'Its verdict', 'LA602_COVER', {}, {'backdrop': DARK('P2:29b2', 'closed report folder on desk'), 'crop': 'title block only, a different crop from P2:29b'}),
 'P2:30b': ('C', 'to radiation', 'Own house diagram: two bars; "losses to radiation" towers over "gains from nuclear reactions".', {'label': ['LOSSES OVERCOMPENSATE']}, {'backdrop': PAPER}),
 'P2:31a': ('F', 'The sky', 'New Mexico desert at full morning, 1945: a clear pale-blue sky over calm scrubland and distant mountains; slow tilt up into the sky.', {}),
 'P2:32a': ('F', 'Case closed?', 'A 1944 Los Alamos office: a manila folder lies closed on a wooden desk under a lamp; the camera holds.', {}),
 'P2:33a': ('F', 'Not yet.', 'Night at 1944 Los Alamos, New Mexico: one small wooden shack on the pine mesa with a single lit window; slow push in.', {}),
 'P2:34a': ('F', 'Because in', 'Los Alamos, New Mexico, spring 1944: rows of timber laboratory huts on the pine mesa under a grey sky; slow pan along the huts.', {}),
 'P2:34b': ('F', 'inside a', 'Inside a small 1944 wooden lab shack at Los Alamos: a workbench with a brass counter and a glass-covered sample, lit by one bulb; slow push in.', {}),
 'P2:34b2': ('F', 'threatened to', 'Los Alamos, New Mexico, spring 1944: the small wooden lab shack at dusk under heavy grey clouds over the pine mesa; slow push in.', {}),
 # ---------------- Part 03: The Plutonium Trap ----------------
 'P3:K': ('K', '', 'Chapter card: The Plutonium Trap (case file desk)', {}),
 'P3:35a': ('A', 'In early', 'LOS_ALAMOS_1940S', {'when': ['Los Alamos, New Mexico']}, {'backdrop': 'framed print on a dark paper backdrop with a slow push (photo is 635 px; c. 1944, so no 1943 date on screen)'}),
 'P3:35b': ('F', 'New Mexico,', f'Los Alamos, New Mexico, 1943: {BETHE} stands at a chalkboard in a plain timber office, a few colleagues seated at desks; slow push in.', {}),
 'P3:36a': ('C', 'Their simplest', 'Own house diagram, conceptual and simplified (no dimensions): a long tube with one block at each end.', {'label': ['THE GUN PLAN']}, {'backdrop': PAPER}),
 'P3:36b': ('C', 'firing one', 'Same diagram, next step: one block slides down the tube into the other and they join.', {}, {'backdrop': PAPER}),
 'P3:37a': ('F', 'Then, in', 'Oak Ridge, Tennessee, 1944: a large plain concrete reactor building among pine trees at dawn; slow push in.', {'when': ['Los Alamos, April 1944']}),
 'P3:37b': ('F', 'Segrè tested', f'Los Alamos, New Mexico, April 1944: {SEGRE} leans over a brass-and-glass counter on a wooden bench in a small timber lab, watching it intently; slow push in.', {'who': ['Emilio Segrè (1905–1989)']}),
 'P3:37b2': ('F', 'bred inside', 'Oak Ridge, Tennessee, 1944: a long concrete reactor face with rows of small square ports under work lights, no people; slow pan along the face.', {}),
 'P3:38a': ('F', 'His detectors', 'Los Alamos, New Mexico, 1944: close-up of a brass counter dial on a wooden bench, its needle flicking rapidly back and forth; the camera holds.', {'label': ['FAR TOO FAST']}),
 'P3:39a': ('C', 'Reactor plutonium', 'Own house diagram: plutonium atoms drawn as circles; most marked 239, a few heavier ones marked 240.', {}, {'backdrop': PAPER}),
 'P3:39b': ('C', 'plutonium-two-forty.', 'Same diagram: the 240 atoms glow red.', {'label': ['PLUTONIUM-240']}, {'backdrop': PAPER}),
 'P3:40a': ('C', 'Plutonium-two-forty splits', 'Same diagram, next step: a 240 atom splits by itself into two pieces with no neutron hitting it.', {'label': ['SPLITS ON ITS OWN']}, {'backdrop': PAPER}),
 'P3:40b': ('C', 'spontaneous fission', 'Same diagram: a rate bar for 240 rises thousands of times higher than the bar for 239.', {'data': ['thousands of times faster']}, {'backdrop': PAPER}),
 'P3:40c': ('C', 'the rate', 'Same diagram: stray neutron dots stream out across the whole metal.', {'label': ['STRAY NEUTRONS']}, {'backdrop': PAPER}),
 'P3:41a': ('C', 'In a', 'Back to the gun diagram: the block moves slowly down the tube while a millisecond clock ticks.', {'data': ['milliseconds to close']}, {'backdrop': PAPER}),
 'P3:41b': ('C', 'a stray', 'Same diagram, next step: a stray neutron dot arrives before the blocks meet and sparks an early flash.', {}, {'backdrop': PAPER}),
 'P3:41c': ('C', 'blowing the', 'Same diagram: the blocks fly apart in a weak puff before they meet.', {'label': ['A FIZZLE']}, {'backdrop': PAPER}),
 'P3:42a': ('F', 'The gun', 'Los Alamos, 1944: a long chalkboard sketch of a simple tube with a single chalk line struck through it, in a quiet office at night; slow push in.', {}),
 'P3:43a': ('F', 'Why?', 'Los Alamos, 1944: the same quiet office, a lamp glowing over an empty desk; the camera holds.', {}),
 'P3:44a': ('C', 'Because to', 'Own house diagram, conceptual and simplified (no dimensions): a sphere at centre with arrows pointing in from every direction.', {'label': ['SQUEEZE FROM EVERYWHERE']}, {'backdrop': PAPER}),
 'P3:44b': ('C', 'Alamos had', 'Same diagram, next step: the arrows press evenly and the sphere shrinks smaller and denser.', {}, {'backdrop': PAPER}),
 'P3:44c': ('C', 'from every', 'Same diagram: a clock beside it marks millionths of a second.', {'data': ['millionths of a second']}, {'backdrop': PAPER}),
 'P3:45a': ('F', 'In one', 'A long empty American football field at night in 1944, floodlit, white yard lines stretching away; slow push along the field.', {}),
 'P3:45b': ('C', 'travels barely', 'Own house diagram: a light beam crosses three football fields side by side in one microsecond.', {'scale': ['~300 m in 1 µs']}, {'backdrop': PAPER}),
 'P3:46a': ('C', 'How do', 'Own house diagram: arrows pushing outward from a ring turn round and point inward.', {'label': ['OUTWARD TO INWARD?']}, {'backdrop': PAPER}),
 'P3:47a': ('F', 'With explosive', 'A 1944 Los Alamos optics bench: a curved glass lens focuses a beam of warm light to one bright point on a small white screen; slow push in.', {'label': ['EXPLOSIVE LENSES']}),
 'P3:48a': ('C', 'Just as', 'Own house diagram: scattered light rays pass through a curved glass lens and meet at one focus.', {}, {'backdrop': PAPER}),
 'P3:48b': ('C', 'paired blocks', 'Same diagram, next step, conceptual (no dimensions): fast and slow wedges side by side bend a spreading ripple.', {'label': ['FAST AND SLOW']}, {'backdrop': PAPER}),
 'P3:48c': ('C', 'shaped diverging', 'Same diagram: many ripples join into one smooth round wave moving inward.', {'label': ['ONE ROUND SQUEEZE']}, {'backdrop': PAPER}),
 'P3:48c2': ('C', 'one smooth,', 'Same diagram: the inward wave closes evenly on a small sphere at the centre.', {}, {'backdrop': PAPER}),
 'P3:49a': ('F', 'Nobody had', 'Los Alamos, New Mexico, 1945: a blackboard crowded with equations in a dim office, a single lamp on; slow push in.', {}),
 'P3:49b': ('F', 'like it,', 'Los Alamos, 1945: a desk covered in stacked handwritten calculation sheets and a slide rule under a lamp; slow push in.', {}),
 'P3:50a': ('F', 'So Oppenheimer', f'Los Alamos, 1945: {OPP} stands at a window looking out at the pine mesa in morning light; slow push in.', {}),
 'P3:50b': ('F', 'insisted on', 'The Jornada del Muerto desert, New Mexico, spring 1945: an empty flat basin of scrub under a wide sky with mountains far off; slow pan.', {'label': ['ONE FULL TEST']}),
 'P3:51a': ('F', 'Would the', 'The New Mexico desert at dusk, 1945: a half-built steel tower frame against an orange sky; slow push in.', {}),
}

BEATS.update({
 # ---------------- Part 04: Dawn in the Desert ----------------
 'P4:K': ('K', '', 'Chapter card: Dawn in the Desert (case file desk)', {}),
 'P4:52a': ('A', 'On the', 'TRINITY_TOWER', {'when': ['New Mexico, 16 July 1945']}, {'backdrop': 'framed print on a dark paper backdrop with a slow push (photo is 800 px, portrait)'}),
 'P4:52b': ('F', 'test device', 'The Jornada del Muerto desert, New Mexico, before dawn on 16 July 1945: a hundred-foot steel tower with a small shed at its top stands alone on flat scrubland under dark clouds; slow push in.', {'label': ['100-FOOT TOWER']}),
 'P4:52b2': ('F', 'in New', 'The Jornada del Muerto desert, New Mexico, before dawn on 16 July 1945: the wide empty basin of scrub around the far-off tower, dark mountains on the horizon; slow pan.', {'when': ['Jornada del Muerto']}),
 'P4:53a': ('F', 'Scheduled for', 'New Mexico desert before dawn, 16 July 1945: rain streaks across the lone steel tower beneath dark storm clouds, a faint flicker of lightning far off; the camera holds wide.', {'label': ['STORM DELAY']}),
 'P4:53b': ('F', 'forced test', f'Inside a 1945 timber-and-earth control bunker in the New Mexico desert at night: {BAIN} stands beside a panel of switches and a wall clock, rain on the small window behind; slow push in.', {'who': ['Kenneth Bainbridge (1904–1996)']}),
 'P4:53b2': ('F', 'countdown for', 'Inside a 1945 control bunker in the New Mexico desert at night: a round wall clock above a row of switches, rain running down the small window; the camera holds.', {'label': ['~90-MINUTE HOLD']}),
 'P4:54a': ('A', 'Earlier, before', 'BASE_CAMP_1945', {'when': ['Base Camp, 10 miles out']}, {'backdrop': 'the photograph itself, split into two depth layers in the edit with a slow push (no other plate)'}),
 'P4:54b': ('F', 'Fermi famously', f'Base Camp in the New Mexico desert, night of 15 July 1945: {FERMI} sits at a wooden table under a hanging lamp, smiling slightly, a notebook closed in front of him; slow push in.', {'who': ['Enrico Fermi (1901–1954)']}),
 'P4:54c': ('F', 'ten miles', 'The New Mexico desert at night, July 1945, seen from Base Camp: a dark flat plain stretching ten miles to a faint point of light at the far tower; slow pan.', {'label': ["FERMI'S SIDE BET"]}),
 'P4:54c2': ('F', 'Mexico or', 'Earth seen from high orbit at night today, the thin blue band of atmosphere calm over dark land; slow drift.', {}),
 'P4:55a': ('F', 'Bainbridge was', f'Base Camp, New Mexico, night of 15 July 1945: {BAIN} frowns across a wooden table in lamplight, arms folded; slow push in.', {}),
 'P4:55b': ('F', 'the math', 'Base Camp, New Mexico, July 1945: two soldiers in 1940s army uniforms stand guard by a jeep under a dark sky, glancing at each other; the camera holds.', {}),
 'P4:56a': ('F', 'Then, at', 'Inside the 1945 New Mexico control bunker: a round wall clock reads 5:29 in dim light above a row of switches; the camera holds, then eases in.', {'when': ['5:29 a.m.']}),
 'P4:56b': ('F', 'the rain', 'The New Mexico desert just before dawn, 16 July 1945: the storm clouds break apart and a few stars show above the lone tower; slow tilt up.', {}),
 'P4:57a': ('F', 'Imagine holding', 'Base Camp, New Mexico, before dawn on 16 July 1945: a row of observers seen from behind, lying on the sand facing away from the distant tower, dark glass in hand; the camera holds wide.', {}),
 'P4:57b': ('A', 'miles away', 'TRINITY_FIREBALL_016S', {'fact': ['Brighter than noon']}, {'backdrop': 'the photograph itself, split into two depth layers in the edit with a slow push (no other plate)'}),
 'P4:57b2': ('F', 'whole desert', 'The New Mexico desert at dawn, 16 July 1945, seen from ten miles away: the whole empty plain and the far mountains lit bright gold as if at noon, no people; the camera holds wide.', {}),
 'P4:58a': ('F', 'What would', 'The New Mexico desert at dawn, 16 July 1945: a far-off glow lights the whole plain gold and empty, total stillness; the camera holds.', {}),
 'P4:59a': ('F', 'Nothing at', 'Base Camp, New Mexico, 16 July 1945: warm gold light washes over an empty wooden table and a canvas tent wall, nothing moving; slow push in.', {'label': ['SILENT HEAT FIRST']}),
 'P4:60a': ('C', 'Forty seconds', 'Own house diagram: a map line ten miles long from the tower to Base Camp; a pressure ring travels along it while a clock counts to 40 s.', {'data': ['~40 s to cross 10 miles']}, {'backdrop': PAPER}),
 'P4:60a2': ('C', 'crossed those', 'Same diagram, next step: the pressure ring reaches the Base Camp dot and the clock stops at 40 s.', {}, {'backdrop': PAPER}),
 'P4:61a': ('F', 'Separately from', f'Base Camp, New Mexico, dawn on 16 July 1945: {FERMI} stands on open sand in the gold light, looking calmly toward the horizon, notebook in his other hand; slow push in.', {}),
 'P4:61b': ('F', 'with the', 'Close-up, Base Camp, New Mexico, July 1945: an open notebook on a wooden table with a few small torn paper scraps already lying beside it in gold dawn light; the camera holds.', {'label': ['PAPER SCRAPS']}, HOLD),
 'P4:61b2': ('F', 'tiny scraps', 'Base Camp, New Mexico, dawn on 16 July 1945: close-up of a handful of tiny white paper scraps resting on an open notebook page in gold light; the camera holds.', {}, HOLD),
 'P4:62a': ('F', 'Standing in', 'Base Camp, New Mexico, dawn on 16 July 1945: a handful of tiny white paper scraps hang in still air at chest height above packed sand, gold light behind; the camera holds.', {}, HOLD),
 'P4:62a2': ('C', 'them from', 'Own house diagram: a stick-figure height marker of about six feet with scraps drawn falling straight down beside it.', {'scale': ['~6 ft drop']}, {'backdrop': PAPER}),
 'P4:62b': ('C', 'during, and', 'Own house diagram: scraps fall straight down from about six feet before the wave, side by side with the same drop during and after.', {'scale': ['dropped from ~6 ft']}, {'backdrop': PAPER}),
 'P4:63a': ('C', 'As the', 'Same diagram, next step: the shockwave line sweeps past and the falling scraps shift sideways.', {}, {'backdrop': PAPER}),
 'P4:63b': ('C', 'jumped horizontally', 'Same diagram: a measured arrow along the sand shows the scraps landed about two and a half metres away, beside a small sofa outline for scale.', {'data': ['~2.5 m sideways']}, {'backdrop': PAPER}),
 'P4:63b2': ('F', 'about the', 'A plain 1940s American living room in daylight: a small two-seat sofa against a wall, no people; slow push in.', {'scale': ['about a small sofa']}),
 'P4:64a': ('F', 'From that', 'Base Camp, New Mexico, 1945: a notebook page with a short hand-written sum lies on a wooden table beside a pencil in morning light; slow push in.', {}),
 'P4:64b': ('C', 'immediately estimated', 'Own house diagram: one number in, one estimate out: 10,000 tons of TNT.', {'data': ['~10 kilotons (Fermi)']}, {'backdrop': PAPER}),
 'P4:65a': ('C', 'Later measurements', 'Same diagram, next step: a second bar for the full yield, near 21 kilotons.', {'data': ['~21 kilotons (later)']}, {'backdrop': PAPER}),
 'P4:65b': ('C', 'and a', 'Same diagram: a third bar for the modern Los Alamos re-analysis, near 25 kilotons.', {'data': ['~25 kilotons (re-analysis)']}, {'backdrop': PAPER}),
 'P4:65c': ('C', "because Fermi's", 'Same diagram: the energy splits into air blast (the part the scraps measured) and light and heat (the part they could not).', {'label': ['ONLY THE BLAST']}, {'backdrop': PAPER}),
 'P4:65c2': ('C', 'not the', 'Same diagram: the light and heat share glows larger than the blast share.', {}, {'backdrop': PAPER}),
 'P4:66a': ('F', 'Even so,', 'Base Camp, New Mexico, 1945: a few small paper scraps rest on packed sand in low morning sun; slow push in.', {}, HOLD),
 'P4:66b': ('C', 'torn paper,', 'Own house diagram: 10 kt beside 21 kt on a scale of powers of ten; both land in the same box.', {'label': ['RIGHT ORDER OF MAGNITUDE']}, {'backdrop': PAPER}),
 # ---------------- Part 05: The Clear Blue Sky ----------------
 'P5:K': ('K', '', 'Chapter card: What the Equations Proved (case file desk)', {}),
 'P5:67a': ('A', 'When the', 'TRINITY_CLOUD', {}, {'backdrop': 'the photograph itself, split into two depth layers in the edit with a slow push (no other plate)'}),
 'P5:67b': ('A', 'vaporised tower', 'TRINITITE', {'label': ['TRINITITE']}, {'backdrop': DARK('P5:68a', 'clear blue desert sky')}),
 'P5:67b2': ('F', 'glass that', 'The Trinity site, New Mexico, late July 1945: close-up of desert sand scattered with small pale-green glassy beads glinting under a clear blue sky; slow push in.', {}),
 'P5:68a': ('F', 'Overhead, the', 'The New Mexico desert in late morning, July 1945: a clear deep-blue sky over empty scrubland and far mountains; slow tilt up into the blue.', {'label': ['CLEAR BLUE SKY']}),
 'P5:69a': ('F', 'The equations', 'A 1943 Los Alamos office: a green slate of neat chalk curves under a warm lamp, chalk dust in the beam; slow push in.', {}),
 'P5:70a': ('C', 'Because radiative', 'The heat-loss wall diagram once more: cooling always outruns nitrogen fusion.', {'label': ['COOLING ALWAYS WINS']}, {'backdrop': PAPER}),
 'P5:70a2': ('C', 'plasma faster', 'Same diagram, next step: the cooling arrows outrun the fusion arrow again, every time.', {}, {'backdrop': PAPER}),
 'P5:70b': ('C', 'no fission', 'Same diagram: a far larger fusion test bar is added; its fusion curve still stays below the cooling wall.', {}, {'backdrop': PAPER}),
 'P5:70c': ('F', 'larger fusion', 'Earth from high orbit at dawn today, a thin calm blue band of atmosphere over the curve of the planet; slow drift along the horizon.', {}),
 'P5:70c2': ('F', "Earth's atmosphere", 'Earth from high orbit today: the thin blue limb of the atmosphere glows softly over the night side of the planet; slow drift along the limb.', {}),
 'P5:71a': ('F', 'And look', 'A 1940s Los Alamos wooden hallway at dusk lined with closed office doors, one lamp lit at the end; slow push down the hallway.', {}),
 'P5:71b': ('F', 'when nature', 'Berkeley, 1942: the green chalkboard of chalk circles and arrows from the seminar room, now quiet and empty under lamplight; slow push in.', {}),
 'P5:71c': ('F', 'a potential', 'Los Alamos, 1944: the small wooden lab shack bench with its brass counter and glass-covered sample, lit by one bulb; slow pan along the bench.', {}),
 'P5:71d': ('C', 'stray neutrons', 'Own house diagram: the two surprises side by side, each with its answer: "sky: cooling" and "plutonium: implosion".', {'label': ['TWO SURPRISES, TWO ANSWERS']}, {'backdrop': PAPER}),
 'P5:71d2': ('C', 'they did', 'Same diagram: under each answer, a small check mark is inked.', {'label': ['CALCULATED, NOT GUESSED']}, {'backdrop': PAPER}),
 'P5:72a': ('C', 'They calculated', 'Own house diagram: four small icons drawn one after another: a cooling curve, an isotope, a round inward wave, a paper scrap.', {'label': ['CALCULATE, MEASURE, CHECK']}, {'backdrop': PAPER}),
 'P5:72b': ('F', 'reshaped shockwaves', 'Base Camp, New Mexico, dawn on 16 July 1945: a few small paper scraps resting on the sand in long gold light; the camera holds.', {}, HOLD),
 'P5:72b2': ('F', 'checked the', 'Base Camp, New Mexico, dawn on 16 July 1945: a closed field notebook and a pencil rest on a wooden table in long gold light; slow push in.', {}),
 'P5:73a': ('F', 'Nearly three', 'Chicago, Illinois, December 1942: a squash court under the stands of a stadium, a dark tall stack of graphite blocks lit by a few lamps, no people; slow push in.', {'when': ['Chicago, 2 December 1942']}),
 'P5:73b': ('F', 'already lit', 'Chicago, December 1942: close-up of the stacked graphite blocks of the pile in dim lamplight, a slow rising instrument needle on a panel beside it; slow push in.', {}),
 'P5:73c': ('F', 'quietly, with', 'Chicago, Illinois, December 1942: a grey winter afternoon outside the stone stadium, one lit window glowing under the stands; slow push in.', {}),
 'P5:73c2': ('F', 'inside a', 'Chicago, Illinois, December 1942: a squash court under the stone stands of a stadium, a tall dark stack of graphite blocks under a few hanging lamps, no people; slow pan up the stack.', {}),
 'P5:END': ('K', '', 'End card', {}),
})
