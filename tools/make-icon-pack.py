#!/usr/bin/env python3
"""Builds data/icons from a local checkout of Google's Noto Emoji (2D/svg).

Usage: tools/make-icon-pack.py /path/to/noto-emoji

Writes one <name>.svg per icon plus categories.txt (category<TAB>name) that
the icon picker uses to group the icons.
"""
import os, shutil, sys

NOTO = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/googlefonts/noto-emoji'
SRC = os.path.join(NOTO, '2D', 'svg')
DST = os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', 'data', 'icons')

# Names of the icons shipped in 1.2.x. Their file names must never change,
# because groups remember the icon they were given by its path.
OLD = {
'1f4c1':'folder','1f4c2':'open-folder','1f5c2':'index-dividers','1f4c4':'document','1f4cb':'clipboard',
'1f4d1':'bookmark-tabs','1f4da':'books','1f4d6':'open-book','1f4d3':'notebook','1f4dd':'memo',
'1f4c5':'calendar','1f4ca':'bar-chart','1f4c8':'chart-rising','1f4ce':'paperclip','1f4cc':'pushpin',
'1f5c3':'file-box','1f4f7':'camera','1f4f8':'camera-flash','1f3a5':'movie-camera','1f39e':'film-frames',
'1f5bc':'framed-picture','1f3a8':'palette','1f58c':'paintbrush','1f3ac':'clapperboard','1f4fa':'television',
'1f4f9':'video-camera','1f3b5':'music-note','1f3a7':'headphones','1f3a4':'microphone','1f3b8':'guitar',
'1f3b9':'piano','1f4bf':'disc','1f3ae':'game-controller','1f3b2':'dice','1f3af':'bullseye',
'1f9e9':'puzzle-piece','265f':'chess-pawn','1f3c6':'trophy','1f47e':'space-invader','1f4bb':'laptop',
'1f5a5':'desktop-computer','2328':'keyboard','1f5a8':'printer','1f4be':'floppy-disk','1f4f1':'mobile-phone',
'1f4e7':'email','1f4e6':'package','1f4ac':'speech-bubble','1f4bc':'briefcase','1f4b0':'money-bag',
'1f4b3':'credit-card','1f9fe':'receipt','2699':'gear','1f527':'wrench','1f528':'hammer','1f9f0':'toolbox',
'1f50d':'magnifier','1f512':'lock','1f511':'key','1f4a1':'light-bulb','1f50b':'battery','1f4e1':'satellite-dish',
'1f310':'globe','1f517':'link','1f3e0':'house','1f3e2':'office-building','1f3eb':'school','1f6d2':'shopping-cart',
'1f374':'fork-and-knife','2615':'coffee','1f355':'pizza','1f34e':'apple','1f382':'birthday-cake','1f381':'gift',
'2764':'red-heart','2b50':'star','1f525':'fire','2708':'airplane','1f697':'car','1f684':'train','1f6b2':'bicycle',
'1f680':'rocket','1f5fa':'world-map','1f9ed':'compass','1f3d6':'beach','1f3d4':'mountain','1f9f3':'luggage',
'1f333':'tree','1f33b':'sunflower','1f338':'cherry-blossom','1f431':'cat','1f436':'dog','2600':'sun',
'1f319':'moon','1f308':'rainbow','26bd':'soccer-ball','1f393':'graduation-cap','1f52d':'telescope',
'1f451':'crown','1f48e':'gem',
}
# 100 listed above minus a few that live here under the same names are fine.

CATS = []   # (title, [(hex, name or None)])
def cat(title, text):
    items = []
    for line in text.strip().splitlines():
        for tok in line.split(','):
            tok = tok.strip()
            if not tok:
                continue
            parts = tok.split(None, 1)
            items.append((parts[0], parts[1].strip() if len(parts) > 1 else None))
    CATS.append((title, items))

