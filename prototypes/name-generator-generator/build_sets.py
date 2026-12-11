"""Builds sets.json: every topic's word lists, checked for shape.

Each entry: topic, month openers (5: Jan-Mar, Apr-Jun, Jul-Aug, Sep-Oct, Nov-Dec),
day words (32, day 32 is part of the joke), closing words (5: a-e, f-j, k-o, p-t, u-z).
Run: python3 build_sets.py
"""
import json, re, sys
from pathlib import Path

S = lambda s: [w.strip() for w in s.split('|')]
SETS = []
def T(topic, month, day, letter):
    SETS.append({'topic': topic, 'month': S(month), 'day': S(day), 'letter': S(letter)})

T('agency name', 'The|Wandering|Microwaved|nighttime|Seamless',
  'vibe check|shrimp|backlog|oat milk|frictionless|goblin|parquet|hamster|paradox|lorem|cement|canopy|side quest|mulch|temple|pickle|bandwidth|dumpster|liminal|spaghetti|sentinel|wiggle|chrome|meatball|serendipity|silo|goose|nighttime|kaleidoscope|ripple|afterparty|sunburn',
  'collective|studio|agency|shrimp|assembly')
T('band name', 'The|Electric|Velvet|Midnight|Sad',
  'velcro|lighthouse|parking lot|cassette|fever dream|teeth|basement|ghost|honey|static|motel|sunday|cherry bomb|neon|dentist|polaroid|wolf|lemonade|carpool|vapour|tuesday|knife fight|mirror|daydream|tangerine|arcade|wet paint|satellite|landline|ferris wheel|bruise|chandelier',
  'boys|machine|parade|experience|ghost')
T('cocktail', 'The|Smoky|Frozen|Dirty|Midnight',
  'espresso|pickle juice|grapefruit|bonfire|velvet|cucumber|tax return|marmalade|sunset|bramble|smoke|cardamom|disco|honey|salted|lagoon|basil|tiki|mezcal|shrub|burnt sugar|hibiscus|fog|peach|rhubarb|bitter|ginger|saffron|negroni|yuzu|chili|midnight',
  'sour|spritz|mule|fizz|midnight')
T('pub name', 'The|Ye Olde|Drunken|Royal|Rusty',
  'fox|anchor|bishop|goose|crown|ferret|plough|lamb|dragon|kettle|badger|wheelbarrow|swan|hound|lantern|monk|pigeon|barrel|mermaid|jester|stag|nag|owl|cobbler|hare|tankard|parrot|weasel|bell|duke|lobster|cheese',
  '& Hounds|Arms|Inn|Tavern|& Cheese')
T('startup', 'Hyper|Open|Smart|Quantum|Just',
  'kale|ledger|pivot|cloud|nest|loop|sprout|byte|bloom|stack|pulse|orbit|toast|signal|grid|lemon|mint|drift|forge|flock|tofu|ping|harbor|spark|vault|nudge|wave|crumb|scale|mango|hive|vibe',
  '.ai|ly|labs|hub|vibe')
T('wrestler name', 'The|Big|Macho|Iron|Hacksaw',
  'thunder|lasagna|tax audit|meatloaf|grizzly|chainsaw|mortgage|volcano|crowbar|bulldozer|soufflé|tornado|dumpster|panther|spreadsheet|lumberjack|cobra|gravy|earthquake|thesaurus|dynamite|lawnmower|kraken|casserole|hurricane|pitbull|pension|wrecking ball|goliath|pillow|hammer|landlord',
  'Jones|Destroyer|Supreme|Jr.|Hammer')
T('cat name', 'Sir|Little|Captain|Lady|Professor',
  'biscuit|noodle|pickles|meatball|waffles|pancake|beans|crumpet|socks|nugget|tofu|mochi|pumpkin|dumpling|toast|pretzel|gnocchi|butter|ravioli|muffin|tater tot|bagel|peanut|jellybean|crouton|nacho|sushi|marshmallow|potato|sprinkles|cheddar|fishstick',
  'McFluff|von Whiskers|the Third|Paws|Potato')
T('dog name', 'Sir|Mister|Big|Lady|Doctor',
  'wiggles|biscuit|barkley|nugget|waffles|pickles|sausage|bean|meatball|noodle|sprout|crumpet|tater|bear|moose|toast|cookie|peanut|beans|butter|chewy|gravy|nacho|pumpkin|pretzel|fudge|bagel|muffin|socks|scooter|pudding|wafer',
  'Woofington|McBarkface|the Good Boy|Snoot|Sausage')
T('flat-pack furniture', 'Små|Stor|Billy|Flöjt|Hemlig',
  'blåbär|knäck|smörgås|klunk|fika|hej|sköld|tröst|grus|plopp|älg|snurr|bråk|lampa|pling|svamp|korv|tjock|mys|knut|bastu|fläsk|sill|gnäll|kaka|ögla|snöre|tupp|krok|hylla|dimma|bubbla',
  'shelf|stool|lamp|rug|korv')
T('design system', 'Atomic|Fluent|Quiet|Brutal|Honest',
  'token|spacing|ghost button|pill|toast|kebab menu|drawer|skeleton|chip|breadcrumb|carousel|tooltip|hamburger|modal|badge|stepper|avatar|grid|dropdown|focus ring|snackbar|accordion|divider|sticker|pagination|radius|shadow|banner|toggle|empty state|lorem|figma file',
  'UI|kit|system|library|lorem')
T('podcast', 'The|Unhinged|Late Night|Two Guys|Honestly',
  'true crime|houseplant|divorce|sourdough|cult|startup|mid-life|crypto|ghost|tarot|wine|sneaker|mortgage|parenting|bigfoot|feelings|grind|chaos|tea|money|history|wellness|horror|cereal|sports|bird|conspiracy|camping|dating|fermentation|unsolved|vibes',
  'Hour|Pod|Show|Radio|Vibes')
