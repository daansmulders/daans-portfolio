"""Builds sets.json: every topic's word lists, checked for shape.

Each entry: topic, month openers (5: Jan-Mar, Apr-Jun, Jul-Aug, Sep-Oct, Nov-Dec),
day words (32, day 32 is part of the joke), closing words (5: a-e, f-j, k-o, p-t, u-z).
Run: python3 build_sets.py
"""
import unicodedata, json, re, sys
from pathlib import Path
import more_templates

S = lambda s: [w.strip() for w in s.split('|')]
SETS = []
def T(topic, month, day, letter):
    SETS.append({'topic': topic, 'month': S(month), 'day': S(day), 'letter': S(letter)})

# other card templates: each row is one input, in the order the words make the name
TEMPLATES = {'zodiac': (12, 5), 'shirt': (8, 10), 'snack': (8, 5), 'now': (6, 8), 'emoji': (12, 5)}
def X(tpl, topic, *rows):
    SETS.append({'topic': topic, 'tpl': tpl, 'w': [S(r) for r in rows]})

T('name generator', 'The Ultimate|Your Official|Certified|Totally Real|Viral',
  'Name-o-matic|Namer|Naming Engine|Moniker Machine|Title Forge|Label Maker|Alias Oracle|Nickname Factory|Name Dispenser|Name Wizard|Name Machine|Christening Device|Baptizer|Name Cannon|Word Blender|Name Lab|Brand Engine|Moniker Mixer|Title Tumbler|Name Roulette|Name Slot Machine|Monikerator|Nameificator|Nameinator|Name Synthesizer|Name Printer|Name Vendor|Alias Factory|Handle Maker|Nomenclatron|Namesmith|Name Blaster',
  '3000|Pro|Deluxe|Plus|.exe')
T('elf name', 'Jingle|Twinkle|Sparkle|Tinsel|Frosty',
  'Sprout|Gingerbread|Snowball|Mittens|Cranberry|Pudding|Nutmeg|Cinnamon|Candy Cane|Eggnog|Mistletoe|Holly|Marzipan|Chestnut|Stocking|Sleigh|Icicle|Cracker|Bauble|Garland|Fruitcake|Turkey|Gravy|Sherry|Wrapping Paper|Pinecone|Fireplace|Snowflake|Reindeer|Biscuit|Mince Pie|Pigs in Blankets',
  'McJingles|Toes|Pants|von Sleigh|the Overworked')
T('reindeer name', 'Captain|Little|Big|Sir|Lady',
  'Thunderhooves|Snowdrift|Glitterbum|Frostbite|Pudding|Antlers|Sprinkles|Blizzard|Moonbeam|Nibbles|Tinsel|Biscuit|Rocket|Hoofington|Sleet|Velvet|Gumdrop|Snort|Twinkletoes|Marshmallow|Clatter|Jingle|Puddle|Fudge|Sledge|Avalanche|Mittens|Crumble|Nugget|Bonk|Turbo|Gravy',
  'the Lost|Junior|the Unreliable|von Lapland|the Ninth')
T('Christmas jumper', 'Festive|Itchy|Ugly|Glittery|Knitted',
  'Pudding|Reindeer|Snowman|Penguin|Robin|Sprout|Gingerbread Man|Turkey|Polar Bear|Santa|Elf|Llama|Corgi|Dinosaur|Snowflake|Christmas Tree|Bauble|Candle|Cracker|Stocking|Owl|Cat|Moose|Sloth|Narwhal|Pizza|Unicorn|Hedgehog|Squirrel|Fox|Bear|Goose',
  'with Bells|That Lights Up|from Nan|with Pompoms|(Size XXL)')
X('zodiac', 'tarot card',
  'The Furious|The Snacking|The Two-Faced|The Crying|The Fabulous|The Organised|The Undecided|The Petty|The Runaway|The Overworked|The Weird|The Daydreaming',
  'Pigeon|Spreadsheet|Croissant|Ex|Goose')
X('zodiac', 'cosmic alter ego',
  'Captain|Lord|Madame|Doctor|Baroness|Agent|Professor|DJ|Saint|Grand Duke|Comrade|Sister',
  'Stardust|Moonpie|Nebula|von Comet|Meteorite')
X('shirt', 'office villain',
  'The Silent|The Passive-Aggressive|The Reply-All|The Microwave-Fish|The Calendar|The Keyboard-Smashing|The Stapler-Stealing|The Fridge-Note',
  'Intern|Manager|Consultant|Overlord|Auditor|Coordinator|Ninja|Goblin|Strategist|Spreadsheet')
X('shirt', 'festival persona',
  'Glitter|Mud|Neon|Bucket-Hat|Wristband|Poncho|Tent|Sunburnt',
  'Fairy|Gremlin|Prophet|Raver|Wizard|Philosopher|Legend|Disaster|Shaman|Toddler')
X('snack', 'sandwich name',
  'The Soggy|The Lonely|The Crunchy|The Sticky|The Midnight|The Suspicious|The Cheesy|The Overcaffeinated',
  'Panic Bap|Regret Roll|Club Deluxe|Toastie|Triple-Decker')
X('snack', 'fast-food mascot',
  'Captain|Mister|Lil|Big|Uncle|Professor|Auntie|Sir',
  'Nugget|Crispy|Dippy|Saucy|Wrapper')
X('now', 'sleep paralysis demon',
  'Midnight|Dawn|Brunch|Afternoon|Teatime|Late-Night',
  'Gary|Brenda|Kevin|Susan|Derek|Linda|Steve|Trevor')
X('now', 'current mood',
  'Feral|Sleepy|Corporate|Snacky|Chaotic|Haunted',
  'Gremlin|Potato|Raccoon|Pigeon|Goblin|Croissant|Swamp Thing|Possum')
X('zodiac', 'medieval title',
  'Sir|Lady|Duke|Bishop|Jester|Knight|Squire|Baron|Friar|Countess|Heretic|Peasant',
  'of the Swamp|the Unwashed|of Lidl|the Damp|of Ikea')
X('zodiac', 'coven name',
  'Moonbeam|Hexley|Agatha|Thistle|Morwenna|Raven|Bramble|Esmeralda|Nightshade|Willow|Hazel|Grimelda',
  'Cauldronbottom|Toadwhistle|of the Woods|Mossfoot|the Overdue')
X('zodiac', 'wrestling persona',
  'Macho|Ultimate|Iron|Hurricane|Stone Cold|Mega|Rowdy|Sergeant|Big Daddy|Dr.|Captain|King',
  'Kevin|Destroyer|Meatball|Thunder|Tax Return')
X('shirt', 'evil wizard',
  'Blackcloak|Whitebeard|Greyhat|Bluestocking|Redeye|Greentooth|Goldtooth|Purplepants',
  'the Unwise|of Tuesdays|the Damp|the Mildly Evil|of the Group Chat|the Unpaid|Who Forgot|the Overdue|of the Wifi|the Lactose-Intolerant')
X('shirt', 'techno duo',
  'Midnight|Ghost|Concrete|Ocean|Cherry|Moss|Banana|Velvet',
  'Tuesday|Divorce|Pigeons|Lasagne|Department|Situation|Experience|Accountants|Wizards|& Sons')
X('shirt', 'cowboy name',
  'Black|White|Dusty|Blue|Red|Green|Yellow|Pink',
  'Jack|Kid|Sheriff|Bandit|Bart|Revolver|Cactus|Tumbleweed|Horseshoe|Gary')
X('snack', 'craft beer label',
  'Sourdough|Orchard|Salty|Sugar Rush|Pasta|Butcher|Brie|Espresso',
  'Flat Lager|Pale Ale|Sour|Stout|Triple IPA')
X('snack', 'gremlin name',
  'Crumb|Turnip|Crunch|Sugarpuff|Noodle|Gristle|Stinkcheese|Bean',
  'the Exhausted|the Drowsy|the Feral|the Unhinged|the Unstoppable')
X('snack', 'dragon name',
  'Breadwing|Leaffang|Crispscale|Sweettooth|Noodleclaw|Meatbreath|Cheddarmaw|Beanburn',
  'the Sleepy|the Smouldering|the Fiery|the Blazing|the Apocalyptic')
X('now', 'horror film',
  'Midnight|Dawn|Coffee Break|Lunch Break|Rush Hour|Bedtime',
  'of Giggles|of Tears|of Love|of Thumbs|of Prayer|of Death|in Flames|of Smiles')
X('now', 'Viking name',
  'Bjorn|Sigrid|Olaf|Freya|Ragnar|Astrid',
  'the Hysterical|the Sobbing|the Lover|the Agreeable|the Grateful|the Dead|the Burning|the Coping')
X('now', 'drag queen name',
  'Miss Midnight|Lady Dawn|Mimi Brunch|Anita Lunch|Happy Hour|Ivana Nightcap',
  'Giggles|Sobsalot|LaLove|Thumbsup|Blessings|Deadly|Flames|Coping')
for t in more_templates.EN: X(*t)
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
    if 'tpl' in s: continue
    swap = SPICE.get(s['topic'], {})
    for k in swap: assert k in s['day'], (s['topic'], k)
    s['day'] = [swap.get(w, w) for w in s['day']]


# ================================================================ Nederlands: eigen onderwerpen, geen vertalingen
T('French wine château', 'Château|Domaine|Clos|Maison|Cuvée',
  'de la Baguette|du Fromage|Le Croissant|des Escargots|de Pamplemousse|du Brie|de la Grenouille|du Petit Pois|des Moules|du Camembert|de la Crêpe|du Béret|de la Pétanque|du Mime|des Oignons|de la Moutarde|du Pigeon|des Vélos|de la Vache|du Saucisson|de Monsieur Chat|de la Grève|du Lundi|du Parapluie|de la Brioche|du Cornichon|des Champignons|de la Mayonnaise|du Gâteau|des Poireaux|de la Ratatouille|du Tracteur',
  'Grand Cru|Vieilles Vignes|Réserve|Supérieur|Premier Cru')