cat('Files and Folders', """
1f4c1, 1f4c2, 1f5c2, 1f5c3, 1f5c4 file-cabinet, 1f4c4, 1f4c3 page-curl, 1f4cb, 1f4d1, 1f4c7 card-index,
1f4e6, 1f5d1 wastebasket, 1f4ce, 1f587 linked-paperclips, 1f4cc, 1f4cd round-pushpin, 1f516 bookmark,
1f3f7 label, 1f4db name-badge, 1f5dc compression, 1f4be, 1f4bf, 1f4c0 dvd, 1f4bd minidisc, 1f9fa basket
""")
cat('Office and Writing', """
1f4dd, 1f4d3, 1f4d2 ledger, 1f4d4 decorated-notebook, 1f5d2 spiral-notepad, 1f4c5, 1f4c6 tear-off-calendar,
1f5d3 spiral-calendar, 1f4ca, 1f4c8, 1f4c9 chart-falling, 1f4cf ruler, 1f4d0 triangle-ruler,
2702 scissors, 1f58a pen, 1f58b fountain-pen, 270f pencil, 2712 pen-nib, 1f4dc scroll, 1f4f0 newspaper,
1f5de rolled-newspaper, 1f4bc, 1f4e0 fax-machine, 1f5a8, 1f9ee abacus, 1f9fe, 1faaa id-card, 1f4ba? seat
""".replace(', 1f4ba? seat', ''))
cat('Business and Money', """
1f4b0, 1f4b3, 1f4b5 dollar-banknote, 1f4b6 euro-banknote, 1f4b7 pound-banknote, 1f4b4 yen-banknote,
1f4b8 money-with-wings, 1f4b1 currency-exchange, 1f4b2 dollar-sign, 1fa99 coin, 1f4b9 yen-chart,
1f3e6 bank, 1f3e7 cash-machine, 1f3e2, 1f3ed factory, 1f3ec department-store, 1f6cd shopping-bags,
1f6d2, 2696 scales, 1f91d handshake, 1f4af hundred-points
""")
cat('Communication and Internet', """
1f4e7, 1f4e8 incoming-mail, 1f4e9 mail-with-arrow, 2709 envelope, 1f48c love-letter, 1f4e4 outbox,
1f4eb mailbox, 1f4ec open-mailbox, 1f4ee postbox, 1f4ac, 1f4ad thought-bubble, 1f5e8 speech-bubble-left,
1f5ef anger-bubble, 1f4de phone-receiver, 260e telephone, 1f4df pager, 1f4f1, 1f4f2 phone-with-arrow,
1f4f6 signal-bars, 1f4e1, 1f6f0 satellite, 1f310, 1f517, 1f514 bell, 1f515 bell-off, 1f4e3 megaphone,
1f4e2 loudspeaker, 1f4ef postal-horn, 1f6dc wireless, 1f5e3 speaking-head
""")
cat('Computers and Devices', """
1f4bb, 1f5a5, 2328, 1f5b1 computer-mouse, 1f5b2 trackball, 231a watch, 1f50b, 1faab low-battery,
1f50c plug, 1f4a1, 1f526 flashlight, 1f4fa, 1f4fb radio, 1f4fc videocassette, 23cf eject
""")
cat('Software and System', """
2699, 1f527, 1f528, 1f6e0 hammer-and-wrench, 1f9f0, 1f529 nut-and-bolt, 1fa9b screwdriver, 1fa9a saw,
2692 hammer-and-pick, 26cf pick, 1f9f2 magnet, 1f50d, 1f50e magnifier-right, 1f512, 1f513 unlocked,
1f511, 1f5dd old-key, 1f510 locked-with-key, 1f50f lock-with-pen, 1f6e1 shield, 26a0 warning,
26d4 no-entry, 1f6ab prohibited, 2705 green-check, 2714 check-mark, 274c cross-mark, 2139 information,
2753 question-mark, 2757 exclamation-mark, 1f504 refresh, 1f503 reload, 1f501 repeat, 1f500 shuffle,
21a9 undo, 21aa redo, 1f39b control-knobs, 1f39a level-slider, 1f518 radio-button, 1f532 black-button,
1f533 white-button, 2795 plus, 2796 minus, 2716 multiply, 2797 divide
""")
cat('Programming and Data', """
1f41b bug, 1f916 robot, 1f9e0 brain, 1f520 capital-letters, 1f521 small-letters, 1f524 letters,
1f522 numbers, 1f523 symbols, 27b0 curly-loop, 27bf double-loop, 1f300 cyclone, 267e infinity,
267b recycling, 1f578 spider-web, 1f577 spider, 23f1 stopwatch, 23f2 timer, 23f0 alarm-clock, 231b hourglass,
23f3 sand-timer, 1f4a0 diamond-dot, 1f6dc? x
""".replace(', 1f6dc? x', ''))
cat('Photo and Editing', """
1f4f7, 1f4f8, 1f5bc, 1f3a8, 1f58c, 1f58d crayon, 2728 sparkles, 1f4ab dizzy-star, 1f308, 1f305 sunrise,
1f304 sunrise-mountains, 1f307 sunset, 1f303 night-with-stars, 1f30c milky-way, 1f309 bridge-at-night,
1f306 city-dusk, 1f52e crystal-ball, 1f453 eyeglasses, 1f576 sunglasses, 1f441 eye, 1f440 eyes,
1faa9 mirror-ball, 1fa9e mirror, 1f9ff nazar-charm, 1f4a5 collision, 1f4a6 splash
""".replace(', 1f9ff nazar-charm', ''))
cat('Video and Film', """
1f3a5, 1f4f9, 1f3ac, 1f39e, 1f4fd film-projector, 1f3a6 cinema, 1f37f popcorn, 1f39f admission-tickets,
1f3ab ticket, 25b6 play, 23f8 pause, 23f9 stop, 23fa record, 23e9 fast-forward, 23ea rewind,
23ed next-track, 23ee previous-track, 23ef play-pause, 1f3ad theatre-masks
""")
cat('Music and Audio', """
1f3b5, 1f3b6 music-notes, 1f3bc music-score, 1f3a7, 1f3a4, 1f399 studio-microphone, 1f3b8, 1f3b9,
1f3b7 saxophone, 1f3ba trumpet, 1f3bb violin, 1f941 drum, 1fa98 long-drum, 1fa95 banjo, 1fa97 accordion,
1fa88 flute, 1fa87 maracas, 1f508 speaker, 1f509 speaker-low, 1f50a speaker-loud, 1f507 speaker-muted
""")
cat('Games and Fun', """
1f3ae, 1f579 joystick, 1f3b2, 1f3af, 1f9e9, 265f, 1f0cf joker, 1f004 mahjong-tile, 1f3b4 flower-cards,
2660 spades, 2665 hearts-suit, 2666 diamonds, 2663 clubs, 1f3b0 slot-machine, 1f3b1 billiards, 1f3b3 bowling,
1f47e, 1f3c6, 1f947 gold-medal, 1f948 silver-medal, 1f949 bronze-medal, 1f3c5 sports-medal, 1f3aa circus-tent,
1f3a1 ferris-wheel, 1f3a2 roller-coaster, 1f3a0 carousel, 1f9f8 teddy-bear, 1fa80 yo-yo, 1fa81 kite,
1fa85 pinata, 1f3b3? x
""".replace(', 1f3b3? x', ''))
cat('Fantasy', """
1fa84 magic-wand, 1f9d9 mage, 1f9da fairy, 1f9de genie, 1f409 dragon, 1f984 unicorn, 1f47b ghost,
1f480 skull, 1f47d alien, 1f6f8 flying-saucer, 1f3f9 bow-and-arrow, 2694 crossed-swords, 1f3f0 castle,
1f9db vampire, 1f9dd elf, 1f383 pumpkin, 1f47f imp, 1f479 ogre, 1f47a goblin, 1f9cc troll
""")
cat('Sports and Fitness', """
26bd, 1f3c0 basketball, 1f3c8 american-football, 1f3c9 rugby, 26be baseball, 1f94e softball, 1f3be tennis,
1f3d0 volleyball, 1f3d3 table-tennis, 1f3f8 badminton, 1f3d2 ice-hockey, 1f3d1 field-hockey, 1f94d lacrosse,
1f3cf cricket, 26f3 golf, 1f94a boxing-glove, 1f94b martial-arts, 1f3bf ski, 26f7 skier, 1f3c2 snowboarder,
26f8 ice-skate, 1f6f7 sled, 1f6fc roller-skate, 1f6f9 skateboard, 1f3c4 surfer, 1f3ca swimmer, 1f6a3 rowing,
1f3cb weightlifter, 1f3c3 runner, 1f6b4 cyclist, 1f3bd running-shirt, 1f94f flying-disc, 1f945 goal-net,
1f93f diving-mask, 1f3c1 chequered-flag, 1f94c curling-stone, 1f93a fencing, 1f9d8 yoga
""")
cat('Hobbies and Crafts', """
1f3a3 fishing, 1f9f6 yarn, 1f9f5 thread, 1faa1 sewing-needle, 1f9f7 safety-pin, 1f9f1 bricks, 1fa9c ladder,
1fa86 nesting-dolls, 1f38e dolls, 1f52d, 1f9ed, 1f5fa, 1f3d5 camping, 26fa tent, 1fab4 potted-plant,
1f331 seedling, 1f490 bouquet, 1f4ff beads, 1f3fa amphora, 1f5ff moai, 1fa93 axe, 1faa3 bucket,
1f9f9 broom, 1fa9d hook, 1faa2 knot, 1faa7 sign, 1f38d pine-decoration, 1f390 wind-chime
""")
cat('Education and Science', """
1f393, 1f4da, 1f4d6, 1f4d5 closed-book, 1f4d7 green-book, 1f4d8 blue-book, 1f4d9 orange-book,
1f392 school-bag, 1f3eb, 1f9ea test-tube, 1f9eb petri-dish, 1f9ec dna, 1f52c microscope, 269b atom,
2697 alembic, 1f9a0 microbe, 1f30d earth-europe, 1f30e earth-americas, 1f30f earth-asia, 1fa90 ringed-planet,
1f680, 1f321 thermometer, 2604 comet
""")
cat('Health and Medical', """
1fa7a stethoscope, 1f489 syringe, 1f48a pill, 1fa79 bandage, 1fa7b x-ray, 1fa7c crutch, 2695 medical-staff,
1f691 ambulance, 1f3e5 hospital, 1fac0 heart-organ, 1fac1 lungs, 1f9b7 tooth, 1f9b4 bone, 26d1 first-aid-helmet
""")
cat('Travel and Transport', """
2708, 1f6eb plane-departing, 1f6ec plane-arriving, 1f6e9 small-plane, 1f681 helicopter, 1f697, 1f695 taxi,
1f68c bus, 1f693 police-car, 1f692 fire-engine, 1f69a delivery-truck, 1f69b lorry, 1f69c tractor,
1f6fb pickup-truck, 1f699 camper-van, 1f3ce racing-car, 1f3cd motorbike, 1f6f5 scooter, 1f6b2, 1f6f4 kick-scooter,
1f684, 1f682 steam-train, 1f687 metro, 1f68a tram, 1f69d monorail, 1f6a0 cable-car, 1f6a2 ship, 26f4 ferry,
1f6a4 speedboat, 26f5 sailboat, 1f6f6 canoe, 2693 anchor, 1f9f3, 1f6c2 passport-control, 1f6c4 baggage-claim,
1f6a5 traffic-light, 1f6a7 roadworks, 26fd fuel-pump, 1f68f bus-stop, 1f6a9 flag-on-post
""")
cat('Places and Buildings', """
1f3e0, 1f3e1 house-with-garden, 1f3d8 houses, 1f3d9 city, 1f3e8 hotel, 1f3ea shop, 1f3e3 post-office,
1f3df stadium, 1f3db classical-building, 1f3d7 building-site, 1f3ef japanese-castle, 1f5fc tokyo-tower,
1f5fd statue-of-liberty, 1f5fb mount-fuji, 26ea church, 1f6d6 hut, 1f3d6, 1f3d4, 26f0 mountain-peak,
1f3dc desert, 1f3dd desert-island, 1f3de national-park, 1f30b volcano, 26f2 fountain, 1f6aa door, 1f3a1? x
""".replace(', 1f3a1? x', ''))
cat('Home and Household', """
1f6cb couch-and-lamp, 1f6cf bed, 1fa91 chair, 1fa9f window, 1f6bf shower, 1f6c1 bathtub, 1f6bd toilet,
1faa5 toothbrush, 1f9fc soap, 1f9fd sponge, 1f9fa? x, 1f9fb toilet-paper, 1f9f4 lotion, 1fa92 razor,
1f56f candle, 1f570 mantel-clock, 1f9ef fire-extinguisher, 1f9e6? x, 1f9f9? x
""".replace(', 1f9fa? x', '').replace(', 1f9e6? x', '').replace(', 1f9f9? x', ''))
cat('Food and Drink', """
2615, 1f375 tea, 1f376 sake, 1f377 wine, 1f378 cocktail, 1f379 tropical-drink, 1f37a beer, 1f37b cheers,
1f37e champagne, 1f942 toast, 1f943 whisky, 1f95b milk, 1f964 drink-with-straw, 1f9cb bubble-tea,
1f9c3 juice-box, 1f9ca ice-cube, 1f354 hamburger, 1f35f fries, 1f32d hot-dog, 1f32e taco, 1f32f burrito,
1f96a sandwich, 1f35d spaghetti, 1f35c noodles, 1f363 sushi, 1f371 bento, 1f35b curry, 1f359 rice-ball,
1f35e bread, 1f950 croissant, 1f956 baguette, 1f95e pancakes, 1f9c7 waffle, 1f95a egg, 1f373 frying-pan,
1f9c0 cheese, 1f957 salad, 1f369 doughnut, 1f36a cookie, 1f36b chocolate, 1f36c candy, 1f36d lollipop,
1f366 soft-serve, 1f368 ice-cream, 1f370 shortcake, 1f9c1 cupcake, 1f967 pie, 1f355, 1f374,
1f34e, 1f34c banana, 1f353 strawberry, 1f347 grapes, 1f349 watermelon, 1f34a orange, 1f34b lemon,
1f34d pineapple, 1f351 peach, 1f352 cherries, 1f95d kiwi, 1f951 avocado, 1f955 carrot, 1f33d corn,
1f336 chilli, 1f344 mushroom, 1f345 tomato, 1f346 aubergine, 1f954 potato, 1f966 broccoli
""")
cat('Nature and Plants', """
1f333, 1f332 evergreen-tree, 1f334 palm-tree, 1f335 cactus, 1f33b, 1f338, 1f339 rose, 1f337 tulip,
1f33a hibiscus, 1f33c blossom, 1f340 four-leaf-clover, 1f341 maple-leaf, 1f342 fallen-leaf, 1f343 leaf-in-wind,
1f33f herb, 1f30a wave, 1f4a7 droplet, 1faa8 rock, 1fab5 wood, 1fab6 feather, 1fab8 coral, 1f41a shell,
1f525, 1f33e rice-plant
""")
cat('Weather and Sky', """
2600, 1f319, 2601 cloud, 26c5 sun-behind-cloud, 1f324 mostly-sunny, 1f326 sun-and-rain, 1f327 rain,
26c8 thunderstorm, 1f329 lightning-cloud, 1f328 snow-cloud, 2744 snowflake, 2603 snowman, 2614 umbrella-rain,
2602 umbrella, 26f1 beach-umbrella, 1f32a tornado, 1f32b fog, 1f32c wind, 26a1 lightning, 2b50, 1f31f glowing-star,
1f320 shooting-star, 1f311 new-moon, 1f313 first-quarter-moon, 1f315 full-moon, 1f317 last-quarter-moon,
1f31e sun-with-face, 1f31d moon-with-face
""")
cat('Animals', """
1f431, 1f436, 1f408 cat-walking, 1f415 dog-walking, 1f429 poodle, 1f43a wolf, 1f98a fox, 1f43b bear, 1f43c panda,
1f428 koala, 1f42f tiger, 1f981 lion, 1f434 horse, 1f993 zebra, 1f992 giraffe, 1f418 elephant, 1f98f rhinoceros,
1f99b hippo, 1f42d mouse, 1f439 hamster, 1f430 rabbit, 1f43f chipmunk, 1f994 hedgehog, 1f987 bat, 1f438 frog,
1f422 turtle, 1f40d snake, 1f98e lizard, 1f996 t-rex, 1f995 sauropod, 1f40a crocodile, 1f433 whale, 1f42c dolphin,
1f988 shark, 1f419 octopus, 1f420 tropical-fish, 1f421 blowfish, 1f980 crab, 1f99e lobster, 1f41f fish,
1f427 penguin, 1f426 bird, 1f985 eagle, 1f989 owl, 1f986 duck, 1f9a2 swan, 1f99c parrot, 1f99a peacock,
1f9a9 flamingo, 1f414 chicken, 1f423 hatching-chick, 1f98b butterfly, 1f41d bee, 1f41e ladybird, 1f41c ant,
1f40c snail, 1f43e paw-prints, 1f9a5 sloth, 1f9a6 otter, 1f998 kangaroo, 1f999 llama, 1f98d gorilla, 1f412 monkey
""")
cat('Clothing and Style', """
1f455 t-shirt, 1f456 jeans, 1f457 dress, 1f454 necktie, 1f9e5 coat, 1f9e3 scarf, 1f9e4 gloves, 1f9e6 socks,
1f45f sneaker, 1f45e shoe, 1f462 boot, 1f97e hiking-boot, 1f45c handbag, 1f45b purse, 1f452 hat, 1f9e2 cap,
1f451, 1f48e, 1f48d ring, 1f484 lipstick, 1f488 barber-pole, 1f97d goggles, 1f97c lab-coat
""")
cat('Celebration', """
1f381, 1f382, 1f388 balloon, 1f389 party-popper, 1f38a confetti, 1f386 fireworks, 1f387 sparkler,
1f380 ribbon, 1f384 christmas-tree, 1f9e7 red-envelope, 1f9e8 firecracker, 1f3ee lantern, 1f38f carp-streamer,
1f38b tanabata-tree, 1f396 military-medal, 1f397 reminder-ribbon, 1f3f5 rosette, 1f37c? x
""".replace(', 1f37c? x', ''))
cat('Hearts and Stars', """
2764, 1f9e1 orange-heart, 1f49b yellow-heart, 1f49a green-heart, 1f499 blue-heart, 1f49c purple-heart,
1f90e brown-heart, 1f5a4 black-heart, 1f90d white-heart, 1fa75 light-blue-heart, 1fa76 grey-heart,
1fa77 pink-heart, 1f495 two-hearts, 1f496 sparkling-heart, 1f493 beating-heart, 1f49d heart-with-ribbon,
1f498 heart-with-arrow, 1f494 broken-heart, 1f49e revolving-hearts, 1f49f heart-decoration
""")
cat('Colours and Shapes', """
1f534 red-circle, 1f7e0 orange-circle, 1f7e1 yellow-circle, 1f7e2 green-circle, 1f535 blue-circle,
1f7e3 purple-circle, 1f7e4 brown-circle, 26ab black-circle, 26aa white-circle, 1f7e5 red-square,
1f7e7 orange-square, 1f7e8 yellow-square, 1f7e9 green-square, 1f7e6 blue-square, 1f7ea purple-square,
1f7eb brown-square, 2b1b black-square, 2b1c white-square, 1f536 orange-diamond, 1f537 blue-diamond,
1f538 small-orange-diamond, 1f539 small-blue-diamond, 1f53a red-triangle-up, 1f53b red-triangle-down,
1f53c small-triangle-up, 1f53d small-triangle-down
""")
cat('Arrows', """
27a1 arrow-right, 2b05 arrow-left, 2b06 arrow-up, 2b07 arrow-down, 2197 arrow-up-right, 2198 arrow-down-right,
2199 arrow-down-left, 2196 arrow-up-left, 2195 arrow-up-down, 2194 arrow-left-right, 1f519 back,
1f51a end, 1f51b on, 1f51c soon, 1f51d top, 2934 curve-up, 2935 curve-down
""")
cat('People and Jobs', """
1f464 person, 1f465 people, 1f46a family, 1f9d1 adult, 1f9d2 child, 1f9d3 older-adult, 1f476 baby,
1f575 detective, 1f9b8 superhero, 1f9d1_200d_1f4bb technologist, 1f9d1_200d_1f3a8 artist,
1f9d1_200d_1f52c scientist, 1f9d1_200d_1f4bc office-worker, 1f9d1_200d_1f3eb teacher, 1f9d1_200d_1f527 mechanic,
1f9d1_200d_1f373 cook, 1f9d1_200d_1f3a4 singer, 1f9d1_200d_1f680 astronaut, 1f9d1_200d_1f33e farmer,
1f9d1_200d_2695 health-worker, 1f9d1_200d_1f692 firefighter, 1f9d1_200d_2708 pilot, 1f9d1_200d_2696 judge,
1f9d1_200d_1f3ed factory-worker, 1f9d1_200d_1f393 student
""")