T('superhero', 'Captain|The Amazing|Super|Doctor|The Mighty',
  'spreadsheet|lettuce|thunder|velvet|rubber|crystal|parking|soup|iron|shadow|laser|pigeon|turbo|gravy|atomic|moth|wifi|sandal|blizzard|bagel|nova|beige|cobalt|accountant|meteor|crouton|jet|tuesday|plasma|compost|titanium|nap',
  'Man|Woman|Kid|Squad|Nap')
T('villain', 'Doctor|Baron|Lord|The Notorious|Count',
  'doom|paperwork|venom|reply-all|chaos|traffic|frost|gluten|shadow|spam|void|buffering|scorpion|small talk|plague|parking ticket|eclipse|autocorrect|nightshade|mondays|inferno|captcha|chrome|terms & conditions|skull|dial-up|serpent|unsubscribe|ash|jury duty|hex|moist',
  'von Doom|the Terrible|Maximus|Overlord|Moist')
T('wizard name', 'Old|Great|Wise|Grand|Elder',
  'beard|toad|crumble|mushroom|thunder|biscuit|owl|parsnip|moon|cauldron|whisker|mist|pebble|bramble|candle|snail|fennel|staff|lichen|kettle|frog|turnip|scroll|soup|willow|sock|nettle|wand|pickle|tea|hedge|crumpet',
  'the Wise|the Wet|of the Woods|Bottom|Crumpet')
T('pirate name', 'Captain|One-Eyed|Salty|Mad|Dread',
  'barnacle|rum|kraken|biscuit|parrot|cutlass|bilge|scurvy|anchor|plank|doubloon|squid|gunpowder|hook|kelp|lobster|cannon|mutiny|seagull|treasure|pegleg|chowder|compass|tide|crab|grog|eel|shipwreck|coconut|plunder|mast|sardine',
  'Beard|McGee|the Unwashed|Bones|Sardine')
T('DJ name', 'DJ|MC|Lil|Big|Dr.',
  'subwoofer|kombucha|lasagna|laser|tofu|velvet|bass|spreadsheet|pixel|kebab|nitro|disco|toast|echo|glitter|smoothie|turbo|crumpet|strobe|gravy|vinyl|duvet|reverb|nugget|fog machine|oatmeal|beat|moonboot|cardigan|synth|biscuit|drop',
  'Deluxe|Supreme|3000|XL|Drop')
T('rapper name', 'Lil|Young|Big|MC|Yung',
  'quinoa|mortgage|pumpkin|ibuprofen|cardigan|sudoku|croissant|tupperware|minivan|lanyard|scone|houseplant|spreadsheet|kombucha|gazebo|pension|clipboard|loofah|crumpet|bagel|flip phone|mulch|recycling|tax|hummus|tote bag|lint|duvet|thermos|parking|yogurt|potluck',
  'G|Money|Dogg|Tha Kid|Lint')
T('boy band', 'Forever|Total|Pure|Hot|Teen',
  'heartbeat|frosted tips|sugar|crush|summer|denim|velvet|promise|starlight|cherry|angel|bubblegum|harmony|dimple|freeze-frame|glitter|kiss|candy|daydream|key change|turtleneck|moonlight|sweetheart|whisper|rain|hoodie|first date|paradise|sparkle|forever|stool|cologne',
  'Boyz|Five|Brothers|Nation|Forever')
T('jazz trio', 'The|Smooth|Blue|Late|Cool',
  'moonlight|cigarette|velvet|bourbon|rain|alley|lounge|saxophone|midnight|smoke|cat|brushes|ballad|basement|martini|swing|shadow|whisper|bebop|corduroy|espresso|turtleneck|fog|piano|metro|nocturne|riff|beret|ashtray|subway|ember|scat',
  'Trio|Quartet|Project|Collective|Beret')
T('metal band', 'Death|Grave|Black|Iron|Blood',
  'goat|cathedral|wolf|tomb|serpent|crypt|throne|abyss|raven|skull|winter|hammer|plague|void|thorn|ash|altar|storm|frost|ritual|chainsaw|cobweb|gravy|tax return|kitten|doily|sourdough|mildew|cardigan|tupperware|houseplant|potpourri',
  'of Doom|Ritual|Throne|Horde|Cardigan')
T('emo band', 'My|Taking Back|Dear|Never|Sleeping',
  'chemical|sunday|ex|bedroom|diary|november|eyeliner|rain|hoodie|bus stop|sleepless|regret|heart|october|wristband|stairwell|mixtape|text message|parking lot|silence|cassette|letters|ghost|lighthouse|winter|bruise|sunset|curfew|blanket|basement|goodbye|mascara',
  'Romance|Theory|Kids|Cartel|Letters')
T('craft beer', 'Hazy|Imperial|Barrel-Aged|Double|Sour',
  'goblin|mango|unicorn|cosmic|kettle|beard|forest|tractor|sunburn|oatmeal|wizard|haze|grapefruit|thunder|mosquito|velvet|rocket|moose|pineapple|dragon|lumberjack|juice|coffee|swamp|cereal|nebula|bonfire|peach|hipster|doughnut|honey|axe',
  'IPA|Stout|Pale Ale|Sour|Goblin')
T('perfume', 'Eau de|Noir|Velvet|Midnight|Pure',
  'rain|leather|fig|tobacco|rose|amber|vanilla|oud|salt|smoke|iris|cedar|musk|pepper|neroli|suede|incense|vetiver|honey|moss|plum|sandalwood|petrichor|jasmine|ink|tonka|bergamot|ash|myrrh|linen|saffron|ozone',
  'Intense|Absolu|No. 9|pour Homme|Ozone')
T('candle scent', 'Cozy|Fresh|Grandma\'s|Midnight|Sunday',
  'laundry|cabin|pumpkin|sea salt|library|fireplace|cookie|pine|rain|cashmere|lavender|cinnamon|garden|marshmallow|sweater|vanilla|mahogany|apple pie|linen|cedar|bonfire|cotton|eucalyptus|porch|clementine|cocoa|meadow|hayride|bookstore|tea|snowfall|nap',
  'Blanket|Morning|Hug|Memories|Nap')
