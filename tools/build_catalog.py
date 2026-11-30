"""
Builds the master icon catalog: every unique icon the library should contain.

Sources of icon *concepts* (names only, no artwork is copied):
  1. Font Awesome Free (local copy at D:\\window\\svgs, solid + regular) - alias names that share
     identical artwork are merged into one canonical name; the others become search aliases.
  2. EXTRA_CONCEPTS below - icons common in modern sets (Lucide, Material, Tabler, Phosphor)
     that Font Awesome Free does not have.
  3. catalog/gap-concepts.csv - concepts in the Hugeicons free set (MIT, names read from the
     @hugeicons/core-free-icons npm package) that the catalog lacked, renamed to this library's
     convention; the original Hugeicons names are kept as search aliases.
  4. catalog/openset-gap-concepts.csv - concepts still missing that appear in at least two of
     Lucide (ISC), Tabler (MIT), Phosphor (MIT) and Material Symbols (Apache-2.0); names read
     from their npm packages, the "sets" column records which sets have each one.
  Brand logos are deliberately excluded: this project does not draw brand logos.

Output:
  catalog/icon-catalog.csv   name, category, priority, status, aliases, source
  catalog/SUMMARY.md         counts per category / priority / status
"""
import os, re, csv, sys, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from icon_designs import ICONS

# Optional local copy of Font Awesome Free SVGs (names only are read, never artwork).
# Without it, the reference names are taken from the committed catalog/icon-catalog.csv.
FA_SOURCE = os.environ.get('FREEICONS_REFERENCE_SVGS', '')
OUT = os.path.join(ROOT, 'catalog')

# ------------------------------------------------------------------ extra concepts
# Naming follows the same convention as the rest of the library:
#   object first, then modifier  (bell-plus, cloud-slash, file-check)
#   "-slash" for off/disabled, "xmark" for x, "circle-"/"square-" prefix for containers.
EXTRA_CONCEPTS = """
sidebar sidebar-left sidebar-right panel-left panel-right panel-top panel-bottom layout layout-grid layout-list
layout-dashboard layout-columns layout-rows columns-2 columns-3 rows-2 rows-3 kanban app-window
picture-in-picture split-view maximize minimize menu-fold menu-unfold command option-key shift-key enter-key
tab-key escape-key space-key touchpad joystick webcam router modem usb hdmi bluetooth-symbol nfc cast airplay
screen-share screen-share-slash smartwatch scanner battery-charging battery-low battery-warning power-plug
cable signal-low signal-medium signal-slash wifi-slash wifi-low cellular antenna radar
italic-text underline-text heading-1 heading-2 heading-3 heading-4 code-block text-size text-color
list-tree link-plus image-plus image-minus image-slash image-check wrap-text case-sensitive whole-word regex
text-replace find-replace text-cursor text-select letter-case baseline line-height letter-spacing
arrow-undo arrow-redo arrow-sync box-unarchive pin pin-slash bookmark-plus bookmark-minus bookmark-check
bookmark-slash heart-slash heart-plus heart-minus star-slash star-plus flip-horizontal flip-vertical rotate-cw
rotate-ccw resize lasso sparkle sparkles ai-sparkles bot message-bot chat-ai
bell-plus bell-ring bell-dot bell-check badge badge-check badge-alert badge-info badge-xmark badge-plus
badge-minus inbox-arrow-down inbox-arrow-up envelope-plus envelope-check envelope-xmark envelope-search
envelope-dot paper-plane-horizontal outbox drafts spam mail-unread
file-plus file-minus file-check file-xmark file-search file-json file-text file-lock file-key file-clock
file-heart file-star file-question file-warning file-music file-chart file-terminal file-diff file-symlink
folder-xmark folder-check folder-lock folder-search folder-up folder-down folders files folder-heart
folder-star folder-git cloud-slash cloud-check cloud-sync cloud-cog cloud-lock database-backup
database-plus database-zap database-lock server-slash server-cog server-crash hard-drive-download
hard-drive-upload
user-search user-key user-heart user-star user-round users-plus user-circle-plus user-circle-check
user-circle-minus user-circle-xmark user-round-plus user-round-check team avatar
cart-minus cart-xmark cart-check badge-percent discount coupon banknote yen-sign shilling-sign
currency-exchange price-tag scan-line scan-barcode qr-code-scan box-check box-plus
box-minus box-xmark delivery-return contactless credit-card-slash wallet-cards receipt-refund
chart-candlestick chart-scatter chart-donut chart-radar chart-bubble chart-funnel chart-histogram
chart-waterfall chart-spline kpi activity pulse sigma function-square variable pi-symbol percent-circle
git-branch git-commit git-merge git-pull-request git-compare git-fork git-graph braces brackets
square-code terminal-square api webhook container bug-slash plugin blocks component server-network
globe-lock shield-alert shield-slash shield-plus shield-xmark shield-question lock-keyhole lock-open-keyhole
key-round scan-face face-id passkey two-factor otp-code
navigation navigation-slash milestone map-pin map-pin-plus map-pin-slash map-pin-check locate locate-slash
trees scooter tram sailboat plane-landing globe-pin compass-rose
cloud-snow cloud-drizzle cloud-fog cloud-hail sunrise sunset haze moon-star stars eclipse uv-index
thermometer-sun thermometer-snowflake
skip-forward skip-back repeat-one playlist audio-waveform volume-one speaker disc cassette-tape projector
aperture focus flash flash-slash timer timer-slash timer-reset alarm-plus alarm-check camera-slash
camera-rotate video-plus film-slash music-slash headphones-slash
pill pill-bottle first-aid-cross heart-monitor blood-drop vaccine bandage-cross hospital-bed medical-cross
cup-soda croissant salad soup sandwich donut chef-hat cherry grape banana citrus avocado popcorn milk
coffee-bean cupcake noodles taco
bird rabbit turtle snail butterfly bee owl penguin elephant lion pig sheep chicken duck whale dolphin
shark octopus crab bat fox bear monkey giraffe camel deer rat squirrel
tennis-ball skateboard ski surfboard dart playing-cards sword shield-sword target-arrow boxing-glove
racket whistle 
backpack notebook notebook-pen presentation calendar-clock calendar-range calendar-heart calendar-search
calendar-star calendar-dot clock-alert clock-plus clock-check building-2 factory landmark pen-line
pen-fountain pencil-ruler book-plus book-check book-heart book-lock library-books
triangle hexagon pentagon octagon cone cylinder sphere pyramid rectangle-horizontal rectangle-vertical
circle-dashed square-dashed dot spline pen-tool frame grid-3x3 grid-2x2 pipette contrast blend sun-dim
brightness opacity
loader loader-circle octagon-alert octagon-xmark check-check construction life-buoy 
ear ear-slash party-popper balloon confetti verified gem-slash
sofa lamp lamp-desk air-vent washing-machine refrigerator microwave oven thermostat flower flower-tulip
house-plus house-heart house-wifi 
"""