TARGET = 500
FLOOR = 8
# How many icons each category may keep. Office, software, media, games and
# hobby categories get the most.
CAPS = {
    'Files and Folders': 20, 'Office and Writing': 26, 'Business and Money': 16,
    'Communication and Internet': 20, 'Computers and Devices': 15, 'Software and System': 30,
    'Programming and Data': 21, 'Photo and Editing': 24, 'Video and Film': 19, 'Music and Audio': 21,
    'Games and Fun': 26, 'Fantasy': 12, 'Sports and Fitness': 18, 'Hobbies and Crafts': 22,
    'Education and Science': 18, 'Health and Medical': 12, 'Travel and Transport': 20,
    'Places and Buildings': 16, 'Home and Household': 14, 'Food and Drink': 24, 'Nature and Plants': 14,
    'Weather and Sky': 14, 'Animals': 20, 'Clothing and Style': 12, 'Celebration': 12,
    'Hearts and Stars': 10, 'Colours and Shapes': 10, 'Arrows': 8, 'People and Jobs': 15,
}


def drop_last(items):
    for i in range(len(items) - 1, -1, -1):
        if items[i][0] not in OLD:
            del items[i]
            return True
    return False


def trim_to_target():
    """Drop the last icons of the biggest categories until TARGET remain.
    Icons from earlier versions are never dropped."""
    for title, items in CATS:
        while len(items) > CAPS.get(title, 99) and drop_last(items):
            pass
    while sum(len(items) for _t, items in CATS) > TARGET:
        _title, items = max(CATS, key=lambda c: len(c[1]) if any(h not in OLD for h, _n in c[1]) and len(c[1]) > FLOOR else -1)
        for i in range(len(items) - 1, -1, -1):
            if items[i][0] not in OLD:
                del items[i]
                break