T('nail polish colour', 'Hot|Mermaid|Lazy|Rich|Very',
  'lipstick|lagoon|espresso|flamingo|bubblegum|tax refund|plum|cherry|glitter|sunset|ballet|peony|pistachio|graphite|mermaid|lilac|cocoa|tomato|ocean|blush|candy|champagne|petal|ink|cobalt|coral|pearl|ruby|matcha|mauve|honey|tangerine',
  'Kiss|Moment|Affair|Dream|Pistachio')
T('paint colour', 'Quiet|Whispering|Sun-Faded|Coastal|Elephant\'s',
  'oat|fog|sage|linen|biscuit|stone|mushroom|clay|harbour|dove|moss|chalk|sand|pebble|salt|smoke|wheat|slate|driftwood|putty|ash|cream|lichen|milk|tea|olive|bone|storm|rust|parchment|mist|breath',
  'White|Grey|Green|Beige|Breath')
T('racehorse', 'Lady|Sir|Lucky|Royal|Mister',
  'thunder|tax loophole|spreadsheet|velvet|moonshine|pajamas|lightning|biscuit|fortune|honey|blizzard|whisper|bourbon|sparkle|crumpet|dynamite|chardonnay|paperwork|sugar|lasagna|rocket|ballet|mortgage|tornado|jellybean|silk|comet|meatloaf|clover|thursday|thesaurus|sunshine',
  'Dancer|Express|Runner|Gold|Thursday')
T('bakery', 'The|Golden|Little|Rolling|Proper',
  'crumb|knead|crust|butter|yeast|loaf|honey|rye|sourdough|cinnamon|bun|whisk|oven|flour|croissant|sugar|dough|sprinkle|muffin|biscuit|almond|poppy|crumpet|apricot|brioche|scone|bagel|toast|cardamom|caramel|pie|crumble',
  'Bakehouse|Bakery|Oven|& Co.|Crumb')
T('coffee order', 'Iced|Venti|Oat|Extra-Hot|Half-Caf',
  'vanilla|lavender|cortado|pumpkin|caramel|matcha|honey|chai|mocha|hazelnut|cinnamon|flat white|cold brew|maple|coconut|oat milk|cardamom|espresso|toffee|rose|salted|brown sugar|pistachio|macadamia|cookie|turmeric|ginger|chocolate|almond|nitro|sesame|cereal milk',
  'Latte|with Foam|No Foam|Upside Down|Cortado')
T('food truck', 'The|Holy|Rolling|Mighty|Big',
  'taco|dumpling|bun|kebab|frites|gyoza|bao|burrito|pierogi|arepa|waffle|noodle|brisket|falafel|crêpe|empanada|curry|bratwurst|chowder|samosa|gnocchi|pancake|ramen|poutine|katsu|lobster roll|churro|satay|tamale|pita|croquette|sloppy joe',
  'Truck|Wagon|Shack|Express|Croquette')
T('sandwich', 'The|Classic|Spicy|Toasted|Ultimate',
  'turkey|meatball|avocado|bacon|tuna|halloumi|pastrami|egg|chicken|brie|chorizo|mushroom|pesto|ham|cucumber|kimchi|pulled pork|caprese|salami|crab|tofu|fishfinger|cheddar|peanut butter|banh mi|reuben|club|BLT|falafel|roast beef|pickle|leftover',
  'Melt|Sub|Toastie|Wrap|Pickle')
T('football club', 'Real|Sporting|Inter|Dynamo|FC',
  'pigeon|lasagna|thursday|biscuit|tractor|wifi|meatball|bungalow|sock|carpool|kebab|gravy|parking|toast|pension|duvet|mulch|lawnmower|cardigan|minivan|crouton|potluck|gazebo|clipboard|sofa|pudding|lanyard|teapot|scone|pajama|garden|doner',
  'United|Rovers|Athletic|Wanderers|Pudding')
T('yacht name', 'The|Sea|Wet|Knot|Liquid',
  'assets|therapy|dividend|alimony|bonus|escape|loophole|midlife|crisis|offshore|freedom|retirement|vitamin sea|cash flow|liquidity|sunset|happy hour|second wife|tax|nauti|wine|breeze|merger|commission|shore leave|daydream|refund|golden handshake|aquaholic|ocean|paycheck|knot',
  'II|Afloat|Again|Pending|Crisis')
T('secret society', 'The|Ancient|Hidden|Silent|Order of the',
  'owl|lantern|tuesday|serpent|key|crumb|eye|moth|ledger|candle|hood|compass|velvet|stair|raven|biscuit|cipher|crown|whisper|basement|oak|pyramid|spoon|veil|mirror|fern|hourglass|cloak|carpool|gate|sock|thursday',
  'Society|Lodge|Brotherhood|Circle|Biscuit')
T('novel title', 'The|A Little|The Last|Beneath the|All the',
  'lighthouse|orchard|silence|daughter|summer|garden|clockmaker|ash|river|widow|lemon|winter|cartographer|glass|memory|salt|island|fox|letter|beekeeper|moon|seed|harbour|shadow|tide|violin|map|bridge|ghost|swan|night|light',
  'Keeper|Diaries|Between Us|We Lost|Light')
T('self-help book', 'The|Radical|Atomic|Unlocking|Mastering',
  'morning|boundaries|gratitude|silence|habits|focus|mindset|clutter|grit|joy|stillness|confidence|abundance|purpose|discipline|breathing|journaling|rest|courage|kindness|presence|hustle|calm|energy|clarity|balance|flow|resilience|intention|ambition|slowness|naps',
  'Method|Rules|Mindset|Code|Naps')
T('true crime documentary', 'The|Murder in the|Missing at the|Secrets of the|Death at the',
  'suburbia|cul-de-sac|book club|bake sale|lighthouse|ski lodge|vineyard|marina|PTA|bowling alley|motel|county fair|gated community|yacht club|pottery class|bingo night|car wash|orchard|swimming pool|summer camp|dentist|carpool|hot tub|retirement home|choir|golf course|scrapbooking|crossword|knitting circle|farmers market|cabin|zumba',
  'Files|Murders|Mystery|Tapes|Zumba')