SETS_EN, SETS = SETS, []

T('naamgenerator', 'De Ultieme|Jouw Officiële|Gecertificeerde|Echte|Virale',
  'naam-o-matic|namenmachine|namenfabriek|naamautomaat|namenmixer|naambedenker|namenkanon|doopmachine|naamsmederij|namenlab|naamtovenaar|naamblender|naamprinter|namenautomatiek|namenroulette|naamgokkast|bijnaamfabriek|aliasmachine|naamkiezer|naamschepper|naammolen|namenpers|naamdispenser|naamorakel|doopvont|naamverzinner|namenoven|namenbakkerij|naamfrituur|naamkraam|namenkermis|naambrouwerij',
  '3000|Pro|Deluxe|Plus|.exe')
T('kerstelf', 'Jingel|Twinkel|Glitter|Klingel|Sneeuw',
  'Spruitje|Peperkoek|Sneeuwbal|Want|Veenbes|Pudding|Nootmuskaat|Kaneel|Zuurstok|Advocaat|Maretak|Hulst|Marsepein|Kastanje|Sok|Slee|IJspegel|Knalbonbon|Kerstbal|Slinger|Kerststol|Kalkoen|Jus|Glühwein|Cadeaupapier|Dennenappel|Haardvuur|Sneeuwvlok|Rendier|Kerstkransje|Gourmetstel|Rollade',
  'Bellemans|Puntmuts|van de Noordpool|de Overwerkte|Tenen')
T('rendiernaam', 'Kapitein|Kleine|Grote|Meneer|Mevrouw',
  'Donderhoef|Sneeuwjacht|Glitterkont|Vriesvinger|Pudding|Gewei|Hagelslag|Sneeuwstorm|Maanstraal|Knabbel|Klatergoud|Koekje|Raket|Hoefnagel|IJzel|Fluweel|Snoepje|Snuif|Dribbel|Marshmallow|Gekletter|Bel|Plas|Karamel|Slee|Lawine|Want|Kruimel|Nugget|Bonk|Turbo|Jus',
  'de Verdwaalde|Junior|de Onbetrouwbare|uit Lapland|de Negende')
T('kersttrui', 'Feestelijke|Kriebelende|Lelijke|Glitter|Gebreide',
  'pudding|rendier|sneeuwpop|pinguïn|roodborstje|spruitje|peperkoekmannetje|kalkoen|ijsbeer|kerstman|elf|lama|corgi|dinosaurus|sneeuwvlok|kerstboom|kerstbal|kaars|kerststol|kerstsok|uil|kat|eland|luiaard|narwal|pizza|eenhoorn|egel|eekhoorn|vos|beer|gans',
  'met Belletjes|Die Oplicht|van Oma|met Pompons|(maat XXL)')
X('zodiac', 'tarotkaart',
  'De Woedende|De Snaaiende|De Tweeslachtige|De Huilende|De Fabelachtige|De Opgeruimde|De Twijfelende|De Kleinzielige|De Weglopende|De Overwerkte|De Rare|De Dagdromende',
  'Duif|Spreadsheet|Croissant|Ex|Gans')
X('zodiac', 'kosmisch alter ego',
  'Kapitein|Heer|Madame|Dokter|Barones|Agent|Professor|DJ|Sint|Groothertog|Kameraad|Zuster',
  'Sterrenstof|Maankoek|Nevel|van Komeet|Meteoriet')
X('shirt', 'kantoorschurk',
  'Stille|Passief-agressieve|Allen-beantwoorden|Magnetronvis|Agendablokker|Toetsenbordrammer|Nietmachinedief|Koelkastbriefjes',
  'Stagiair|Manager|Consultant|Opperheer|Auditor|Coördinator|Ninja|Gremlin|Strateeg|Spreadsheet')
X('shirt', 'festivalpersonage',
  'Glitter|Modder|Neon|Vissershoedje|Polsbandje|Poncho|Tent|Verbrande',
  'Fee|Gremlin|Profeet|Raver|Tovenaar|Filosoof|Legende|Ramp|Sjamaan|Peuter')
X('snack', 'broodjesnaam',
  'Het Natte|Het Eenzame|Het Krokante|Het Plakkerige|Het Nachtelijke|Het Verdachte|Het Kazige|Het Overspannen',
  'Paniekbroodje|Spijtbol|Club Deluxe|Tosti|Driedekker')
X('snack', 'snackbarmascotte',
  'Kapitein|Meneer|Kleine|Grote|Ome|Professor|Tante|Sir',
  'Nugget|Hotdog|Gehaktbal|Mayo|Frietje')
X('now', 'slaapparalysedemon',
  'Middernacht|Dageraad|Brunch|Middagdip|Happy Hour|Nachtbus',
  'Gary|Brenda|Kevin|Doris|Steve|Linda|Dave|Karen')
X('now', 'huidige mood',
  'Verwilderde|Slaperige|Zakelijke|Snaaiende|Chaotische|Spookachtige',
  'Gremlin|Aardappel|Wasbeer|Duif|Kabouter|Croissant|Moerasmonster|Buidelrat')
X('zodiac', 'middeleeuwse titel',
  'Heer|Jonkvrouw|Hertog|Bisschop|Nar|Ridder|Schildknaap|Baron|Monnik|Gravin|Ketter|Boer',
  'van het Moeras|de Ongewassene|van de Lidl|de Klamme|van de Ikea')
X('zodiac', 'heksentitel',
  'Maanstraal|Hexje|Agaath|Distel|Morwenna|Raaf|Braam|Esmeralda|Nachtschade|Wilg|Hazel|Grimelda',
  'Ketelbodem|Paddenfluit|uit het Bos|Mosvoet|de Te Late')
X('zodiac', 'worstelpersonage',
  'Macho|Ultieme|IJzeren|Orkaan|Keiharde|Mega|Ruige|Sergeant|Grote|Dokter|Kapitein|Koning',
  'Kevin|Sloper|Gehaktbal|Donder|Belastingaangifte')
X('shirt', 'kwaadaardige tovenaar',
  'Zwartmantel|Witbaard|Grijsmuts|Blauwkous|Roodoog|Groentand|Goudtand|Paarsbroek',
  'de Onwijze|van Dinsdag|de Klamme|de Beetje Kwade|van de Groepsapp|de Onbetaalde|die Het Vergat|de Te Late|van de Wifi|de Lactose-intolerante')
X('shirt', 'technoduo',
  'Nacht|Spook|Beton|Oceaan|Kers|Mos|Banaan|Fluweel',
  'Dinsdag|Scheiding|Duiven|Lasagne|Afdeling|Situatie|Ervaring|Boekhouders|Tovenaars|& Zonen')
X('shirt', 'cowboynaam',
  'Zwarte|Witte|Stoffige|Blauwe|Rode|Groene|Gele|Roze',
  'Jack|Kid|Sheriff|Bandiet|Bart|Revolver|Cactus|Stofwolk|Hoefijzer|Gary')
X('snack', 'bieretiket',
  'Zuurdesem|Boomgaard|Zoute|Suikerspin|Pasta|Slagers|Brie|Espresso',
  'Lauw Pils|Blond|Zuur|Stout|Quadrupel')
X('snack', 'kabouternaam',
  'Kruim|Knol|Kraak|Snoep|Noedel|Kluif|Stinkkaas|Boon',
  'de Uitgeputte|de Slaperige|de Wilde|de Losgeslagene|de Onstuitbare')
X('snack', 'snackdraak',
  'Broodvleugel|Bladklauw|Chipsschub|Zoettand|Noedelklauw|Vleesadem|Kaasmuil|Bonenbrand',
  'de Suffe|de Smeulende|de Vurige|de Laaiende|de Apocalyptische')
X('now', 'horrorfilm',
  'Middernacht|Ochtendgloren|Koffiepauze|Lunchpauze|Spitsuur|Bedtijd',
  'van het Gegiechel|der Tranen|van de Liefde|van de Duim|van het Gebed|des Doods|in Vlammen|van de Grijns')
X('now', 'vikingnaam',
  'Bjorn|Sigrid|Olaf|Freya|Ragnar|Astrid',
  'de Hysterische|de Snikkende|de Minnaar|de Instemmende|de Dankbare|de Dode|de Brandende|de Copende')
X('now', 'dragpersonage',
  'Miss Middernacht|Lady Dageraad|Mimi Brunch|Anita Lunch|Happy Hour|Ivana Slaapmuts',
  'Giechels|Snikkelaar|LaLiefde|Duimpje|Zegening|Doodgewoon|Vlammetjes|Coping')
for t in more_templates.NL: X(*t)

T('kattennaam', 'Meneer|Kleine|Dikke|Mevrouw|Professor',
  'kroket|frikandel|stroopwafel|poffertje|bitterbal|hagelslag|pindakaas|drop|kaasje|tompouce|oliebol|spruitje|knakworst|beschuit|muisje|appelflap|boterham|speculaas|pannenkoek|vla|kibbeling|patatje|sateetje|rookworst|eierkoek|zuurkool|hutspot|gevulde koek|krentenbol|mayo|komkommer|ontbijtkoek',
  'van Pootjes|de Derde|Snorremans|Pluis|Kroket')
T('hondennaam', 'Meneer|Opa|Kleine|Baron|Dikke',
  'koekje|worst|boef|bram|knakkie|pluk|dropje|snuffel|bobbie|takkie|sokje|tosti|keffer|frikandel|bolletje|pantoffel|kwispel|modder|knuffel|blafje|doerak|snoet|plasje|rakker|botje|vlekje|kruimel|bonkie|muppie|gekkie|pootje|stinkie',
  'van de Bank|Woefmans|de Brave|Kwijl|Stinkie')