def main():
    trim_to_target()
    os.makedirs(DST, exist_ok=True)
    for f in os.listdir(DST):
        if f.endswith('.svg'):
            os.remove(os.path.join(DST, f))
    seen_hex, seen_name, rows, missing, problems = set(), set(), [], [], []
    for title, items in CATS:
        for hx, name in items:
            if hx in seen_hex:
                problems.append('duplicate icon %s in %s' % (hx, title)); continue
            seen_hex.add(hx)
            name = OLD.get(hx, name)
            if not name:
                problems.append('no name for %s in %s' % (hx, title)); continue
            if name in seen_name:
                problems.append('duplicate name %s' % name); continue
            seen_name.add(name)
            src = os.path.join(SRC, 'emoji_u%s.svg' % hx)
            if not os.path.exists(src):
                missing.append((hx, name)); continue
            shutil.copy(src, os.path.join(DST, name + '.svg'))
            rows.append((title, name))
    if problems:
        sys.exit('\n'.join(problems))
    lost = [n for n in OLD.values() if n not in seen_name]
    print('icons:', len(rows), ' missing files:', missing, ' old icons not in any category:', lost)
    with open(os.path.join(DST, 'categories.txt'), 'w') as f:
        for title, name in rows:
            f.write('%s\t%s\n' % (title, name))
    for title, items in CATS:
        print('  %-28s %d' % (title, sum(1 for r in rows if r[0] == title)))

main()