T('sitcom', 'Two|Everybody Loves|My|Modern|Welcome to',
  'roommates|dads|neighbours|landlord|office|family|cousins|exes|sisters|diner|grandma|dentist|nanny|in-laws|wedding|commune|cul-de-sac|bakery|campsite|stepdad|boat|bowling alley|parish|garden centre|laundromat|ferry|hotel|newsroom|book club|hair salon|carpool|marina',
  '& Me|Again|in Charge|Problems|Carpool')
T('spa treatment', 'Signature|Deep|Hot Stone|Volcanic|Himalayan',
  'seaweed|bamboo|cucumber|honey|clay|salt|eucalyptus|oat|charcoal|mud|lavender|rose|jade|lava|gold leaf|coconut|ginger|caviar|sake|green tea|orchid|pearl|yuzu|algae|lotus|milk|cedar|matcha|volcanic ash|pumice|chamomile|truffle',
  'Wrap|Facial|Scrub|Ritual|Truffle')
T('yoga pose', 'Upward|Reclining|Half|Supported|Revolved',
  'pigeon|toddler|cat|lizard|heron|crow|sloth|camel|lotus|goose|fish|tortoise|accountant|teapot|flamingo|pretzel|dolphin|crab|sleepy koala|houseplant|cobra|firefly|noodle|cow|gnome|warrior|bumblebee|frog|potato|eagle|moth|pelican',
  'Pose|Twist|Stretch|Salute|Potato')
T('WiFi network name', 'Pretty Fly for a|FBI|Not Your|Get Off My|Mom Click Here for',
  'surveillance van|router|potato|bluetooth|wifi|network|password|hotspot|tax|toaster|neighbour|ethernet|lag|pigeon|cookie|gnome|bandwidth|cloud|portal|tinfoil|lizard|signal|modem|buffering|server|LAN|ping|byte|cable|spaghetti|meme|goblin',
  'Network|5G|Guest|Hotspot|Lag')
T('robot name', 'Unit|Model|Mecha|Robo|Proto',
  'toaster|biscuit|spreadsheet|kettle|sprocket|turbo|nugget|bolt|pickle|vacuum|gizmo|blender|tinsel|pixel|gasket|doodle|widget|socket|noodle|wobble|crumpet|zapper|beeper|dumpling|sparky|clank|fuzz|tofu|scrap|nacho|whirr|beans',
  '3000|Prime|Mk II|Jr.|Nugget')
T('spaceship', 'USS|The|HMS|Starship|SS',
  'velvet|mortgage|tardigrade|nebula|eclipse|serenity|pickle|aurora|lasagna|horizon|cardigan|comet|vortex|parsec|quasar|pancake|odyssey|wombat|meridian|halcyon|gravy|perihelion|sputnik|crumpet|zenith|nimbus|orbit|tuesday|lantern|dumpling|solstice|sleeper',
  'Explorer|Voyager|One|Endeavour|Crumpet')
T('alien planet', 'Planet|Moon of|New|Greater|Outer',
  'zorp|gleeb|krill|vex|blorb|xan|quib|plonk|zeta|mulch|norb|fizz|krang|glom|yonder|squee|ploof|varn|wub|drax|oob|trill|kelp|snarf|zib|grool|thrum|flarb|nox|pib|sorp|bing',
  'Prime|Major|IV|Minor|Beta')
T('fantasy kingdom', 'The Kingdom of|Old|Upper|The Free City of|Lower',
  'thornwick|ashvale|bramblemoor|mistral|eldergrove|frostholm|ravensreach|silverfen|duskmere|stonehollow|goldmarsh|wyrmrest|thistledown|ironwold|cindervale|moonbrook|saltspire|willowmere|glimmerdeep|oakenrest|briarwatch|hollowfen|emberfell|greywater|starfall|mossgard|crumpet hill|lichendale|pebbleshire|tumblewick|wetmarsh|soggybottom',
  'Realm|Hold|Marches|Empire|by the Sea')
T('conference talk', 'Rethinking|Scaling|Beyond|Why We Killed|Lessons From',
  'the backlog|design tokens|our roadmap|dark mode|microservices|the sprint|onboarding|the hamburger menu|empathy|AI|tech debt|the standup|figma|kanban|stakeholders|the MVP|our design system|retros|the funnel|accessibility|story points|the monolith|feedback loops|OKRs|user research|the carousel|velocity|the jira board|personas|vibes|the pivot|lorem ipsum',
  'at Scale|in 2027|— A Love Story|the Hard Way|Vibes')
T('LinkedIn job title', 'Chief|Senior|Head of|Lead|Global',
  'vibes|growth|synergy|storytelling|people|happiness|innovation|culture|disruption|momentum|delight|ecosystem|alignment|impact|curiosity|wellbeing|evangelism|thought|hustle|magic|transformation|journey|community|playfulness|clarity|chaos|vision|purpose|energy|wonder|kombucha|ninja',
  'Officer|Ninja|Evangelist|Architect|Whisperer')
T('meeting name', 'Quick|Weekly|Urgent|Optional|Mandatory',
  'sync|alignment|touchbase|standup|kickoff|retro|deep dive|brainstorm|check-in|offsite|huddle|catch-up|walkthrough|debrief|roadmap|vibe check|post-mortem|pre-mortem|jam|workshop|1:1|town hall|ideation|demo|planning|review|coffee chat|tiger team|war room|lunch & learn|sprint|OKR',
  '(could have been an email)|Part 2|— rescheduled|(no agenda)|Huddle')
T('typeface', 'Neue|Haus|Old|Super|Big',
  'grotesk|sans|serif|mono|gothic|antiqua|text|display|round|slab|mondial|halbfett|condensed|bauhaus|kursiv|fraktur|stencil|pixel|script|grotesque|plakat|neo|ultra|mittel|book|hairline|inline|compressed|duplex|deco|brutal|gelato',
  'Pro|Display|Std|Variable|Gelato')