T('bandnaam', 'De|Elektrische|Natte|Boze|Verdrietige',
  'fietsbel|dijk|kroket|polder|regenjas|mosselen|fluwelen|trambaan|schuurtje|parkeergarage|dinsdag|stroopwafel|vuurtoren|bouwmarkt|windmolen|haring|caravan|kassabon|zandzak|klompen|tegeltjes|tuinkabouter|regenpak|snackbar|zebrapad|gemeentehuis|sluiswachter|zwembad|dropveter|frituur|spitsuur|tweedehands',
  'Boys|Collectief|Orkest|Experience|Frituur')
T('kroegnaam', 'Café|De Dronken|Het Gouden|De Natte|Ome',
  'haring|anker|zwaan|ezel|kater|klomp|molen|kroon|hoek|vis|paard|tap|druif|keizer|beer|gans|kraai|zeemeeuw|bok|vos|pomp|uil|kat|ster|reiger|tram|kip|baron|aap|walvis|dorst|pint',
  '& Zonen|Lokaal|Bar|Tapperij|Pint')
T('start-up', 'Slim|Hyper|Groen|Just|Open',
  'fiets|stroop|tulp|kaas|dijk|wolk|bit|pixel|haring|polder|molen|klomp|data|byte|zaadje|bloem|stap|pulse|loop|vonk|groei|plant|kroket|bol|deel|duurzaam|lokaal|slim|vibe|nest|hub|lab',
  '.nl|.ai|ly|Labs|Kroket')
T('rappersnaam', 'Lil|Jonge|Dikke|MC|Mister',
  'hagelslag|vla|schoonmoeder|belastingaangifte|appelmoes|caravan|kortingsbon|bitterbal|ov-chip|pindakaas|rijbewijs|dropje|bakfiets|regenpak|fietsband|sudoku|koopzondag|zwemdiploma|tosti|leasebak|kringloop|hypotheek|plantenbak|wasmand|stamppot|campingstoel|thermoskan|knakworst|rookworst|bingo|gehaktbal|zuurkool',
  'G|Money|Swag|Jr.|Bingo')
T('superheldennaam', 'Kapitein|De Geweldige|Super|Dokter|De Machtige',
  'stamppot|fietspomp|regenjas|dijk|tosti|drop|kaasschaaf|polder|stroopwafel|bakfiets|windkracht|bitterbal|hagelslag|klomp|spruit|parkeermeter|dinsdag|waterkoker|zeemeeuw|vla|plantenspuit|hooikoorts|haring|dakgoot|tegel|knipperlicht|ovenschaal|zebrapad|natte sok|plassen|thermoskan|middagdutje',
  'Man|Vrouw|Kid|Brigade|Middagdutje')
T('schurkennaam', 'Dokter|Baron|Heer|De Beruchte|Graaf',
  'doem|parkeerboete|allen beantwoorden|file|wachtrij|regen|vertraging|belastingdienst|tegenwind|wespen|spam|storing|maandag|kassabon|kantoortuin|koffieautomaat|storm|aangifte|wachtwoord|zure regen|natte sokken|wifi-loos|ochtendspits|zwarte sneeuw|treinvertraging|zegeltjes|vochtplek|hooikoorts|rookmelder|buurman|lekke band|vergadering',
  'von Doem|de Verschrikkelijke|Maximus|Opperheer|Vochtplek')
T('tovenaarsnaam', 'Oude|Grote|Wijze|Hoge|Natte',
  'baard|pad|paddenstoel|uil|knol|kaars|mos|ketel|kikker|toverstaf|kruimel|mist|steen|egel|wilg|braam|sok|soep|brandnetel|thee|heg|beschuit|rups|pompoen|eikel|kruid|wortel|ganzenveer|keutel|drop|spinrag|kruiwagen',
  'de Wijze|de Natte|van het Bos|Snorrebaard|Kruiwagen')
T('piratennaam', 'Kapitein|Eenogige|Zoute|Gekke|Ouwe',
  'haring|rum|kraken|beschuit|papegaai|sabel|kombuis|scheurbuik|anker|loopplank|dukaat|inktvis|kruit|haak|zeewier|kreeft|kanon|muiterij|zeemeeuw|schat|houten been|vissoep|kompas|getij|krab|grog|paling|schipbreuk|kokosnoot|buit|mast|sardien',
  'Baard|de Ongewassene|Botten|Vanderzee|Sardien')
T('worstelaarsnaam', 'De|Grote|Macho|IJzeren|Hakbijl',
  'donder|lasagne|belastingcontrole|gehaktbrood|grizzly|kettingzaag|hypotheek|vulkaan|koevoet|bulldozer|soufflé|tornado|container|panter|spreadsheet|houthakker|cobra|jus|aardbeving|woordenboek|dynamiet|grasmaaier|kraken|ovenschotel|orkaan|pitbull|pensioen|sloopkogel|goliath|kussen|hamer|huisbaas',
  'Jansen|Vernietiger|Supreme|Jr.|Hamer')
T('cocktail', 'De|Rokerige|Bevroren|Vieze|Middernacht',
  'jenever|advocaat|komkommer|belastingaangifte|drop|grapefruit|kampvuur|fluweel|zuurtje|stroop|disco|honing|zout|lagune|basilicum|tiki|vlierbloesem|chili|kaneel|perzik|rabarber|bitter|gember|munt|yuzu|karamel|mist|kers|framboos|limoen|espresso|middernacht',
  'Sour|Spritz|Mule|Fizz|Middernacht')
T('speciaalbier', 'Troebel|Dubbel|Tripel|Zuur|Imperial',
  'kabouter|mango|eenhoorn|kosmos|ketel|baard|bos|tractor|zonnebrand|havermout|tovenaar|nevel|grapefruit|donder|mug|fluweel|raket|eland|ananas|draak|houthakker|sap|koffie|moeras|ontbijtgranen|kraai|kampvuur|perzik|hipster|donut|honing|bijl',
  'IPA|Stout|Blond|Bok|Kabouter')
T('snackbarnaam', 'Cafetaria|Snackbar|Friet|Het Vette|Smulpaleis',
  'kroket|frikandel|bamischijf|kaassoufflé|viandel|berenklauw|mexicano|loempia|bitterbal|curry|mayo|oorlog|speciaal|kipcorn|knakworst|nasibal|gehaktbal|patatje|saté|zuurkool|uitsmijter|tosti|kipnugget|frikadel|gyros|shoarma|kibbeling|kapsalon|lekkerbekje|vette hap|smulbox|vlammetje',
  'Corner|Express|Paleis|& Zn.|Vlammetje')
T('nieuwe frituursnack', 'Dubbele|Speciale|Krokante|Halve|Vette',
  'kroket|bal|staaf|schijf|rol|soufflé|frits|vlam|bol|klauw|stick|nugget|ring|knots|bom|blok|pakket|worst|loempia|kipcorn|bonk|ufo|wolk|baksteen|knaller|dingetje|bunker|torpedo|meteoor|kogel|zuiltje|plof',
  'Speciaal|Oorlog|Pinda|Mayo|Plof')
T('chipssmaak', 'Rokerige|Sweet Chili|Extra Belegen|Licht Gezouten|Pittige',
  'zure bom|garnaal|kip|kaas & ui|kebab|azijn|bbq|lasagne|jus|paprika|kerrie|wasabi|truffel|zuurkool|knoflookbrood|ketchup|verjaardagstaart|joppiesaus|frikandel|haring|stamppot|drop|pindasaus|mosterd|pizza|tosti|kibbeling|bitterbal|oliebol|speculaas|hagelslag|appelmoes',
  'Chips|Ribbels|Ringen|Krullen|Spijt')
T('energiedrank', 'Mega|Xtreme|Ultra|Hyper|Turbo',
  'donder|kabouter|blauw|bliksem|woede|nitro|gif|toxisch|plasma|cobra|knal|volt|chaos|furie|paniek|golf|meltdown|draaikolk|raket|lava|ruis|hartkloppingen|slapeloosheid|crunch|beest|gekrijs|rel|overdrive|zweet|draak|radium|gremlin',
  'Fuel|Knal|Sap|Rush|Hartkloppingen')
T('dorpsnaam', 'Oud|Nieuw|Sint|Groot|Klein',
  'Kaasveen|Modderhoek|Natterdijk|Ganzenbroek|Kneuterdam|Plasmolen|Sompeloo|Boerenbuik|Hapsedijk|Kwakkelveen|Vlaaienhoek|Pruttelwolde|Zompenburg|Knolhuizen|Zeurdorp|Klunderdam|Snertwoude|Moddergat|Tobbedijk|Hoestendam|Kroketveen|Pannekoekhorst|Wiebelzand|Kwekkendonk|Puddingwolde|Slootdorp|Schuddebroek|Rommelhuizen|Dorstige Hoek|Ploeterveen|Bloemkooldam|Drijfzand',
  'aan Zee|aan de Rijn|op de Hei|bij Zwolle|in het Veen')
T('huisnaam', 'Villa|Huize|Het|Hoeve|Chalet',
  'Zonnestraal|Rustoord|Weltevreden|Kwetternest|Lekkerbekje|Nooitgedacht|Mijn Genoegen|Zorgvliet|Vreugdevol|Duinzicht|Zeezicht|Hypotheek|Slotje|Ons Stekje|Pensioen|Kakelbont|Waakzaam|Zandkorrel|Kneuterlust|Slaapwel|Plaskoppie|Hooiberg|Dijkzicht|Stormvloed|Drijfzand|Windkracht|Bijna Af|Tochtgat|Hoogwater|Vochtplek|Spinnenweb|Kapitaal',
  '(te koop)|aan Zee|& Zn.|II|bij de Dijk')