# ------------------------------------------------------------------ categories
# (category, tokens) - the first category whose token appears in the name wins.
CATEGORY_RULES = [
    ('Arrows & Navigation', 'arrow arrows angle angles chevron caret turn rotate repeat sync undo redo up-down left-right '
                            'right-left up-long down-long left-long right-long up-right-from-square expand compress '
                            'maximize minimize move resize share reply exchange sort up-right-and-down-left-from-center '
                            'down-left-and-up-right-to-center up-down-left-right right-from-bracket right-to-bracket '
                            'retweet shuffle down up left right delete-left eject circle-notch'),
    ('Alerts & Status', 'circle-check circle-xmark circle-info circle-question circle-exclamation triangle-exclamation '
                        'exclamation question info xmark check ban badge loader spinner verified octagon alert warning'),
    ('Security', 'lock unlock key shield fingerprint passkey face-id otp two-factor mask user-secret scan-face'),
    ('Users & People', 'id-card id-card-clip user users person people child children baby man woman team avatar hands hand handshake face '
                       'smile grin frown meh laugh kiss sad angry dizzy flushed grimace surprise tired rolling'),
    ('Communication', 'newspaper envelopes-bulk envelope mail inbox outbox drafts spam comment comments message chat phone fax at bullhorn '
                      'paper-plane bell rss podcast voicemail sms address contact tower-broadcast tower-cell walkie'),
    ('Files & Folders', 'clone file files folder folders box-archive archive copy paste clipboard note sticky floppy'),
    ('Text & Editing', 'whole-word find-replace language bold italic underline strikethrough heading text font paragraph align indent outdent list quote '
                       'subscript superscript spell highlighter eraser pen pencil marker signature wrap case regex '
                       'baseline line-height letter cursor i-cursor code-block table'),
    ('Charts & Data', 'timeline square-poll-horizontal square-poll-vertical chart kpi activity pulse sigma function variable pi percent calculator gauge square-root '
                      'infinity equals divide superscript diagram'),
    ('Development', 'robot code git terminal bug api webhook container plugin blocks component braces brackets server '
                    'database microchip memory sitemap network-wired diagram laptop-code puzzle'),
    ('Devices & Hardware', 'laptop desktop mobile tablet computer keyboard mouse touchpad gamepad joystick webcam router '
                           'modem usb hdmi plug battery wifi signal ethernet hard-drive sd-card sim-card print scanner '
                           'tv display headphones headset smartwatch tower satellite radar antenna cellular nfc '
                           'bluetooth cast airplay screen'),
    ('Media', 'guitar drum drum-steelpan play pause stop record forward backward skip volume music audio microphone video film clapperboard '
              'camera image images photo playlist radio speaker disc cassette compact-disc closed-captioning '
              'circle-play aperture focus flash projector headphones'),
    ('Commerce & Money', 'sign cent-sign cart basket bag shop store money dollar euro sterling yen rupee rupiah naira shilling bitcoin '
                         'coins credit-card wallet receipt invoice tag tags ticket barcode qrcode qr scan percent coupon '
                         'discount price cash banknote piggy sack landmark package box gift truck dolly warehouse '
                         'contactless sign-hanging cash-register vault'),
    ('Time & Calendar', 'calendar clock alarm stopwatch hourglass timer history business-time'),
    ('Maps & Travel', 'map location route road compass globe earth signs signpost milestone navigation locate '
                      'plane car bus train tram taxi bicycle motorcycle scooter ship sailboat anchor ferry van '
                      'truck-pickup helicopter rocket passport suitcase luggage hotel bed-pulse gas-pump charging '
                      'traffic parking flag mountain tent campground trees tree caravan cable-car monument '
                      'archway bridge torii vihara mosque church synagogue gopuram kaaba place'),
    ('Weather & Nature', 'thunderstorm clover cloud sun moon star stars snowflake wind tornado hurricane umbrella droplet water rain '
                         'temperature thermometer rainbow bolt lightning meteor smog haze sunrise sunset eclipse '
                         'uv leaf seedling sprout flower plant tree trees mountain volcano fire flame icicles '
                         'snowman wheat hill'),
    ('Health & Medical', 'tablets allergies bacteria bacterium heart-pulse heartbeat hospital medical medkit kit-medical pill pills capsules syringe '
                         'vaccine stethoscope bandage first-aid tooth teeth bone x-ray dna microscope virus viruses '
                         'disease lungs brain notes-medical prescription user-doctor user-nurse wheelchair crutch '
                         'blood vial vials staff-snake truck-medical bed-pulse weight-scale lungs-virus head-side'),
    ('Food & Drink', 'pizza burger hotdog bacon egg cheese bread cookie cake candy ice-cream apple lemon carrot pepper '
                     'fish shrimp drumstick mug coffee cup wine beer martini champagne whiskey bottle utensils spoon '
                     'bowl jar plate kitchen blender mortar croissant salad soup sandwich donut chef cherry grape '
                     'banana citrus avocado popcorn milk cupcake noodles taco bowl-food glass-water'),
    ('Animals', 'cat dog horse fish dove crow frog hippo spider otter kiwi dragon worm mosquito shrimp cow paw '
                'feather bird rabbit turtle snail butterfly bee owl penguin elephant lion pig sheep chicken duck '
                'whale dolphin shark octopus crab bat fox bear monkey giraffe camel deer rat squirrel locust bugs '
                'tick'),
    ('Sports & Games', 'tennis-ball surfboard futbol football basketball baseball volleyball golf hockey table-tennis bowling chess dice '
                       'dumbbell medal trophy award swimming running skateboard ski skiing surf dart cards '
                       'playing-cards sword gamepad ghost puzzle target bullseye boxing racket whistle person-biking '
                       'person-swimming person-running person-skiing person-snowboarding'),
    ('Education & Office', 'graduation school backpack book books notebook ruler compass-drafting chalkboard '
                           'presentation briefcase building city industry factory landmark library paperclip stamp '
                           'pen-nib pen-fountain glasses diploma apple-whole user-graduate award'),
    ('Design & Shapes', 'cube cubes flip-horizontal flip-vertical lasso swatchbook spiral splotch burst heptagon slash square-full circle square triangle diamond hexagon pentagon octagon shapes cone cylinder sphere pyramid '
                        'rectangle dot spline pen-tool bezier vector layer frame grid crop palette brush paint '
                        'fill eye-dropper pipette swatch contrast blend brightness opacity sun-dim wand magic '
                        'sparkle sparkles object-group object-ungroup draw-polygon'),
    ('Home & Living', 'bathtub chair rug stairs elevator restroom mattress-pillow toilets-portable house home sofa couch lamp lightbulb fan air-vent door window bath shower toilet bed washing '
                      'refrigerator microwave oven thermostat faucet sink trash recycle broom soap pump-soap '
                      'shirt shirt vest socks mitten hat glasses ring gem umbrella-beach person-shelter tent'),
    ('Accessibility', 'ear ear-slash universal-access braille hard-of-hearing assistive-listening-systems '
                      'audio-description sign-language eye-low-vision wheelchair wheelchair-move person-cane'),
    ('Tools & Construction', 'hammer wrench screwdriver screwdriver-wrench toolbox trowel trowel-bricks helmet-safety '
                             'construction tape stapler magnet scissors gavel bucket ladder tractor snowplow dumpster '
                             'sheet-plastic tarp pallet boxes-stacked cubes-stacked weight-hanging scale-balanced '
                             'scale-unbalanced scale-unbalanced-flip oil-can bore-hole oil-well'),
    ('Interface', 'crosshairs thumbs upload download app-window bars ellipsis grip gear gears sliders filter magnifying-glass search plus minus toggle table-cells '
                  'table-list layout sidebar panel columns rows kanban app-window window split command option shift '
                  'enter tab escape space menu eye star heart bookmark thumbtack pin link trash ban power '
                  'circle-half square-check square-plus square-minus border expand compress pager '
                  'arrow-pointer hand-pointer computer-mouse sparkles bot'),
]