T('monster', 'The|Great|Swamp|Lesser|Ancient',
  'bog|moth|sock|gremlin|toast|fog|lint|tentacle|marsh|sewer|attic|drain|dust|mildew|crumb|shadow|basement|hairball|fungus|slime|gutter|closet|static|plughole|compost|cobweb|toenail|cellar|wardrobe|grumble|puddle|hedge',
  'Beast|Lurker|Goblin|Creature|Hairball')
T('B-movie', 'Attack of the|Revenge of the|Night of the|Return of the|Invasion of the',
  'killer|radioactive|giant|mutant|zombie|vampire|cyborg|atomic|mega|space|swamp|laser|ninja|robot|alien|werewolf|lava|mecha|psychic|toxic|evil|invisible|prehistoric|ghost|haunted|deadly|ultra|sentient|frozen|possessed|venomous|50-foot',
  'Tomatoes|Lawnmowers|Grannies|Bees|Accountants')
T('garden gnome', 'Gnorman|Old|Little|Sir|Garden',
  'mushroom|pebble|toadstool|wheelbarrow|acorn|beard|clover|snail|thimble|bramble|pinecone|nettle|cabbage|hedgehog|lantern|puddle|moss|turnip|dandelion|fern|button|teacup|sprout|worm|gravel|biscuit|daisy|compost|bucket|rake|radish|slug',
  'McGnome|Bottom|the Gnome|Whiskers|Slug')
T('houseplant name', 'Little|Sir|Princess|Big|Auntie',
  'fern|leafy|sprout|monstera|basil|moss|pothos|cactus|fig|ivy|succulent|palm|bonsai|clover|thyme|aloe|petal|spike|droopy|mint|bamboo|stem|root|orchid|kale|leaf|frond|seedling|sage|pebble|bud|olive',
  'Jr.|the Survivor|Overwatered|McLeafface|Droopy')
T('fashion label', 'Maison|Studio|Atelier|House of|Archive',
  'noir|linen|bone|vesper|oat|lune|sable|ash|cleo|margot|olive|ivoire|onyx|fern|slate|rouge|celeste|dune|clay|mira|silk|ether|bloom|vera|soleil|nova|rue|cotton|dove|ocre|blanc|fig',
  'Paris|Studio|Collective|Archive|Fig')
T('festival', 'Lost|Sun|Wild|Electric|Moon',
  'valley|meadow|lagoon|forest|bass|dune|cloud|glitter|disco|harbour|tide|bloom|beach|neon|jungle|haze|desert|velvet|garden|orchard|river|island|echo|waves|ferris wheel|lantern|sundown|cosmic|fog|mud|sunrise|bubble',
  'Festival|Fest|Weekender|Sessions|Mud')
T('secret agent codename', 'Agent|Operation|Codename|Project|Double',
  'velvet|nightjar|crumpet|falcon|whisper|mango|cobalt|tuesday|shadow|marmalade|viper|teacup|frost|ferret|sparrow|kettle|onyx|pigeon|cipher|tangerine|raven|biscuit|lynx|gherkin|ghost|nectar|hawk|duvet|wolf|lemon|static|badger',
  'One|Zero|Seven|Echo|Ferret')


# ---------------------------------------------------------------- batch 2: slightly more unhinged
T('cryptid', 'The|Swamp|Greater|Lesser Spotted|Damp',
  'moth|lizard|goat|eel|weasel|toddler|pelican|heron|badger|accountant|ferret|mannequin|deer|crab|hound|owl|sloth|gremlin|seagull|marsh|eyeball|moose|squid|dentist|beaver|pigeon|toad|tax man|crow|stoat|moss|wallaby',
  'Man|Beast|Thing|Lurker|of the Woods')
T('haunted doll', 'Little|Miss|Baby|Sweet|Auntie',
  'annabel|porcelain|clementine|button|whisper|dolly|mildred|cradle|pinafore|lullaby|hettie|bonnet|thimble|cornelius|rosebud|lace|victoria|teacup|edith|ribbon|marigold|nursery|agatha|crinkle|pearl|music box|bartholomew|dimple|ophelia|stitch|winifred|blink',
  'in the Attic|Who Blinks|Who Hums at Night|Who Moved|Who Knows Your Name')
T('cult leader', 'Brother|Father|The Prophet|Mother|Reverend',
  'kale|crystal|moonbeam|sunflower|kombucha|horizon|thunder|lentil|cosmos|sprout|ember|juniper|quinoa|harvest|serenity|nebula|tofu|aura|zephyr|oat|solstice|meadow|halo|cabbage|eclipse|granola|starlight|dew|chakra|turnip|lotus|yogurt',
  'the Enlightened|of the Hills|the Unbathed|Supreme|the Sixth')
T('conspiracy theory', 'The|Big|Secret|Deep State|Ancient',
  'pigeon|cloud|birds|moon|tooth fairy|bread|finland|daylight saving|snow|cheese|tides|dolphins|crop circle|lizard|toaster|wifi|wind turbine|bananas|socks|elevator|sourdough|weather|mattress|geese|pasta|lighthouse|squirrel|horse|hummus|yoga|clock|roundabout',
  'Cover-Up|Psyop|Agenda|Hoax|Files')
T('medieval ailment', 'The|Bloody|Wandering|Royal|Weeping',
  'knee|bile|elbow|ague|humour|spleen|toe|vapours|bladder|liver|gout|ear|tongue|bowel|chin|melancholy|pox|shin|eyebrow|gizzard|nostril|kidney|wobble|itch|fever|wart|jaw|ankle|belly|sneeze|goose|pudding',
  'Rot|Fever|Pox|Sweats|Wobble')
T('song contest entry', 'Boom|Fuego|Shine|Love|Hallo',
  'bang|disco|volcano|cha cha|banana|fire|lalala|electric|yodel|tornado|grandma|wolf|ding dong|euro|thunder|rocket|kiss|party|accordion|sausage|neon|hurricane|bubblegum|disco ball|lightning|cowboy|moonlight|bingo|laser|gondola|glitter|toaster',
  'Boom|Forever|Nation|Remix|(Douze Points)')