T('vakantiehuisje', 'Knus|Rustiek|Sfeervol|Uniek|Historisch',
  'kelder|silo|schuurtje|bunker|caravan|yurt|bezemkast|vuurtoren|woonboot|zolder|garage|boomhut|kapel|molen|bus|tipi|iglo|hobbithol|container|hooiberg|duiventil|telefooncel|toren|graansilo|kippenhok|bouwkeet|tent|crypte|watermolen|seinhuis|liftschacht|stal',
  'met Spook|aan de Snelweg|(zonder Ramen)|Gedeeld Toilet|Eigen Bed Meenemen')
T('bootnaam', 'De|Zee|Natte|Liquide|Vrije',
  'aandelen|therapie|dividend|alimentatie|bonus|ontsnapping|maas in de wet|midlife|crisis|offshore|vrijheid|pensioen|vitamine zee|cashflow|liquiditeit|zonsondergang|happy hour|tweede vrouw|belasting|natte voeten|wijn|bries|fusie|commissie|walverlof|dagdroom|teruggave|gouden handdruk|aquaholic|oceaan|salaris|knoop',
  'II|Drijvend|Alweer|Onder Voorbehoud|Crisis')
T('gemeenteproject', 'Project|Programma|Werkgroep|Pilot|Visie',
  'Samen|Groen|Slim|Veilig|Duurzaam|Bruisend|Vitaal|Verbonden|Wendbaar|Fietsvriendelijk|Klimaatbestendig|Inclusief|Toekomstbestendig|Circulair|Gezond|Sociaal|Ondernemend|Leefbaar|Vergroend|Bereikbaar|Krachtig|Levendig|Energiek|Wijkgericht|Lerend|Innovatief|Zorgzaam|Digitaal|Robuust|Proactief|Integraal|Schoon',
  'Centrum|Wonen|Doen|2030|Samen')
T('LinkedIn-functietitel', 'Chief|Senior|Lead|Head of|Medior',
  'vibes|growth|verbinding|storytelling|people|geluk|innovatie|cultuur|disruptie|momentum|gezelligheid|ecosysteem|alignment|impact|nieuwsgierigheid|welzijn|evangelie|denkkracht|hustle|magie|transformatie|reis|community|speelsheid|helderheid|chaos|visie|purpose|energie|verwondering|kombucha|ninja',
  'Officer|Ninja|Evangelist|Architect|Fluisteraar')
T('vergadering', 'Snelle|Wekelijkse|Urgente|Optionele|Verplichte',
  'sync|afstemming|check-in|standup|kick-off|retro|deep dive|brainstorm|heidag|teamuitje|inloopsessie|bijpraat|walkthrough|evaluatie|roadmap|vibe check|terugblik|vooruitblik|jam|workshop|1-op-1|plenaire|ideesessie|demo|planning|review|koffiemoment|taskforce|crisisberaad|lunchlezing|sprint|borrel',
  '(had een mail kunnen zijn)|deel 2|— verzet|(geen agenda)|Borrel')
T('groepsappnaam', 'De|Gecertificeerde|Ontspoorde|Emotionele|Stille',
  'kabouters|gremlins|wasberen|chaos|brunch|steungroep|leesclub|ramp|puinhoop|beesten|sekte|kippen|aardappels|nuggets|roddel|crisis|soep|mannen|duiven|memes|sippies|snacks|moeras|vaderhumor|spreadsheet|delulu|ganzen|spoken|bingo|klets|heksen|commissie',
  'Club|Genootschap|Steungroep|HQ|(Gedempt)')
T('sportclub', 'VV|SV|De|Ons|Vereniging',
  'Kroketten|Knakkers|Zeemeeuwen|Dinsdagen|Polderhanen|Natte Sokken|Vlaaien|Regenpakken|Haringen|Klompen|Molenaars|Bitterballen|Duivenmelkers|Zuurkolen|Tuinkabouters|Dijkwerkers|Gehaktballen|Spruitjes|Ganzen|Fietsbellen|Paddenstoelen|Tegenwind|Hooikoortsers|Wespen|Rookworsten|Kwakkels|Snertpotten|Mosselen|Pannenkoeken|Hagelslagen|Kaaskoppen|Waterratten',
  'Combinatie|Vooruit|United|Kampioenen|Tegenwind')
T('lokale nieuwskop', 'Man (54)|Vrouw (71)|Gepensioneerde|Peuter|Tandarts',
  'vecht met meeuw|trouwt met gans|wint taartwedstrijd|krijgt bingoverbod|is sneller dan tram|redt kat uit boom|verliest schaakpartij van duif|vindt Romeinse munt|klaagt weerapp aan|bouwt ark|adopteert krab|zit vast in draaideur|eet 40 kroketten|verdwaalt in maisdoolhof|wordt burgemeester|opgepakt om jodelen|zwemt naar Engeland|kweekt reuzenkool|steelt kliko|gered uit duin|opent kinderboerderij|loopt marathon op klompen|duelleert met zwaan|breit trui voor standbeeld|beboet om vlieger|begint sekte|wint armworstelen|uitgezet door bijen|ziet spook|bakt vlaai van 2 meter|belt politie om maan|wint loterij',
  'Alweer|in Pyjama|voor Derde Keer|Live op Tv|"Zou Het Zo Weer Doen"')
T('afzegsmoes', 'Sorry,|Helaas,|Oei,|Balen,|Ach,',
  'mijn kat|de oppas|mijn fiets|de NS|mijn schoonmoeder|de wasmachine|mijn kamerplant|de buurman|mijn huisarts|de verwarming|mijn zuurdesem|de loodgieter|mijn goudvis|de wifi|mijn rug|de kliko|mijn horoscoop|de stormschade|mijn teen|de hooikoorts|mijn gans|de belastingdienst|mijn neef|de pakketbezorger|mijn tante|de rookmelder|mijn sokken|de muizen|mijn boekenclub|de dakgoot|mijn spiegel|de maan',
  'heeft me nodig|is ziek|is kwijt|zit vast|doet raar')
T('meeuwenbende', 'De|Grote|Zoute|Beruchte|Krijsende',
  'patat|boulevard|haven|pier|haring|prullenbak|ijsje|broodje|snavel|duif|kibbeling|makreel|strandwacht|parasol|strandtent|toerist|kroket|zonnebrand|wind|duin|vuurtoren|korst|emmer|vleugel|stroopwafel|veer|brood|gekrijs|dak|viskraam|peuter|golf',
  'Crew|Maffia|Kartel|Syndicaat|Kroket')
T('duivennaam', 'Ome|Kleine|Dikke|Meneer|Generaal',
  'kruimel|gekoer|brood|dak|goot|vensterbank|stoep|friet|veer|tram|plein|klok|kerktoren|bankje|pinda|zaadje|zebrapad|perron|lantaarnpaal|regenpijp|schoorsteen|kroket|nest|vleugel|toerist|terras|bakfiets|kliko|broodkorst|standbeeld|markt|duivenmelker',
  'de Koerder|van het Plein|Pootje|Vliegmans|Standbeeld')
T('ganzennaam', 'Meneer|Heer|Kapitein|Dikke|Generaal',
  'gak|gesis|chaos|korst|brood|vijver|veer|gewaggel|snavel|plas|plaag|donder|grind|augurk|bagel|dekbed|kruimel|sla|terreur|bijter|koekje|park|vleugel|jus|rel|gemopper|gekrijs|driftbui|nugget|herrie|misdaad|bonk',
  'de Ontspoorde|Gakkington|de Plaag|van de Vijver|Bonk')
T('fietsnaam', 'Ouwe|Roestige|Rammelende|Snelle|Trouwe',
  'bel|spaak|ketting|zadel|krakkemik|rammelaar|knerp|piep|kettingkast|snelbinder|terugtraprem|bagagedrager|dynamo|wiebel|krasser|band|velg|lamp|knijper|kratje|mandje|nat zadel|tegenwind|knerpie|ijzeren hein|roestbak|dijkfiets|bakfiets|omafiets|racer|fietsbel|slot',
  'de Onverwoestbare|uit de Gracht|Jr.|de Gestolene|Slot')
T('tuinkabouternaam', 'Ome|Kleine|Ouwe|Opa|Baas',
  'paddenstoel|kiezel|steentje|kruiwagen|eikel|baard|klaver|slak|vingerhoed|braam|dennenappel|brandnetel|kool|egel|lantaarn|plas|mos|knol|paardenbloem|varen|knoop|theekop|spruit|worm|grind|beschuit|madeliefje|compost|emmer|hark|radijs|naaktslak',
  'Kabouterman|van de Heg|de Natte|Snorremans|Naaktslak')
T('kamerplantnaam', 'Kleine|Tante|Meneer|Prinses|Dikke',
  'varen|blaadje|spruitje|monstera|basilicum|mos|pothos|cactus|vijg|klimop|vetplant|palm|bonsai|klaver|tijm|aloë|bloemetje|stekel|slappe|munt|bamboe|steeltje|wortel|orchidee|boerenkool|blad|takje|zaadje|salie|kiezel|knop|olijf',
  'Jr.|de Overlevende|Teveelwater|Bladmans|Slappe')
T('polderwezen', 'Het|Het Grote|Het Natte|Het Kleine|Het Oeroude',
  'veen|sloot|polder|dijk|moeras|kelder|zolder|riool|duin|bos|mot|wad|gracht|schuur|heide|kanaal|uiterwaard|zandbak|fietskelder|bouwput|vinexwijk|parkeergarage|volkstuin|ijsbaan|kringloop|woonerf|waterput|rietkraag|spoorlijn|weiland|dorpskerk|rotonde',
  'Monster|Beest|Wezen|Ding|Spook')