# Fallback words for hugeicons-free concepts only, used when CATEGORY_RULES finds nothing.
# Kept separate so the categories of existing (drawn, live) icons never shift.
GAP_CATEGORY_HINTS = {
    'Interface': 'ai intelligence super dashboard view gallery carousel drag drop unfold fold expander scroll '
                 'separator preference toggle field input dropdown form custom customize setup configuration '
                 'option options more look pocket sidebar layout panel panels status loading slide zoom '
                 'notification notifications segment radial tips login account switch',
    'Design & Shapes': 'pathfinder squares squircle ellipse oval artboard keyframe keyframes ease stroke cap join '
                       'edge bend skew perspective transparency rhombus trapezoid parallelogram torus cuboid prism '
                       'arrange distribute align between dashed centerline bounding canvas sketch origami spirals '
                       'shape geometric union intersect exclude unite outline material texture colors color '
                       'transition mirror reflex round straight diameter radius 3d squircle',
    'Text & Editing': 'alphabet pilcrow ligature typography type caption captions subtitle footnote kerning tracking '
                      'smallcaps paragraph left-to-right right-to-left translate translation language languages '
                      'content writing quill',
    'Charts & Data': 'analytics analysis sorting statistics trend trending trade market estimate covariate qq '
                     'parabola hyperbole sine sin cos cosine tangent math summation root radical equal less '
                     'greater inequality approximately congruent obtuse acute angle matrix algorithm structure '
                     'hierarchy workflow flowchart flow node subnode',
    'Development': 'web programming software source repository pipeline console script server stack seo api '
                   'developer frameworks open-source matrix neural network installing update updates system '
                   'shared internet global hotspot',
    'Security': 'password validation validated verified authorized security secure secured firewall biometric '
                'encrypt protection access incognito anonymous iris license spy',
    'Commerce & Money': 'gold delivery shipping shipment cashback payment pay transaction profit sale promotion '
                        'loyalty voucher order limit stop-loss riyal dirham lari peso franc lira ruble pound '
                        'investment auction taxes savings money product store',
    'Sports & Games': 'workout equipment yoga gym gymnastic gymnastics badminton cricket curling fencing frisbee '
                      'kayak paragliding treadmill skipping trampoline push-up punch punching boxer boxing '
                      'champion podium medal racing ice-skating roller skate swimming water-polo game games '
                      'domino tic-tac-toe joker rubiks maze',
    'Users & People': 'body finger hand-pointing pointing gesture touch swipe tap hold elder infant kid student '
                      'students teacher teaching mentor mentoring manager technician waiter waiters patient '
                      'graduate customer agent prisoner judge police sheriff angel alien female male muscle',
    'Weather & Nature': 'energy solar wind hydro nuclear eco renewable sustainable soil tropical storm galaxy '
                        'planet saturn jupiter comet asteroid constellation orbit black-hole falling-star '
                        'moonset sakura shrub cactus waterfall waves lake island desert',
    'Education & Office': 'office job work task tasks meeting conference course elearning learning study school '
                          'graduation diploma knowledge mortarboard teaching student library libraries '
                          'stationery whiteboard printer document legal contract contracts agreement',
    'Home & Living': 'clothes hoodie shirt pants shorts sleeveless tank-top kurta hijab niqab keffiyeh suit '
                     'sandals shoe shoes sneaker sandal cardigan jumpers underpants necklace perfume hair '
                     'towel towels wardrobe curtains blinds cabinet shelving dining table lamp kettle heater '
                     'vacuum dish cleaning clean laundry mirror garage patio terrace cottage villa apartment '
                     'house-solar duplex',
    'Food & Drink': 'food tea milk dessert dim-sum sushi paella steak sausage ham fries chocolate honey yogurt '
                    'mochi popsicle lollipop biscuit cake drink soda knife knives spatula whisk pan pot '
                    'cooking chopsticks napkins restaurant waiter serving halal vegan vegetarian',
    'Maps & Travel': 'maps gps geo direction directions road route traffic parking airport metro tram train '
                     'ferry boat yacht truck tow excavator forklift crane tanker garbage-truck tire fuel '
                     'petrol ev castle fortress temple tower monument eiffel colosseum taj pisa borobudur '
                     'trulli plaza pavilion hut yurt tent camper adventure travel tickets',
    'Symbols': 'salah ramadhan adzan alms dua zakat tasbih sujood ruku wudu haji allah muhammad muslim '
               'mosque prayer eid ketupat bedug rub-el-hizb',
    'Media': 'album audio voice speech mic music vinyl turntable ipod videotape replay rewind film '
             'streaming live play-list playlist podcast caption subtitle',
    'Devices & Hardware': 'printer vr virtual reality ram gpu graphic pc usb drive cctv drone remote '
                          'electric wire plug socket cable',
    'Health & Medical': 'medicine pill pills injection blood dental tooth teeth kidneys liver digestion nose '
                        'cardiogram treatment patient clinic hospital covid aids sperm diaper breast',
    'Tools & Construction': 'drill axe pickaxe shovel anvil pulley crane excavator tool tools repair '
                            'brick wall fence ladder pipe tape-measure',
}
_GAP_HINT = {}
for _cat, _words in GAP_CATEGORY_HINTS.items():
    for _w in _words.split():
        _GAP_HINT.setdefault(_w, _cat)