T('energy drink', 'Mega|Xtreme|Ultra|Hyper|Turbo',
  'thunder|goblin|blue|lightning|rage|nitro|venom|toxic|plasma|cobra|blast|volt|chaos|fury|panic|surge|meltdown|vortex|rocket|lava|static|heart palpitation|insomnia|crunch|beast|screech|riot|overdrive|sweat|dragon|radium|gremlin',
  'Fuel|Blast|Juice|Rush|Palpitation')
T('thing living in your walls', 'The|Little|Old|Damp|Gentle',
  'scratching|mouse|gerald|whisper|goblin|clicking|possum|neighbour|ghost|moth|lodger|hum|knocking|bartholomew|creature|tapping|rat king|man|grandpa|raccoon|shuffling|bees|pigeon|squirrel|heartbeat|choir|toddler|frog|landlord|gary|plumbing|wind',
  'Man|Thing|Family|Situation|Gary')
T('haunted house', 'The|Old|Crooked|Rotten|Abandoned',
  'hollow|gable|asylum|mill|manor|orphanage|lighthouse|vicarage|cottage|farmhouse|chapel|cellar|tower|airbnb|motel|bungalow|cabin|mansion|rectory|boathouse|shed|carousel|attic|grange|tavern|pier|dollhouse|greenhouse|vet clinic|bowling alley|nursery|timeshare',
  'House|Estate|Manor|(Recently Renovated)|Timeshare')
T('villain origin story', 'Lost|Bullied|Ghosted|Overlooked|Betrayed',
  'at the bake-off|by a seagull|at the wedding|in a group chat|by autocorrect|at the dentist|by HR|at karaoke|in a pub quiz|by the algorithm|by a parking app|at the self-checkout|in fantasy football|by a vending machine|at the open mic|by my landlord|in the Secret Santa|by a toddler|at a kids\' party|by the Wi-Fi|at the chess club|by a magician|at a zumba class|by the council|at the escape room|in a spelling bee|by my own cat|at the garden centre|by a podcast host|in the bin rota|at a silent disco|by the weather app',
  'and Never Recovered|Once Too Often|and Swore Revenge|Then Bought a Cape|Then Went Quiet')
T('seagull gang', 'The|Big|Salty|Notorious|Screaming',
  'chip|boardwalk|harbour|pier|herring|bin|ice cream|sandwich|beak|pigeon|fries|mackerel|lifeguard|parasol|boulevard|tourist|kroket|sunburn|wind|dune|lighthouse|crust|bucket|wing|stroopwafel|feather|bread|squawk|rooftop|fish stall|toddler|wave',
  'Crew|Mafia|Cartel|Syndicate|Kroket')
T('raccoon crime boss', 'Big|Fat|Don|Tiny|Lord',
  'trash|garbage|bin lid|leftover|pizza crust|dumpster|compost|wheelie bin|rotisserie|tin can|bagel|banana peel|nacho|alley|grease|french fry|cheese rind|takeout|drainpipe|crumb|coffee filter|eggshell|chicken bone|sandwich|lasagna|yogurt lid|recycling|pickle|gravy|pie|onion ring|teabag',
  'Tony|the Hands|Malone|Two-Paws|Lasagna')
T('sentient robot vacuum', 'Lord|Sir|Mister|Brother|Unit',
  'crumbs|dust|sock|charger|carpet|bump|corner|cable|toe|lego|cat|hair|cereal|whirr|doorframe|rug|sofa|staircase|beep|dog|peanut|lint|tassel|kitchen|baseboard|wall|curtain|grout|dustbin|vengeance|sorrow|fringe',
  'the Eternal|Who Knows|3000|the Undocked|Vengeance')
T('sourdough starter', 'Big|Old|Sir|Aunt|Saint',
  'bubbles|yeasty|gluten|doughy|clive|crust|bread|flour|lactobacillus|kevin|burp|tang|levain|ferment|blob|goo|carl|sour|hooch|mother|beast|gloop|crumb|rye|wheat|starter|puddle|loaf|crouton|barbara|fizz|paste',
  'Jr.|the Hungry|the Unkillable|Breadley|Kevin')
T('medieval peasant', 'Old|Young|Wee|Fat|Mad',
  'wat|mud|turnip|ned|bramble|piglet|gruel|dirt|onion|hog|willem|bucket|thatch|mangle|cabbage|goat|cob|ox|nettle|plough|barley|hovel|beet|wort|gilbert|swede|muck|ale|parsnip|stool|flax|bog',
  'of the Mud|Turnipson|the Damp|Who Owes Taxes|Bog')
T('goblin name', 'Grub|Snot|Nib|Mug|Wart',
  'gnash|fizzle|toe|bottle|crunch|spoon|sock|gristle|nibble|moth|pebble|grumble|button|snap|tooth|cabbage|squeak|fungus|bucket|crust|plonk|wiggle|mold|stew|bean|lint|twig|nail|gravel|bone|trinket|spittle',
  'gob|wick|nose|tooth|Esquire')
T('possum name', 'Little|Mister|Auntie|Big|Professor',
  'trash|garbage|doug|hiss|bin|night|scream|tater|marigold|moon|gremlin|apple core|gravel|hank|grape|dumpster|banana|beans|mildew|fern|pickle|leaf|doris|mulch|teeth|gutter|sock|crumb|cheese|toast|chaos|eepy',
  'the Screamer|McFeral|Sr.|Bin Lord|Doris')
T('frog name', 'Sir|Little|Professor|Big|Lord',
  'puddle|lily|ribbit|moss|swamp|croak|pond|mud|wart|bog|reed|toad|squish|damp|blob|slime|leaf|marsh|plop|fly|tadpole|bean|pickle|lettuce|button|wet|gloop|bubble|sludge|hop|newt|sog',
  'the Moist|Leapington|of the Pond|McCroak|Sog')
T('crisp flavour', 'Smoky|Sweet Chili|Extra Mature|Lightly Salted|Flamin\'',
  'pickled onion|prawn|roast chicken|cheese & onion|kebab|vinegar|bbq|lasagna|gravy|beef|paprika|curry|wasabi|truffle|sauerkraut|garlic bread|ketchup|birthday cake|yeast|haggis|crab|chorizo|sausage roll|cucumber|doner|bacon|sprout|herring|mustard|pizza|toast|fish finger',
  'Crisps|Twists|Rings|Ridges|Regret')