T('heksennaam', 'Ouwe|Tante|Oma|Zuster|Boze',
  'wolfskers|paddenstoel|ketel|bilzekruid|distel|braam|raaf|mot|bijvoet|salamander|wilg|sintel|vloek|alruin|duizendblad|kaars|bezem|botten|roet|brandnetel|vleermuis|ijzerhard|wormkruid|doorn|schimmel|waterketel|as|varen|spinrokken|mist|knol|kat',
  'Wrattenfluit|van het Moeras|de Natte|Grimbel|Schimmel')
T('spooknaam', 'Vrouwe|Heer|Kleine|Oude|Jonkheer',
  'gejammer|mist|gefluister|lijkwade|gekreun|kou|ketting|gekraak|kaars|spinrag|nevel|as|zucht|lantaarn|laken|tocht|echo|gerammel|somberheid|mot|zolder|ruis|rilling|ganzenveer|damp|stilte|botten|gemompel|sliert|kroonluchter|stof|boe',
  'van de Overloop|de Onrustige|die Lepels Verlegt|de Licht Gepikeerde|Boe')
T('middeleeuwse kwaal', 'De|De Natte|De Zwervende|De Koninklijke|De Huilende',
  'knie|gal|elleboog|koorts|stemming|milt|teen|dampen|blaas|lever|jicht|oor|tong|darm|kin|zwaarmoedigheid|pokken|scheen|wenkbrauw|krop|neusgat|nier|wiebel|jeuk|kramp|wrat|kaak|enkel|buik|nies|gans|pudding',
  'Rot|Koorts|Pest|Zweet|Wiebel')
T('songfestivalinzending', 'Boem|Fuego|Shine|Liefde|Hallo',
  'bam|disco|vulkaan|cha cha|banaan|vuur|lalala|elektrisch|jodel|tornado|oma|wolf|ding dong|euro|donder|raket|kus|feest|accordeon|worst|neon|orkaan|kauwgom|discobal|bliksem|cowboy|maanlicht|bingo|laser|gondel|glitter|tosti',
  'Boem|Forever|Nation|Remix|(Douze Points)')
T('midlifecrisis', 'Plotselinge|Stille|Volle|Smaakvolle|Late',
  'motor|zuurdesem|marathon|tatoeage|gitaar|leren jas|sportwagen|kajak|triatlon|podcast|zeilboot|vinyl|pottenbakken|ironman|baard|oorbel|crossfit|ukelele|surfplank|e-bike|whisky|drumstel|kombucha|camper|sup-board|imker|piercing|metaaldetector|bandje|wijngaard|hete saus|LinkedIn-post',
  'Fase|Tijdperk|Reis|Situatie|Periode')
T('prentenboek', 'Het Kleine|De Brave|Het Boze|De Verdrietige|De Dappere',
  'konijntje|nijlpaard|egeltje|olifant|dino|beertje|muisje|vos|kikker|gansje|eendje|giraf|varkentje|aapje|zeehond|walrus|schildpad|kip|koe|uil|pinguïn|haas|mol|slak|draak|kabouter|dropveter|tractor|kraanwagen|vuilniswagen|tosti|regenwolk',
  'en de Grote Ruzie|Gaat Verhuizen|Wil Niet Slapen|Op Vakantie|Is Boos')
T('Franse wijnchâteau', 'Château|Domaine|Clos|Maison|Cuvée',
  'de la Baguette|du Fromage|Le Croissant|des Escargots|de Pamplemousse|du Brie|de la Grenouille|du Petit Pois|des Moules|du Camembert|de la Crêpe|du Béret|de la Pétanque|du Mime|des Oignons|de la Moutarde|du Pigeon|des Vélos|de la Vache|du Saucisson|de Monsieur Chat|de la Grève|du Lundi|du Parapluie|de la Brioche|du Cornichon|des Champignons|de la Mayonnaise|du Gâteau|des Poireaux|de la Ratatouille|du Tracteur',
  'Grand Cru|Vieilles Vignes|Réserve|Supérieur|Premier Cru')
T('dragqueennaam', 'Miss|Lady|Madame|Tante|Prinses',
  'Kroket|Glitter|Hagelslag|Botox|Bitterbal|Vla|Fondue|Pailletten|Polder|Drama|Lipgloss|Chardonnay|Tompouce|Diva|Stroopwafel|Mascara|Champagne|Zebra|Klomp|Taart|Bubbels|Pruik|Hakken|Poffertje|Disco|Scandaal|Karamel|Parel|Spiegelbal|Advocaat|Tulp|Beha',
  'Deluxe|van Oranje|Supreme|LaRue|Extravaganza')
T('dj-naam', 'DJ|MC|Lil|Big|Dr.',
  'bitterbal|subwoofer|kroket|laser|bassline|regenpak|frikandel|dropje|stroboscoop|bassdrop|vinyl|dijk|polder|glowstick|techno|tosti|windmolen|reverb|hagelslag|kliko|confetti|rookmachine|zweet|oordop|disco|afterparty|tramlijn|beat|fietsbel|hardstyle|ruis|echo',
  'Bass|Beats|Remix|Live|in de Mix')
T('metalband', 'Bloedige|Zwarte|Duistere|Vervloekte|Eeuwige',
  'Doodskist|Bijl|Storm|Schedel|Drakenvuur|Kraai|Vagevuur|Graftombe|Donder|Lijkwade|Wolf|Hel|Rouw|Kettingzaag|Moeras|Ondergang|Kerker|Inktvis|Gier|Bliksem|Vlam|Kruis|Kraken|Pest|IJzer|Vuurzee|Zwaard|Ravijn|Spinnenweb|Gebeente|Tandarts|Kaasschaaf',
  'Verdoemenis|Apocalyps|Ontbinding|Vernietiging|Verderf')
T('volkszanger', 'Hele|Kleine|Zingende|Grote|Ome',
  'Henkie|Johnny|Frans|Dirk|Ria|Kees|Wim|Truus|Arie|Bennie|Marco|Joke|Piet|Gerrit|Toon|Ans|Harry|Willy|Sjaak|Corrie|Jannes|Bertus|Lenie|Ronnie|Gijs|Marga|Freddy|Klaas|Nel|Theo|Bep|Rinus',
  'van de Kermis|uit de Jordaan|en de Smartlappen|Live in Ahoy|& Band')
T('carnavalsvereniging', 'CV De|De Lollige|De Natte|De Zatte|De Dolle',
  'Kwakkels|Mosselen|Zwijnen|Druiloren|Kikkers|Uilen|Klompen|Narren|Kabouters|Zuipers|Pinten|Ganzen|Bokken|Hazen|Pruttelaars|Zotten|Biggen|Kraaien|Klokken|Toeters|Snorren|Vlaaien|Muilen|Worsten|Ezels|Kneuters|Dweilen|Bellen|Hanen|Paters|Bierviltjes|Stoepkrijters',
  'Alaaf|van Oeteldonk|1911|vur Altijd|Op Tilt')
T('schlagerhit', 'Ik Wil|Jij Bent|Laat Me|Kom Op|Zij Was',
  'Mijn Bitterbal|Een Vrijgezel|Mijn Caravan|Het Zonnetje|De Liefde|Op Het Strand|Zo Alleen|Mijn Vlaai|De Polonaise|Een Zoen|Op Vakantie|In De Kroeg|Mijn Schatje|Weer Thuis|De Kermis|Mijn Moeder|Nog Één Rondje|De Maan|Het Feest|Op De Dijk|Te Laat|In Mijn Hart|Je Brommer|Een Biertje|De Tranen|Mallorca|De Bus|Mijn Leven|De Dansvloer|Het Accordeon|Mijn Hondje|De Jukebox',
  '(Remix)|Lalala|Ohohoh|Voor Altijd|Nananana')
T('parfum', 'Eau de|Essence de|Nuit de|Parfum de|Brume de',
  'Kroket|Regen|Polder|Sloot|Natte Hond|Hooiberg|Fietsband|Dropje|Kaas|Stroopwafel|Zuurkool|Haring|Bitterbal|Trein|Turf|Tram|Tulp|Zeewier|Mosterd|Komkommer|Vochtplek|Spruitje|Benzine|Stal|Kerkbank|Zwembad|Bakfiets|Sauna|Oma|Kantine|Frituur|Kliko',
  'Intense|Pour Homme|No. 7|Absolu|Sauvage')
T('kaassoort', 'Oude|Jonge|Belegen|Extra Belegen|Romige',
  'Henk|Truus|Koe|Boer|Molen|Polder|Dijk|Klomp|Kerk|Weide|Sloot|Kelder|Grot|Turf|Hooi|Mosterd|Brandnetel|Komijn|Truffel|Walnoot|Bieslook|Paprika|Knoflook|Fenegriek|Pesto|Drop|Rook|Zee|Klooster|Oma|Dorp|Opa',
  'Kaas|Brokkel|Wiel|Blok|Rasp')
T('Zweeds meubel', 'Kläpp|Snorb|Fjörk|Brüd|Smål',
  'ödla|ärsk|blöpp|snurre|fnysk|gröt|klümp|pöss|vipp|dröm|knörr|stäkk|bläpp|fjäll|snöt|krüm|hylla|rösk|tjärn|flörp|björk|skrot|möss|dänk|glöp|pütt|knäck|tröst|vräk|slösk|plunk|bümm',
  'Boekenkast|Lamp|Kruk|Bank|Kast')
T('verfkleur', 'Zacht|Diep|Mat|Warm|Koel',
  'Kantinegrijs|Slootgroen|Polderbruin|Kroketgoud|Vochtplekbeige|Mayowit|Kerkbankbruin|Regenluchtgrijs|Spruitjesgroen|Tramgeel|Bakfietsblauw|Hagelslagzwart|Vlaroze|Zuurkoolgeel|Haringzilver|Wachtkamergroen|Frituurgoud|Klikogrijs|Dropzwart|Leverworstroze|Stoeptegelgrijs|Bitterbalbruin|Oranjebitter|Tulprood|Dijkgroen|Mosselblauw|Schoonmoederpaars|Theezakjebruin|Turfbruin|Kauwgomroze|Zeemeeuwwit|Koffievlekbruin',
  '(mat)|(hoogglans)|(zijdeglans)|Spijt|Nooit Meer')