def categorise_gap(name):
    cat = categorise(name)
    if cat != 'Objects & Misc':
        return cat
    for t in name.split('-'):
        if t in _GAP_HINT:
            return _GAP_HINT[t]
    return cat


# Priority 1 = the everyday core most apps need; 2 = common; 3 = long tail / specialised.
CORE_CATEGORIES = {'Text & Editing', 'Interface', 'Arrows & Navigation', 'Alerts & Status', 'Communication', 'Files & Folders',
                   'Users & People', 'Security', 'Media', 'Commerce & Money', 'Time & Calendar', 'Devices & Hardware'}
LONG_TAIL_CATEGORIES = {'Symbols', 'Animals', 'Food & Drink', 'Sports & Games', 'Health & Medical'}
LONG_TAIL_TOKENS = {'person', 'people', 'child', 'children', 'face', 'grin', 'hands', 'mars', 'venus', 'neuter',
                    'genderless', 'transgender', 'mercury', 'dice', 'chess', 'temperature', 'thermometer',
                    'hand', 'tower', 'jet', 'hill', 'mound', 'plant', 'bore', 'oil', 'cloud-showers', 'masks',
                    'kaaba', 'torii', 'vihara', 'gopuram', 'mosque', 'church', 'synagogue', 'menorah', 'khanda',
                    'om', 'peace', 'yin', 'star-and-crescent', 'star-of-david', 'dharmachakra', 'hamsa', 'ankh',
                    'bahai', 'jedi', 'spaghetti', 'manat', 'lari', 'tenge', 'hryvnia', 'kip', 'cedi', 'guarani',
                    'austral', 'florin', 'peseta', 'mill', 'won', 'brazilian', 'colon', 'cruzeiro', 'franc', 'lira',
                    'litecoin', 'baht', 'dong', 'shekel', 'ruble', 'rupiah', 'peso', 'tugrik'}