T('off-brand cereal', 'Frosted|Honey|Choco|Crunchy|Sugar',
  'puffs|loops|flakes|o\'s|bombs|clusters|nuggets|stars|crispies|bits|squares|pebbles|hoops|bites|chunks|rings|bunches|charms|snaps|crunch|munch|blobs|bricks|nibbles|gravel|wheels|lumps|shards|discs|cubes|meteors|husks',
  'Plus|Max|Extreme|Original|Lumps')
T('cursed sword', 'The|Blade of|Sword of|Dagger of|Axe of',
  'woe|sorrow|doom|whispers|weeping|night|bone|frost|eternal regret|ash|hunger|silence|the damned|mild inconvenience|tax|wet socks|ruin|blood moon|ten thousand screams|unpaid invoices|lost keys|the void|teething|despair|the abyss|mondays|ragnarok|shadows|crumbs|the deep|dial tone|thorns',
  'Fang|Bringer|Eater|Reaver|Crumbs')
T('gym supplement', 'Max|Alpha|Mega|Beast|Ultra',
  'whey|creatine|pump|shred|gains|bulk|protein|iron|grind|beast|cardio|rage|swole|pre-workout|bicep|quad|squat|vein|sweat|growl|hammer|tank|chalk|grunt|mass|lift|flex|core|recovery|ego|mirror selfie|leg day',
  'Fuel|Matrix|Stack|Formula|Ego')
T('motivational poster', 'Dream|Believe|Hustle|Grind|Achieve',
  'harder|daily|loudly|anyway|quietly|until it hurts|in silence|like a goose|on a monday|without snacks|while crying|in the car|like nobody\'s watching|with spite|at 4am|in sweatpants|on purpose|like a raccoon|before coffee|in the shower|out of spite|with your whole chest|like a pigeon|as a team|alone|forever|despite everything|in a hammock|with confidence|unbothered|in the pub|anyway, again',
  'Every Day|or Die Trying|and Smile|No Excuses|(Terms Apply)')
T('local news headline', 'Local Man|Area Woman|Pensioner|Toddler|Retired Dentist',
  'fights seagull|marries goose|wins pie contest|banned from bingo|outruns tram|befriends fox|loses chess to pigeon|finds Roman coin|sues weather app|builds ark|adopts crab|stuck in revolving door|eats 40 croquettes|lost in maize maze|elected mayor|arrested for yodelling|swims to England|grows giant cabbage|steals bin|rescued from dune|opens petting zoo|runs marathon in clogs|duels swan|knits sweater for statue|fined for kite|starts cult|wins arm wrestle|evicted by bees|sees ghost|bakes 2m pie|calls police on moon|wins lottery',
  'Again|in Pajamas|for Third Time|on Live TV|"Would Do It Again"')
T('holiday rental listing', 'Cozy|Rustic|Charming|Quirky|Historic',
  'basement|silo|shed|bunker|caravan|yurt|cupboard|lighthouse|boat|attic|garage|treehouse|chapel|windmill|bus|tipi|igloo|hobbit hole|container|barn|dovecote|phone box|tower|grain bin|cellar|portakabin|tent|crypt|watermill|signal box|lift shaft|stable',
  'with Ghost|near Motorway|(No Windows)|Shared Toilet|Bring Own Bed')
T('sea shanty', 'The|Haul Away the|Drunken|Bonny|Leave Her',
  'kipper|sailor|herring|bosun|whale|mermaid|anchor|captain|cod|cabin boy|seagull|barnacle|rum|lobster|tide|walrus|harpoon|mackerel|crab|oyster|fog|bilge|kelp|plank|sardine|pirate|lugger|galley|squid|scallop|turbot|bucket',
  'Shanty|Lament|Song|Roll|Johnny')
T('hangover cure', 'The|Hair of the|Double|Grandma\'s|Deadly',
  'dog|pickle juice|egg|bacon|kebab|banana|aspirin|gravy|coconut water|toast|chips|cola|raw onion|herring|ginger|chili|soup|nap|regret|fry-up|ice bath|crisps|hummus|eel|kombucha|cheese|burrito|sauna|lemonade|charcoal|darkness|duvet',
  'Smoothie|Protocol|Situation|Remedy|Nap')
T('rejected Olympic sport', 'Synchronised|Competitive|Extreme|Freestyle|Underwater',
  'napping|queuing|ironing|bin chasing|goose wrangling|sighing|parallel parking|tram dodging|cheese rolling|crying|complaining|sock sorting|shopping trolley|lawn bowling|toddler herding|pigeon racing|sudoku|meal prep|small talk|dad dancing|kite flying|hedge trimming|bread kneading|eyebrow raising|ladder holding|fork bending|ghosting|apologising|mattress flipping|umbrella fighting|eating soup|pillow throwing',
  'Relay|(Men\'s)|Marathon|Doubles|Final')
T('karaoke persona', 'Lil|Miss|Captain|Dirty|Golden',
  'power ballad|tambourine|falsetto|key change|mic drop|sequin|velvet|chorus|reverb|disco|diva|lyrics|harmony|encore|glitter|tequila|serenade|duet|ballad|bridge|yodel|vibrato|crescendo|belter|spotlight|smoke machine|feather boa|high note|rhinestone|wail|showtune|banshee',
  'Supreme|Unleashed|Live|Deluxe|Banshee')
T('evil twin', 'Dark|Evil|Shadow|Bizarro|Discount',
  'kevin|janet|accountant|dentist|librarian|barista|uncle|mayor|teacher|influencer|landlord|neighbour|grandma|vicar|plumber|lifeguard|substitute|dad|intern|CEO|estate agent|yoga teacher|lollipop lady|postman|barber|pharmacist|lawyer|magician|chef|weatherman|vet|you',
  '(but Taller)|with a Goatee|from Accounting|Who Knows|(but Nicer)')