T('nagellakkleur', 'Glanzend|Glitter|Neon|Pastel|Metallic',
  'Snackbar|Drama|Ex|Maandag|Roddel|Bingo|Ruzie|Kater|Kermis|Bubbels|Scooter|Brunch|Festival|Kapper|Zonnebank|Spritz|Tompouce|Prosecco|Afterparty|Moederdag|Dansvloer|Selfie|Ghosting|Sms|Schoonmoeder|Glitterbal|Uitverkoop|Sauna|Discobal|Cocktail|Barbecue|Karaoke',
  'Roze|Rood|Goud|Paars|Koraal')
T('geurkaars', 'Gezellige|Knusse|Zachte|Warme|Rustige',
  'Oma’s Zolder|Natte Hond|Kroket|Kerstboom|Sauna|Bakkerij|Treincoupé|Kantine|Sportschool|Kapsalon|Regenjas|Zwembad|Kelder|Boekwinkel|Fietsenstalling|Dierenwinkel|Bouwmarkt|Kringloop|Stal|Frituur|Benzinepomp|Tandarts|Kerk|Brandweer|Bibliotheek|Pannenkoekhuis|Wasserette|Snoepwinkel|Turfmoeras|Sloot|Kermis|Ex',
  'Herfst|Avond|Momentje|Sfeer|Spijt')
T('gebakje', 'Mini|Dubbele|Gevulde|Krokante|Royale',
  'tompouce|bossche bol|appelflap|moorkop|slagroomsoes|eclair|kersenvlaai|krakeling|bokkenpoot|spritsje|gevulde koek|kokosmakroon|kaneelbol|saucijzenbroodje|oliebol|appelbeignet|krentenbol|boterkoek|cupcake|donut|croissant|brownie|wafel|kwarktaart|schuimpje|zandkoekje|poffertje|kruidnoot|speculaasje|duivekater|rumbol|amandelbroodje',
  'Deluxe|met Slagroom|Speciaal|van Oma|XL')
T('ontbijtgranen', 'Krokante|Choco|Honing|Super|Mega',
  'Kabouters|Pops|Loops|Crunch|Flakes|Kussentjes|Rondjes|Sterretjes|Monsters|Planeten|Raketten|Wolkjes|Bommetjes|Steentjes|Puffs|Krullen|Dinosaurussen|Ballen|Schelpjes|Kokertjes|Vlokken|Muesli|Knotsen|Spiraaltjes|Bonken|Brokken|Spikkels|Pijltjes|Ringen|Cijfers|Letters|Hartjes',
  'met Suiker|Extra Suiker|Zonder Smaak|Nu Met Vezels|& Melk')
T('discotheek', 'Club|Disco|Dancing|Bar|Danspaleis',
  'Neon|Spiegelbal|Kelder|Bunker|Lasershow|Zweet|Afterparty|Stroboscoop|Kater|Wodka|Rookmachine|Moonwalk|Glitter|Bubbels|Karaoke|Ochtendgloren|Sterrenstof|Galaxy|Flamingo|Cobra|Panter|Zebra|Kristal|Fluweel|Tropicana|Miami|Ibiza|Vegas|Tornado|Vortex|Eclips|Satelliet',
  'Deluxe|2000|Nightlife|& Lounge|XL')
T('kapperszaak', 'Kapsalon|Hair|Studio|Coiffure|Salon',
  'Haarmonie|Knipoog|Krul & Zo|Kop Op|Hairlemmer|Knip Knap|Haarlekijn|Föhn & Zo|Pluk|Lokken|Kuif|Haarspeldbocht|Hairport|Schaar & Zo|Kortweg|Hair We Go|Knipperlicht|Kapsones|Hairbarium|Kruin|Coupe Soleil|Lange Lokken|Kale Kees|Shampoodle|Hairspray|Krullenbol|Toupetje|Pony Express|Haarlijn|Tondeuse|Kapjes|Wilde Haren',
  '& Zo|by Sandra|Unisex|& Nagels|Express')
T('viskraam', 'Vishandel|Viskraam|Visboer|Vispaleis|Viskar',
  'Kibbeling|Haring|Makreel|Paling|Lekkerbek|Garnaal|Mossel|Kreeft|Zalm|Schol|Bokking|Ansjovis|Tong|Sardien|Kabeljauw|Inktvis|Rolmops|Zeewier|Oester|Krab|Tonijn|Spiering|Wijting|Bot|Zeeduivel|Snoek|Karper|Baars|Poon|Rog|Wulk|Zeekat',
  '& Zn.|aan Zee|op Wielen|Express|de Snelle')
T('camping', 'Camping|Vakantiepark|Boerencamping|Kampeerterrein|Glamping',
  'De Natte Tent|Het Muggenbos|De Zandbak|Het Modderveld|De Brakke Sloot|Het Wespennest|Het Lekke Luchtbed|Het Toiletgebouw|De Kampvuurkuil|De Gezellige Greppel|Het Zure Weitje|De Waslijn|Het Hoekje|Zonnedauw|De Kabouterhoek|Het Paddenstoelenbos|De Regenboog|Het Vossenhol|De Koeienvlaai|Het Windgat|De Kampwinkel|De Scheerlijn|Het Zwembadje|De Speeltuin|De Caravanstalling|Het Rietveld|De Slagboom|De Vlonder|Het Grasveld|De Barbecue|De Haringpen|Het Tentstokje',
  '(geen wifi)|aan het Meer|★|★★|in de Regen')
T('pretparkattractie', 'De|Super|Wilde|Gekke|Duizelige',
  'Draaimolen|Achtbaan|Botsauto|Zweefmolen|Spookhuis|Wildwaterbaan|Valtoren|Schommelschip|Theekopjes|Reuzenrad|Doolhof|Spiegelpaleis|Kabelbaan|Boomstam|Raket|Spin|Octopus|Tornado|Vrije Val|Looping|Mijntrein|Draak|Waterglijbaan|Trampoline|Kermisbeer|Lachspiegel|Bobslee|Paddenstoel|Zwiep|Kotsbaan|Rollercoaster|Glijbaan',
  'Express|XL|van de Dood|Junior|Extreme')
T('renpaard', 'Snelle|Dappere|Gouden|Wilde|Lieve',
  'Bliksem|Tornado|Kroket|Hooiberg|Dinsdag|Belastingaangifte|Wervelwind|Spruitje|Komeet|Zondagsrust|Hypotheek|Fluweel|Donder|Regenjas|Vlam|Stroopwafel|Zeebries|Paardenbloem|Kaasschaaf|Vergadering|Middagdutje|Storm|Meteoor|Wolk|Galop|Tegenwind|Raket|Rookworst|Dropje|Haring|Thermoskan|Pindakaas',
  'Express|de Tweede|van Stal|Junior|Glorie')
T('influencer', 'Team|Lifestyle|Echte|Fit|Real',
  'Bitterbal|Vibes|Glow|Detox|Matcha|Avocado|Mindset|Hustle|Smoothie|Selfcare|Boho|Glitter|Yoga|Festival|Brunch|Proteïne|Wellness|Spritz|Lash|Sunset|Sushi|Barista|Goals|Hashtag|Filter|Unboxing|Collab|Merch|Ringlamp|Haul|Morning Routine|Clean Eating',
  'Queen|Life|Vlogs|Official|met Kortingscode')
T('podcast', 'De|Echte|Kleine|Late|Eerlijke',
  'Koffiepraat|Kantinegesprekken|Fietsgesprekken|Zolderpraat|Borrelpraat|Roddels|Wachtkamer|Keukentafel|Kroegpraat|Stoepkrijt|Sloot|Treinpraat|Douchegedachten|Dijkgesprekken|Lasagne|Kampvuur|Hangplek|Brainfarts|Midlife|Schuurgesprekken|Kater|Truecrime|Boomer|Dinsdag|Zijspoor|Ruis|Mopperhoek|Huiskamer|Wasmachine|Bijzaak|Achterbank|Ochtendhumeur',
  'Podcast|Pod|Sessies|met Henk|Afl. 412')
T('Scandinavische misdaadserie', 'De|Het|Donkere|Koude|Stille',
  'Fjord|Sneeuw|Mist|IJs|Moeras|Eiland|Vuurtoren|Veerboot|Bos|Wolf|Vissersdorp|Hut|Brug|Haven|Sauna|Kerk|Mijn|Gletsjer|Zwijgen|Nacht|Rendier|Kraai|Spoor|Meer|Storm|Winter|Schaduw|Ravijn|Elanden|Lijkwade|Noorderlicht|Haring',
  '(seizoen 4)|— Deel 2|Moorden|Geheimen|van Sven')
T('soapserie', 'Goede|Slechte|Verboden|Gebroken|Geheime',
  'Liefde|Tijden|Harten|Leugens|Vrienden|Buren|Dromen|Zaken|Kussen|Tranen|Wraak|Erfenis|Families|Zonden|Dagen|Nachten|Beloftes|Geheimen|Ruzies|Affaires|Tweelingen|Echtscheidingen|Bruiloften|Ziekenhuizen|Ontvoeringen|Comapatiënten|Huwelijken|Kantoortuinen|Rivalen|Schoonmoeders|Verdachten|Ontmaskeringen',
  'in de Polder|Aflevering 8000|& Geheimen|aan Zee|(herhaling)')