CORE_TOKENS_MAX = 2   # in core categories, names with <= this many tokens are priority 1


LEGACY_TOKENS = {'alt', 'o', 'h', 'v', 'alt2', 'times', 'edit', 'friends', 'desc', 'asc', 'double', 'broken',
                 'cancel', 'multiply', 'subtract', 'add', 'remove', 'navicon', 'feed', 'dashboard', 'automobile',
                 'television', 'teletype', 'percentage', 'unsorted', 'procedures', 'tachometer', 'shipping',
                 'chain', 'hamburger', 'drivers', 'balance', 'reorder', 'close', 'search', 'cog', 'cogs', 'home',
                 'gear', 'trash-o', 'sign-in', 'sign-out', 'signing', 'warning', 'exclamation-triangle', 'legal',
                 'medkit', 'mobile-phone', 'tablet-alt', 'thumb', 'band', 'heartbeat', 'stopwatch-20', 'pound',
                 'ellipsis-h', 'ellipsis-v', 'contact', 'vcard', 'sort-alpha', 'sort-numeric', 'sort-amount',
                 'level', 'long', 'mail', 'single', 'back', 'med', 'perfect', 'average', 'arrow-circle', 'arrow-alt', 'external', 'hand-paper',
                 'hand-rock', 'rotate-backward', 'rotate-forward', 'redo', 'undo', 'refresh', 'sync'}