T('ghost name', 'Lady|Sir|Little|Old|Lord',
  'wail|mist|whisper|shroud|moan|chill|chain|creak|candle|cobweb|fog|ash|sigh|lantern|bedsheet|draft|echo|rattle|gloom|moth|attic|static|shiver|quill|vapour|hush|bones|murmur|wisp|chandelier|dust|boo',
  'of the Landing|the Unrested|Who Rearranges Spoons|the Mildly Upset|Boo')
T('goose name', 'Sir|Lord|Captain|Big|General',
  'honk|hiss|chaos|crust|bread|pond|feather|waddle|beak|puddle|menace|thunder|gravel|pickle|bagel|duvet|crumb|lettuce|terror|chompy|biscuit|park|wing|gravy|riot|grumble|scream|tantrum|nugget|ruckus|crime|bonk',
  'the Unhinged|Honkington|the Menace|of the Pond|Bonk')
T('witch name', 'Old|Auntie|Granny|Wicked|Sister',
  'hemlock|toadflax|cauldron|nightshade|thistle|bramble|raven|moth|mugwort|newt|willow|ember|hex|mandrake|yarrow|candle|broom|bones|soot|nettle|bat|vervain|tansy|briar|mildew|kettle|ash|fern|spindle|fog|turnip|cat',
  'Wartwhistle|of the Marsh|the Damp|Grimble|Mildew')
T('group chat name', 'The|Certified|Unhinged|Emotional|Silent',
  'goblins|gremlins|raccoons|chaos|brunch|support group|book club|disaster|hot mess|feral|cult|hens|potatoes|nuggets|gossip|crisis|soup|lads|pigeons|meme|sad girls|snacks|swamp|dad joke|spreadsheet|delulu|chickens|ghosts|bingo|yap|witches|committee',
  'Society|Club|Support Group|HQ|(Muted)')
T('midlife crisis', 'Sudden|Quiet|Full-Blown|Tasteful|Late',
  'motorbike|sourdough|marathon|tattoo|guitar|leather jacket|sports car|kayak|triathlon|podcast|sailboat|vinyl|pottery|ironman|beard|earring|crossfit|ukulele|surfboard|e-bike|whisky|drum kit|kombucha|camper van|paddleboard|beekeeping|piercing|metal detector|band|vineyard|hot sauce|LinkedIn post',
  'Phase|Era|Journey|Situation|Arc')
T('dungeon boss', 'The|Ancient|Undying|Mega|Corrupted',
  'slime|lich|golem|hydra|dragon|wyrm|ooze|kraken|minotaur|wraith|basilisk|spider queen|mimic|troll|ogre|cyclops|jelly|demon|scorpion|warlock|toad king|mushroom|knight|wizard|tax collector|landlord|goblin king|skeleton|necromancer|chimera|manticore|toaster',
  'Lord|of the Deep|(Phase 2)|Eternal|Toaster')

# ---------------------------------------------------------------- roughen up the tamest of batch 1
SPICE = {
  'perfume': {'rain': 'wet dog', 'salt': 'pocket lint', 'iris': 'tax return', 'musk': 'printer toner', 'linen': 'hospital', 'moss': 'basement', 'ink': 'burnt toast'},
  'paint colour': {'oat': 'sad oat', 'biscuit': 'soggy biscuit', 'mushroom': 'mild regret', 'dove': 'divorce', 'tea': 'cold tea', 'cream': 'expired cream'},
  'bakery': {'knead': 'chaos', 'whisk': 'trauma', 'oven': 'goblin', 'sprinkle': 'betrayal', 'poppy': 'witchcraft', 'crumble': 'feral'},
  'sandwich': {'club': 'crime', 'egg': 'sadness', 'tuna': 'vengeance', 'cucumber': 'anxiety', 'leftover': 'petrol station', 'ham': 'tuesday'},
  'fashion label': {'oat': 'raccoon', 'mira': 'gravel', 'dove': 'bin', 'vera': 'mildew', 'rue': 'puddle', 'cotton': 'chaos'},
  'novel title': {'memory': 'microwave', 'seed': 'goose', 'map': 'tax return', 'bridge': 'casserole', 'swan': 'divorce', 'night': 'seagull'},
  'spa treatment': {'honey': 'regret', 'mud': 'swamp', 'milk': 'gravy', 'salt': 'gravel', 'oat': 'crouton', 'rose': 'pickle'},
  'candle scent': {'library': 'wet dog', 'cookie': 'burnt toast', 'garden': 'divorce', 'sweater': 'dad\'s car', 'tea': 'printer', 'porch': 'crime scene'},
  'nail polish colour': {'ballet': 'unpaid invoice', 'plum': 'bruise', 'ocean': 'swamp', 'blush': 'ketchup', 'petal': 'raccoon', 'pearl': 'kombucha'},
}
for s in SETS:
    swap = SPICE.get(s['topic'], {})
    for k in swap: assert k in s['day'], (s['topic'], k)
    s['day'] = [swap.get(w, w) for w in s['day']]


def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

bad, seen = [], set()
for s in SETS:
    n = (len(s['month']), len(s['day']), len(s['letter']))
    if n != (5, 32, 5): bad.append(f"{s['topic']}: {n}")
    dupes = {w for w in s['day'] if s['day'].count(w) > 1}
    if dupes: bad.append(f"{s['topic']}: repeated day words {sorted(dupes)}")
    if any(not w for w in s['month'] + s['day'] + s['letter']): bad.append(f"{s['topic']}: empty word")
    s['id'] = slug(s['topic'])
    if s['id'] in seen: bad.append(f"duplicate topic {s['id']}")
    seen.add(s['id'])
if bad:
    print('\n'.join(bad)); sys.exit(1)

out = Path(__file__).with_name('sets.json')
out.write_text(json.dumps([{k: s[k] for k in ('id', 'topic', 'month', 'day', 'letter')} for s in SETS], ensure_ascii=False, separators=(',', ':')))
print(f'{len(SETS)} topics -> {out.name} ({out.stat().st_size // 1024} KB)')