T('kookprogramma', 'Koken met|Bakken met|Smullen met|Frituren met|Stoven met',
  'Henk|Oma|de Buurman|een Gans|Truus|je Ex|de Burgemeester|een Robot|de Pastoor|een Spook|Opa|Johnny|een Kabouter|de Tandarts|een Piraat|de Postbode|een Influencer|Ria|de Juf|een Wasbeer|de Loodgieter|Kees|een Zeemeeuw|de Bakker|Tante Bep|een Koe|de Kapper|een Tovenaar|de Schoonmoeder|Sjaak|een Dinosaurus|de Belastingdienst',
  'in de Keuken|op Zondag|Live|en Vrienden|op de Camping')
T('cryptomunt', 'Mega|Moon|Safe|Baby|Turbo',
  'Kroket|Frikandel|Haring|Klomp|Tulp|Stroop|Dijk|Polder|Gans|Kaas|Molen|Drop|Fiets|Vla|Pinda|Hagel|Bitterbal|Zeemeeuw|Kabouter|Duif|Snack|Spruit|Mossel|Wafel|Poffer|Hutspot|Pannenkoek|Oliebol|Rookworst|Bakfiets|Kliko|Zuurkool',
  'Coin|Token|Inu|Chain|Cash')
T('AI-model', 'Mega|Turbo|Deep|Neural|Open',
  'Kroket|Kabouter|Capybara|Gans|Molen|Haring|Tulp|Zeehond|Polder|Wasbeer|Egel|Klomp|Dijk|Bever|Kikker|Duif|Pinguïn|Otter|Lama|Uil|Mol|Spreeuw|Reiger|Fret|Alpaca|Hamster|Mus|Das|Ree|Zeemeeuw|Ekster|Kraai',
  '7B|Turbo|Mini|Instruct|Pro Max')
T('app', 'Snel|Slim|Mijn|Easy|Hey',
  'Kroket|Parkeer|Afval|Bingo|Buren|Fiets|Hond|Plant|Vla|Regen|Afspraak|Klusser|Kliko|Ruzie|Date|Was|Boodschap|Bonnetje|Stem|Mopper|Snack|Wekker|Stap|Slaap|Water|Spaar|Klaag|Roddel|Wijk|Treinvertraging|Taart|Tosti',
  'App|ly|r|Go|Plus')
T('wifi-netwerk', 'FBI|Niet|Gratis|Geheim|Buurman',
  'Busje|Jouw Wifi|Wifi|Kroket|Virus|Router|Netwerk|Hotspot|Bunker|Zolder|Kelder|Schuur|Kamer|Signaal|Verbinding|Antenne|Vla|Hangplek|Dropje|Kabouter|Muis|Toren|Kanaal|Wolk|Zender|Satelliet|Bitterbal|Fietsenhok|Tuinhuis|Caravan|Kliko|Spookhuis',
  '5G|Gast|_2.4GHz|Hacked|Nee')
T('ruimteschip', 'USS|De|Ruimteschip|Sterrenschip|Kruiser',
  'Kroket|Komeet|Nebula|Hagelslag|Pulsar|Orion|Polder|Stroopwafel|Galaxy|Meteoor|Supernova|Zwart Gat|Tulp|Kosmos|Eclips|Nova|Quasar|Andromeda|Satelliet|Raket|Planeet|Asteroïde|Maanlander|Sterrenstof|Lichtjaar|Zwaartekracht|Meteorenregen|Haring|Ruimtepuin|Bitterbal|Melkweg|Klomp',
  'I|II|Prime|Infinity|X')
T('planeet', 'Planeet|Exoplaneet|Dwergplaneet|Maan|Ster',
  'Kroket|Zorg|Bliep|Xylor|Gnarp|Zoeb|Flurb|Kwak|Plonk|Zarg|Vleb|Murk|Glorp|Snerp|Kwab|Drol|Zoink|Blub|Frik|Pruttel|Zwiep|Knor|Brabbel|Kwek|Slurp|Floep|Klodder|Tjilp|Bonk|Gonzo|Wiebel|Dribbel',
  'Prime|IV|B|-9|Minor')
T('drakennaam', 'Grote|Oude|Vurige|Gouden|Zwarte',
  'Vlam|Schubbe|Asbak|Kroket|Klauw|Gloed|Rook|Zwavel|Vulkaan|Donder|Sintel|Vleugel|Tand|Staart|Schat|Grot|Smaragd|Robijn|Hagel|Storm|Lava|Kraak|Bonk|Brand|Vonk|Gebrul|Kolen|Barbecue|Gril|Fikkie|Steenkool|Gasfornuis',
  'de Verschroeier|Vuurbek|de Hongerige|Asadem|Jr.')
T('elfennaam', 'Aël|Lor|Ely|Thal|Fae',
  'Maanblad|Dauwdruppel|Sterlicht|Bloesemveer|Mosvoet|Windfluister|Beekzang|Varenhart|Zilverveer|Wilgentak|Parelmoer|Nevelzang|Vlinderhart|Klavertje|Lelieblad|Berkenbast|Rozenknop|Regenlied|Sneeuwvlok|Vonkenoog|Glansvleugel|Hazelnoot|Libellevleugel|Lavendel|Ochtendbries|Kristalbeek|Kersenbloesem|Paddenstoel|Herfstblad|Eikelhoed|Spinragdraad|Zonnestraal',
  'van het Woud|van de Beek|uit de Heuvels|der Sterren|van Zwolle')
T('riddernaam', 'Heer|Sir|Ridder|Jonkheer|Baron',
  'Kroket|Dapper|Roest|Harnas|Lans|Schild|Zwaard|Toernooi|Draak|Burcht|Galop|Vizier|Helm|Banier|Kantelen|Ophaalbrug|Slotgracht|Paardenstaart|Maliënkolder|Strijdbijl|Knots|Kruistocht|Dijk|Polder|Haring|Bitterbal|Stoeptegel|Fietspomp|Klomp|Kaasschaaf|Regenjas|Thermoskan',
  'de Dappere|de Roestige|zonder Paard|van het Hoekje|de Onverschrokkene')
T('sekte', 'Kerk van|Sekte van|Orde van|Broeders van|Volgers van',
  'de Heilige Kroket|het Eeuwige Dutje|de Laatste Bitterbal|de Gouden Klomp|de Natte Sok|het Grote Niets|de Zingende Gans|de Hemelse Vla|het Derde Oog|de Kosmische Haring|het Verloren Wachtwoord|de Heilige Kliko|de Onzichtbare Fiets|de Zevende Dinsdag|het Ruisende Riet|de Witte Wasbeer|de Glimmende Molen|het Diepe Moeras|de Kristallen Kaas|de Verboden Tosti|het Oude Stopcontact|de Dansende Tulp|de Gebroken Thermoskan|de Sluimerende Polder|de Gloeiende Dijk|het Heilige Spruitje|de Fluisterende Duif|de Laatste Trein|het Gouden Bonnetje|de Hongerige Meeuw|het Eeuwige Rondje|de Stille Kabouter',
  '(Opgericht 1987)|en Zonen|Afdeling Zwolle|Reunited|(Geen Ontsnapping)')
T('complottheorie', 'Wist je dat|Feit:|Bewezen:|Ogen open:|Mijn neef zegt:',
  'duiven|meeuwen|windmolens|kabouters|ganzen|tulpen|stroopwafels|rotondes|zebrapaden|fietsen|bitterballen|wasberen|grachten|klompen|treinen|zeehonden|koeien|kraaien|dijken|molens|reigers|parkeermeters|tuinkabouters|frikandellen|eenden|stoeptegels|regenwolken|kroketten|egels|lantaarnpalen|bakfietsen|haringen',
  'niet echt zijn|drones zijn|ons afluisteren|betaald worden|Belgisch zijn')
T('geheim genootschap', 'Orde van de|Loge van de|Gilde van de|Kring van de|Bond van de',
  'Gouden Kroket|Zwarte Klomp|Stille Haring|Geheime Vla|Verborgen Molen|Laatste Tulp|Zilveren Thermoskan|Fluisterende Dijk|Schaduwduif|Gemaskerde Gans|Ondergrondse Polder|Duistere Fiets|Eeuwige Sudoku|Verboden Bitterbal|Vergeten Stoeptegel|Nachtelijke Kliko|Natte Sok|Ruisende Rietkraag|Gloeiende Lantaarn|Vierde Dinsdag|Gekroonde Wasbeer|Rode Dropveter|Blinde Mol|Gebroken Kaasschaaf|Twaalfde Tafel|Slapende Kabouter|Gouden Bonnetje|Mysterieuze Mossel|Laatste Trein|Zwijgende Meeuw|Oude Rookworst|Witte Pantoffel',
  '(Sinds 1642)|Afdeling Noord|en Aanverwanten|— Zeg Het Niemand|Eerste Klas')
T('politieke partij', 'Partij voor|Beweging voor|Verbond voor|Unie voor|Alliantie voor',
  'de Kroket|Gratis Parkeren|Meer Bitterballen|de Fiets|Minder Maandagen|de Dijk|Langere Weekenden|Oma|de Meeuw|het Middagdutje|Gratis Wifi|de Polder|de Tosti|Warmere Zomers|de Hangjeugd|Eerlijke Friet|de Gewone Man|de Kliko|Meer Vla|Snellere Treinen|de Tuinkabouter|Gratis Koffie|de Zure Regen|Lagere Huren|de Stamppot|Minder Regen|de Kabouter|Betere Kroketten|het Volkstuintje|Korte Vergaderingen|de Wasbeer|Rust en Ruimte',
  '(PvdK)|Nu!|Vooruit|2.0|& Gezelligheid')