CANONICAL_OVERRIDE = {'list-ul', 'list-ol', 'signal', 'gauge', 'pencil', 'bars', 'sort', 'location-pin', 'signs-post'}


def canonical(names):
    """Pick the modern name from a group of aliases that share identical artwork."""
    forced = [n for n in names if n in CANONICAL_OVERRIDE]
    if forced:
        return forced[0]
    drawn = [n for n in names if n in ICONS]
    if drawn:
        return sorted(drawn)[0]
    def score(n):
        toks = n.split('-')
        legacy = sum(t in LEGACY_TOKENS for t in toks) + sum(n.startswith(x) or ('-' + x) in n
                                                             for x in LEGACY_TOKENS if '-' in x)
        container = toks[0] in ('circle', 'square', 'triangle')
        return (legacy, not container, -FIRST_TOKEN_COUNT.get(toks[0], 0), -len(n), n)
    return sorted(names, key=score)[0]


FIRST_TOKEN_COUNT = {}


DUPLICATE_EXTRAS = set('''arrow-sync arrow-undo arrow-redo rotate-cw rotate-ccw skip-back skip-forward volume-one pin pin-slash flash flash-slash disc mail-unread banknote price-tag discount heart-monitor avatar team user-round key-round italic-text underline-text sidebar-left sidebar-right layout layout-columns layout-rows text-cursor loader loader-circle verified chat-ai coupon user-round-plus user-round-check check-check power-plug timer timer-reset timer-slash drafts outbox battery-low cellular file-music letter-case git-branch git-commit git-compare git-fork git-merge git-pull-request navigation navigation-slash locate locate-slash plane-landing brightness contrast pipette pen-tool ai-sparkles grid-2x2 grid-3x3 dot spline confetti building-2 pen-fountain factory haze square-code pulse kpi envelope-check plugin bot'''.split())   # same concept as an existing icon


def load_fa_from_catalog():
    path = os.path.join(OUT, 'icon-catalog.csv')
    if not os.path.exists(path):
        return {}
    return {r['name']: r['aliases'].split() for r in csv.DictReader(open(path, encoding='utf-8'))
            if r['source'] == 'fontawesome-free concept'}


def load_fa():
    if not FA_SOURCE or not os.path.isdir(FA_SOURCE):
        return load_fa_from_catalog()
    groups = collections.defaultdict(set)
    for st in ('solid', 'regular'):
        for f in os.listdir(os.path.join(FA_SOURCE, st)):
            tok = f[:-4].split('-')[0]
            FIRST_TOKEN_COUNT[tok] = FIRST_TOKEN_COUNT.get(tok, 0) + 1
    for st in ('solid', 'regular'):
        folder = os.path.join(FA_SOURCE, st)
        for f in os.listdir(folder):
            if not f.endswith('.svg'):
                continue
            txt = open(os.path.join(folder, f), encoding='utf-8').read()
            d = re.search(r' d="([^"]+)"', txt).group(1)
            groups[(st, d)].add(f[:-4])
    # merge alias groups across styles (a name present in several groups links them)
    parent = {}
    def find(x):
        while parent.setdefault(x, x) != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for names in groups.values():
        names = list(names)
        for n in names[1:]:
            parent[find(n)] = find(names[0])
        find(names[0])
    clusters = collections.defaultdict(set)
    for n in list(parent):
        clusters[find(n)].add(n)
    out = {}
    for names in clusters.values():
        c = canonical(names)
        out[c] = sorted(names - {c})
    return out


STATUS_WORDS = {'check', 'xmark', 'info', 'question', 'exclamation', 'plus', 'minus', 'nodes'}
SYMBOL_TOKENS = {'aquarius', 'aries', 'cancer', 'capricorn', 'gemini', 'leo', 'libra', 'pisces', 'sagittarius',
                 'scorpio', 'taurus', 'virgo', 'ankh', 'dharmachakra', 'hamsa', 'khanda', 'om', 'peace', 'yin',
                 'menorah', 'hanukiah', 'jedi', 'mars', 'venus', 'mercury', 'neuter', 'genderless', 'transgender',
                 'non-binary', 'star-and-crescent', 'star-of-david', 'cross', 'bahai', 'haykal', 'democrat',
                 'republican', 'copyright', 'registered', 'trademark', 'section', 'asterisk', 'hashtag',
                 'radiation', 'biohazard', 'not-equal', 'greater-than', 'less-than', 'equals', 'divide',
                 'square-root-variable', 'infinity', 'plus-minus', 'percent', 'at', 'notdef'}
_TOKEN_CAT = {}
_PHRASES = []
for _cat, _words in CATEGORY_RULES:
    for _w in _words.split():
        if '-' in _w:
            _PHRASES.append((_w, _cat))
        else:
            _TOKEN_CAT.setdefault(_w, _cat)
_PHRASES.sort(key=lambda x: -len(x[0]))


def categorise(name):
    if len(name) == 1:
        return 'Letters & Numbers'
    toks = name.split('-')
    if name in SYMBOL_TOKENS or toks[0] in SYMBOL_TOKENS:
        return 'Symbols'
    if toks[0] in ('circle', 'square', 'triangle', 'octagon') and len(toks) > 1:
        if toks[1] in STATUS_WORDS or toks[1] in ('exclamation', 'alert', 'xmark', 'dot', 'dashed', 'half'):
            return 'Alerts & Status' if toks[1] not in ('dot', 'dashed', 'half') else 'Design & Shapes'
        toks = toks[1:]
    rest = '-'.join(toks)
    for phrase, cat in _PHRASES:              # multi-word objects first (credit-card, magnifying-glass)
        if rest == phrase or rest.startswith(phrase + '-'):
            return cat
    for t in toks:                            # then the first word that names a known object
        if t in _TOKEN_CAT:
            return _TOKEN_CAT[t]
    return 'Objects & Misc'


def priority(name, cat):
    toks = name.split('-')
    if cat in LONG_TAIL_CATEGORIES or any(t in LONG_TAIL_TOKENS for t in toks) or name.startswith(tuple(LONG_TAIL_TOKENS)):
        return 3
    if cat in CORE_CATEGORIES and len(toks) <= CORE_TOKENS_MAX:
        return 1
    return 2