T('vinexstraat', 'Laan van de|Hof van de|Pad van de|Erf van de|Singel van de',
  'Ganzenbloem|Dotterbloem|Klaproos|Pinksterbloem|Sleutelbloem|Korenbloem|Zonnedauw|Boterbloem|Waterlelie|Klokjesbloem|Lavendel|Margriet|Duizendschoon|Akelei|Vergeet-mij-niet|Rozenbottel|Kamperfoelie|Wilgenroosje|Fluitekruid|Ereprijs|Paardenbloem|Brandnetel|Distel|Weegbree|Klaverzuring|Speenkruid|Herderstasje|Muurpeper|Zevenblad|Leeuwenbek|Vingerhoedskruid|Ooievaarsbek',
  '1|12a|37|4-hoog|101')
T('kerstfilm', 'Een|Kerst met|De Laatste|Stille|Witte',
  'Kroket|Rendier|Kerstman|Sneeuwpop|Oliebol|Elf|Gourmetstel|Kerstboom|Schoonmoeder|Engel|Slee|Kerstpakket|Hulst|Sneeuwvlok|Kerststal|Piek|Kaars|Tulband|Kerstkrans|Maretak|Arreslee|Kerstmarkt|Glühwein|Kerstdiner|Kersttrui|Sneeuwbal|Kerstlied|Zuurkool|IJsbaan|Advocaat|Rollade|Peperkoek',
  'in de Polder|op Kerstavond|aan Zee|— Een Kerstwonder|II')
T('oliebollenkraam', 'De|Oliebollenkraam|Gebakkraam|Kraam|Bakkerij',
  'Gouden Bol|Krentenbol|Poedersuiker|Appelflap|Vette Hap|Warme Bol|Oude Ketel|Frituurpan|Krakeling|Beignet|Bollenboer|Zoete Inval|Suikerwolk|Smulpaap|Lekkerbek|Vette Jan|Bolle Bep|Hete Hans|Dikke Dirk|Ouwe Gerrit|Zoete Zus|Kokende Kees|Gulle Gijs|Bolle Wangen|Suikerspin|Deegbal|Feestkraam|Bolletjes|Oudjaar|Knapperige Korst|Ronde Ruud|Spetterpan',
  '& Zn.|sinds 1953|aan de Markt|op Wielen|Hollands Glorie')
T('koeiennaam', 'Mevrouw|Tante|Ouwe|Grote|Lieve',
  'Bertha|Klaartje|Mientje|Geesje|Dikkie|Bontje|Melkje|Rosa|Klara|Grietje|Hooi|Vlaai|Klontje|Botertje|Room|Weide|Gras|Klaver|Madelief|Boterbloem|Zuivel|Kwark|Hanna|Fien|Trui|Saar|Lotje|Joke|Wieke|Anneke|Moeke|Stientje',
  'van de Wei|Boe|Uier|de Melkmachine|van Boer Henk')
T('kippennaam', 'Kleine|Dikke|Tante|Ouwe|Lieve',
  'Tok|Kakel|Pikkie|Ei|Veer|Kuiken|Snavel|Graan|Mais|Kruimel|Zus|Fien|Hennie|Pip|Klokje|Bonte|Pluisje|Spikkel|Nugget|Kroket|Haan|Kip|Scharrel|Krabbel|Gakkie|Wobbel|Toet|Dottie|Pikkel|Hanna|Gertje|Kakelien',
  'Tokkel|van het Hok|de Leghen|Ei-ei|Scharrelaar')
T('caviaanaam', 'Meneer|Kleine|Dikke|Prins|Mevrouw',
  'Piep|Knor|Wortel|Komkommer|Hooi|Paprika|Pluis|Knuffel|Blokje|Peertje|Bolletje|Pinda|Snuffel|Biscuit|Spruitje|Kruimel|Popcorn|Brokje|Koekje|Muffin|Pompoen|Radijs|Sla|Andijvie|Boontje|Tomaat|Kokosnoot|Macaron|Mochi|Sushi|Dumpling|Hamster',
  'de Piepert|Bolwangetje|Knorrie|Wiebelbips|Hooibaal')
T('goudvisnaam', 'Kapitein|Meneer|Kleine|Admiraal|Dikke',
  'Bubbel|Vin|Goud|Schub|Bloep|Plons|Bel|Glimmer|Zwem|Kieuw|Spetter|Wier|Kiezel|Glans|Ruis|Golf|Druppel|Parel|Sprot|Vlok|Plas|Kom|Kraantje|Koraal|Lis|Rimpel|Schelp|Duik|Snoet|Pluim|Bloeb|Flapper',
  'de Derde|Junior|II|van de Kom|de Onsterfelijke')
T('robotstofzuiger', 'Meneer|Kleine|Mevrouw|Robo|Commandant',
  'Kruimel|Stof|Zuig|Piep|Botsbot|Rondje|Plint|Pluis|Bezem|Dweil|Wielen|Ronddraai|Zoem|Klem|Vastloper|Snoer|Hoekje|Bank|Kattenhaar|Muis|Puck|Draaikont|Schroef|Sensor|Accu|Dock|Wiebel|Zigzag|Brom|Snuffel|Schoonmaker|Trap',
  '3000|de Botser|Turbo|de Vastgelopene|Ultra')
T('zuurdesemstarter', 'Kleine|Ouwe|Bubbelende|Hongerige|Brave',
  'Bubbel|Henk|Gist|Deeg|Bloem|Rogge|Spelt|Gerrit|Klodder|Pot|Zuurtje|Gisting|Bel|Roer|Brood|Kruim|Korst|Desem|Melk|Bep|Pruttel|Gorgel|Klont|Stinkie|Bruisje|Zompie|Plop|Burp|Kees|Gluton|Rijs|Knede',
  'Jr.|de Levende|de Onsterfelijke|II|de Gistende')
T('maffiabaas', 'Don|Grote|Ome|IJzeren|Dikke',
  'Kroket|Frikandel|Gerrit|Rookworst|Haring|Henk|Bitterbal|Klomp|Kaas|Stroopwafel|Dropje|Vla|Sjaak|Kibbeling|Hutspot|Pindakaas|Spruit|Tosti|Zuurkool|Mossel|Poffertje|Bakfiets|Tulp|Kliko|Fietspomp|Hagelslag|Pannenkoek|Thermoskan|Dakgoot|Duif|Gans|Wasbeer',
  'de Vis|Twee Vingers|van de Haven|Gladjanus|de Stille')
T('yogastudio', 'Studio|Yoga|Zen|Flow|Soul',
  'Lotus|Adem|Rust|Balans|Prana|Chakra|Mantra|Kaars|Wolk|Stilte|Kern|Maan|Zon|Boom|Kat|Koe|Hond Omlaag|Krijger|Kraai|Duif|Brug|Berg|Golf|Beek|Thee|Kombucha|Matcha|Kussen|Mat|Gong|Wierook|Ohm',
  'Space|& Spirit|Collective|Lab|Amersfoort')
T('escaperoom', 'Ontsnap uit|De Zaak van|Het Raadsel van|Vlucht uit|Gevangen in',
  'de Kelder|het Spookhuis|de Belastingdienst|de Vergadering|het Woonwarenhuis|de Kantoortuin|de Tandarts|de Kringloop|de Schoonmoeder|de Sauna|het Gemeentehuis|de Snackbar|het Zwembad|de Bouwmarkt|de Wachtkamer|de Treinvertraging|het Kampeerterrein|de Kerk|de Zolder|het Fietsenhok|de Kerstmarkt|de Groepsapp|het Pannenkoekhuis|de Bibliotheek|het Verjaardagsfeest|de Sportkantine|de Supermarkt|de Kapper|het Doolhof|de Wasserette|de Kermis|de Vinexwijk',
  '(60 min)|— Expert|Junior|Horror Editie|(Niemand Ontsnapt)')
T('Hagenees', 'Ome|Tante|Lekkere|Ouwe|Kleine',
  'Sjaak|Kees|Henkie|Ria|Joop|Bep|Truus|Gerrit|Ab|Mien|Dirk|Nel|Wim|Hennie|Kobus|Riet|Fred|Toos|Piet|Cor|Jopie|Leen|Annie|Arie|Thea|Rinus|Greet|Hans|Ger|Lenie|Bertus|Sientje',
  'van de Markt|uit Sjeveningen|uit de Schilderswèk|uit Loosduine|van de Laan')
SETS_NL = SETS


def slug(t): return re.sub(r'[^a-z0-9]+', '-', unicodedata.normalize('NFKD', t).encode('ascii', 'ignore').decode().lower()).strip('-')

def build(sets, name):
    bad, seen = [], set()
    for s in sets:
        rows = s['w'] if 'tpl' in s else [s['month'], s['day'], s['letter']]
        want = TEMPLATES[s['tpl']] if 'tpl' in s else (5, 32, 5)
        n = tuple(len(r) for r in rows)
        if n != want: bad.append(f"{s['topic']}: {n}, want {want}")
        for r in rows:
            dupes = {w for w in r if r.count(w) > 1}
            if dupes: bad.append(f"{s['topic']}: repeated words {sorted(dupes)}")
        if any(not w for r in rows for w in r): bad.append(f"{s['topic']}: empty word")
        s['id'] = slug(s['topic'])
        if s['id'] in seen: bad.append(f"duplicate topic {s['id']}")
        seen.add(s['id'])
    if bad:
        print(name + ':\n' + '\n'.join(bad)); sys.exit(1)
    out = Path(__file__).with_name(name)
    keys = lambda s: ('id', 'topic', 'tpl', 'w') if 'tpl' in s else ('id', 'topic', 'month', 'day', 'letter')
    out.write_text(json.dumps([{k: s[k] for k in keys(s)} for s in sets], ensure_ascii=False, separators=(',', ':')))
    print(f'{len(sets)} topics -> {out.name} ({out.stat().st_size // 1024} KB)')

build(SETS_EN, 'sets.json')
build(SETS_NL, 'sets-nl.json')