def main():
    fa = load_fa()
    rows = {}
    for name, aliases in fa.items():
        rows[name] = {'aliases': aliases, 'source': 'fontawesome-free concept'}
    dup_extra = []
    for name in EXTRA_CONCEPTS.split():
        if name in DUPLICATE_EXTRAS:
            continue
        if name in rows or any(name in r['aliases'] for r in rows.values()):
            dup_extra.append(name)
            continue
        rows.setdefault(name, {'aliases': [], 'source': 'modern-set concept'})
    taken = set(rows) | {a for r in rows.values() for a in r['aliases']}
    for gap_file, gap_source in (('gap-concepts.csv', 'hugeicons-free concept'),
                                 ('openset-gap-concepts.csv', 'open-set concept')):
        gap_path = os.path.join(OUT, gap_file)
        if not os.path.exists(gap_path):
            continue
        for r in csv.DictReader(open(gap_path, encoding='utf-8')):
            name = r['name']
            if name in taken or name in DUPLICATE_EXTRAS:
                continue
            aliases = [a for a in r['aliases'].split() if a not in taken]
            rows[name] = {'aliases': aliases, 'source': gap_source}
            taken |= {name, *aliases}
    for name in ICONS:  # every drawn icon is its own entry, even if FA reused artwork for it
        for r in rows.values():
            if name in r['aliases']:
                r['aliases'].remove(name)
        rows.setdefault(name, {'aliases': [], 'source': 'library original'})
    for bad in ('web-awesome', 'notdef', 'stopwatch-20', 'font-awesome-logo-full',
                'jedi', 'democrat', 'republican'):   # franchise / political-party logos: excluded like brands   # Font Awesome's own logo / font placeholder glyph
        rows.pop(bad, None)
    alias_to_name = {a: n for n, r in rows.items() for a in r['aliases']}
    done = {alias_to_name.get(n, n) for n in ICONS}

    os.makedirs(OUT, exist_ok=True)
    table = []
    for name in sorted(rows):
        gap = rows[name]['source'] in ('hugeicons-free concept', 'open-set concept')
        cat = categorise_gap(name) if gap else categorise(name)
        pri = priority(name, cat)
        table.append({'name': name, 'category': cat, 'priority': pri,
                      'status': 'done' if name in done else 'todo',
                      'aliases': ' '.join(rows[name]['aliases']), 'source': rows[name]['source']})
    table.sort(key=lambda r: (r['category'], r['priority'], r['name']))
    with open(os.path.join(OUT, 'icon-catalog.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['name', 'category', 'priority', 'status', 'aliases', 'source'])
        w.writeheader()
        w.writerows(table)

    by_cat = collections.Counter(r['category'] for r in table)
    by_pri = collections.Counter(r['priority'] for r in table)
    by_status = collections.Counter(r['status'] for r in table)
    lines = ['# Icon catalog summary', '',
             f"**{len(table)} unique icons** ({by_status['done']} drawn, {by_status['todo']} to do).", '',
             '| Priority | Meaning | Icons |', '|---|---|---|',
             f"| 1 | everyday core | {by_pri[1]} |", f"| 2 | common | {by_pri[2]} |",
             f"| 3 | long tail / specialised | {by_pri[3]} |", '',
             '| Category | Icons | P1 | P2 | P3 | Done |', '|---|---|---|---|---|---|']
    for cat in sorted(by_cat):
        rs = [r for r in table if r['category'] == cat]
        lines.append(f"| {cat} | {len(rs)} | " + ' | '.join(str(sum(r['priority'] == p for r in rs)) for p in (1, 2, 3))
                     + f" | {sum(r['status'] == 'done' for r in rs)} |")
    lines += ['', 'Every icon is AI-generated for freeicons - no third-party artwork is reused.',
              'Brand logos are intentionally not part of this project.',
              'Full list: `icon-catalog.csv`.']
    md = ['# Icon checklist', '', f"{len(table)} unique icons. [x] = drawn (all 9 styles), [ ] = to do. "
          "P1 = everyday core, P2 = common, P3 = long tail.", '']
    for cat in sorted(by_cat):
        rs = [r for r in table if r['category'] == cat]
        md += [f"## {cat} ({sum(r['status'] == 'done' for r in rs)}/{len(rs)})", '']
        for r in rs:
            al = f"  _(also: {', '.join(r['aliases'].split())})_" if r['aliases'] else ''
            md.append(f"- [{'x' if r['status'] == 'done' else ' '}] `{r['name']}` P{r['priority']}{al}")
        md.append('')
    open(os.path.join(OUT, 'ICON-CHECKLIST.md'), 'w', encoding='utf-8').write('\n'.join(md))
    open(os.path.join(OUT, 'SUMMARY.md'), 'w', encoding='utf-8').write('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    if dup_extra:
        print('\nextra concepts already covered by FA names (skipped):', ' '.join(dup_extra))


if __name__ == '__main__':
    main()
