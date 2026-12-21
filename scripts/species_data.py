"""
Species reference used by curate_gallery.py.

Each entry: code -> dict(
    name   common name,
    sci    scientific name ("" when not identified to species),
    group  one of GROUPS (drives the "Animal group" filter),
    colours  main visible colours of the animal (drives the colour filter),
    about  2-4 sentences in the photographer's own voice,
)
"""

GROUPS = ["Birds", "Mammals", "Reptiles", "Amphibians", "Insects & Spiders", "Fish", "Plants & Fungi", "Sky & Landscapes"]

S = {}


def sp(code, name, sci, group, colours, about):
    S[code] = dict(name=name, sci=sci, group=group, colours=colours, about=about)


# ── Birds ────────────────────────────────────────────────────────────────────
sp("AO", "Asian Openbill", "Anastomus oscitans", "Birds", ["white", "grey", "black"],
   "The gap between the two halves of its bill is no accident: it is a tool for holding apple snails while the tip snips them out of the shell. "
   "Openbills follow the monsoon into flooded fields and city lakes, and I find them wherever snails are plentiful. "
   "A healthy openbill flock usually means a wetland that still has a working food chain.")
sp("PS", "Painted Stork", "Mycteria leucocephala", "Birds", ["white", "pink", "black"],
   "Painted Storks feed by touch, sweeping a half-open bill through the water and snapping it shut on fish in a fraction of a second. "
   "The rosy wash on their backs deepens in the breeding season, when they gather in noisy treetop colonies. "
   "They are listed as Near Threatened, and every lake that keeps its trees and shallows is a lake they can still use.")
sp("GH", "Grey Heron", "Ardea cinerea", "Birds", ["grey", "white"],
   "The Grey Heron is patience in feathers: it can stand motionless at the water's edge for long minutes before the lightning strike. "
   "In flight it folds its neck into an S, which is the quickest way to tell a heron from a stork overhead. "
   "I keep my distance with herons; they flush easily, and a flushed heron has lost its hunting spot for the day.")
sp("PURPLEHERON", "Purple Heron", "Ardea purpurea", "Birds", ["purple", "brown", "grey"],
   "Shyer and slimmer than its grey cousin, the Purple Heron hunts from deep inside reed beds where its striped neck melts into the stems. "
   "Seeing one out in the open is a small privilege, and a sign that the lake edge still has enough cover.")
sp("IPH", "Indian Pond Heron", "Ardeola grayii", "Birds", ["brown", "white", "yellow"],
   "Most people walk past the 'paddy bird' without a second look, because it looks like a dull brown stump. "
   "The moment it takes off, brilliant white wings flash out of nowhere. "
   "It is one of the most adaptable herons in India, hunting at drains, ponds and even roadside puddles.")
sp("BCNH", "Black-crowned Night Heron", "Nycticorax nycticorax", "Birds", ["grey", "white", "black"],
   "Night herons roost quietly in dense trees through the day and leave to feed at dusk, which is why so few people notice them. "
   "Adults wear a sleek black cap and red eyes, while juveniles are streaky brown. "
   "I approach roosts slowly and never linger long; a disturbed colony can abandon a good tree.")
sp("STRIATED", "Striated Heron", "Butorides striata", "Birds", ["grey", "green", "brown"],
   "A small, crouching heron that hunts from low perches right at the waterline, sometimes even dropping bait to lure fish. "
   "It is easy to miss among water hyacinth, so I scan every floating mat slowly.")
sp("LE", "Little Egret", "Egretta garzetta", "Birds", ["white", "black", "yellow"],
   "Black legs, yellow feet: the Little Egret's 'golden slippers' give it away. "
   "It stirs the mud with one foot to flush small fish and shrimp, a lively contrast to the slow herons around it. "
   "Egrets nest in mixed colonies inside cities, and those trees deserve protection.")
sp("GE", "Great Egret", "Ardea alba", "Birds", ["white", "yellow", "black"],
   "The tallest of our white egrets, with a neck that bends into a sharp kink when it strikes. "
   "Great Egrets were once hunted almost to extinction for their breeding plumes; today they stalk city lakes again, a quiet conservation success.")
sp("CATTLEEGRET", "Cattle Egret", "Bubulcus ibis", "Birds", ["white", "orange", "yellow"],
   "Cattle Egrets follow grazing animals and lawnmowers alike, snapping up the insects and frogs that are disturbed. "
   "It is the egret most at home in our cities, as happy on a roadside verge as in a marsh.")
sp("IBIS", "Glossy Ibis", "Plegadis falcinellus", "Birds", ["brown", "green", "purple"],
   "From a distance a Glossy Ibis looks black, but in good light its plumage turns metallic bronze, green and purple. "
   "It probes wet ground with that long curved bill, feeling for worms and insect larvae. "
   "I like to wait for the sun to come out behind me before photographing one, just to see the colours appear.")
sp("PELICAN", "Spot-billed Pelican", "Pelecanus philippensis", "Birds", ["white", "grey", "pink"],
   "Spot-billed Pelicans nest in tall trees in a few heronries and travel to lakes to fish in loose groups. "
   "They are Near Threatened, and the colonies that remain depend on villages and towns tolerating them.")
sp("GC", "Great Cormorant", "Phalacrocorax carbo", "Birds", ["black", "white", "yellow"],
   "The largest of our cormorants, with a white cheek patch and a yellow throat. "
   "Its feathers are not fully waterproof, which is why it spends so much time perched with wings held open to dry. "
   "A cormorant on a post is a reminder that the lake below still has fish.")
sp("LC", "Little Cormorant", "Microcarbo niger", "Birds", ["black"],
   "The Little Cormorant is the common black water bird of Indian ponds and city lakes. "
   "It swims low with only its head and neck showing, then vanishes underwater after fish. "
   "I enjoy watching a group roost together on a bare branch, all drying their wings in the same direction.")
sp("GREBE", "Little Grebe", "Tachybaptus ruficollis", "Birds", ["brown", "black"],
   "The Little Grebe, or dabchick, is a tiny diving bird that bobs like a cork and disappears the instant it feels watched. "
   "Parents carry and feed striped chicks on the open water, and a nesting pair on a city lake is always a good sign. "
   "I photograph them from the bank and let them come closer on their own terms.")
sp("COOT", "Eurasian Coot", "Fulica atra", "Birds", ["black", "white"],
   "Coots are slate-black with a bright white bill and forehead shield. "
   "They patter across the surface to take off and squabble constantly over territory. "
   "Their lobed toes, not webbed feet, are a lovely detail if you get a clear view.")
sp("MOORHEN", "Common Moorhen", "Gallinula chloropus", "Birds", ["black", "red", "white"],
   "The red-and-yellow bill and the white flash under the tail make the moorhen easy to pick out among floating plants. "
   "It nests on platforms of reeds right at the water's edge, so I give any moorhen with a nest plenty of room.")
sp("SWAMPHEN", "Grey-headed Swamphen", "Porphyrio poliocephalus", "Birds", ["blue", "purple", "red"],
   "A big purple-blue rail with a bright red bill and shield, the swamphen strides over water hyacinth on enormous toes. "
   "It pulls up reed shoots and holds them in its foot like a parrot.")
sp("WBW", "White-breasted Waterhen", "Amaurornis phoenicurus", "Birds", ["black", "white", "brown"],
   "Shy and secretive, the waterhen flicks its tail and dashes back into cover at the slightest movement.")
sp("SBD", "Indian Spot-billed Duck", "Anas poecilorhyncha", "Birds", ["brown", "grey", "yellow"],
   "Our resident duck, recognisable by the yellow tip and red spot on its bill. "
   "Unlike the winter visitors, it breeds on Indian lakes, and in season you may see a mother leading a line of ducklings through the weeds. "
   "I keep well back when ducklings are about; a panicked brood scatters and is easy prey for kites.")
sp("MALLARD", "Mallard", "Anas platyrhynchos", "Birds", ["green", "brown", "grey"],
   "The wild ancestor of most farmyard ducks. In India it is mainly a winter visitor to northern lakes and Himalayan ponds.")
sp("DOMDUCK", "Domestic Duck", "Anas platyrhynchos domesticus", "Birds", ["brown", "white"],
   "Village and temple-pond ducks are part of the urban wetland scene too, dabbling alongside their wild relatives.")
sp("PEKIN", "White Pekin Duck", "Anas platyrhynchos domesticus", "Birds", ["white", "orange"],
   "Snow-white Pekin ducks are domestic birds, but they share our lakes with wild species. "
   "I photograph them because they are part of the life of the lake, and they often bring a calm, cheerful mood to a frame.")
sp("MUSCOVY", "Muscovy Duck", "Cairina moschata", "Birds", ["black", "white", "red"],
   "Muscovy ducks, with their red warty faces, are domestic birds originally from South America that are now common on Indian farm ponds.")
sp("BWS", "Black-winged Stilt", "Himantopus himantopus", "Birds", ["white", "black", "pink"],
   "Proportionally, the stilt has some of the longest legs of any bird, bright pink and almost unreal. "
   "It wades into deeper water than other shorebirds and picks insects delicately off the surface. "
   "Stilts call loudly when you get too close, so I always know when to stop.")
sp("SHIKRA", "Shikra", "Accipiter badius", "Birds", ["grey", "white", "orange"],
   "The Shikra is the small hawk of Indian cities, hunting lizards, sparrows and dragonflies from leafy cover. "
   "Its red-orange eye and fine barring on the chest are stunning up close, but it rarely allows that. "
   "I never use playback or bait for raptors; patience and a quiet approach are the only tools I use.")
sp("BK", "Black Kite", "Milvus migrans", "Birds", ["brown", "black"],
   "Black Kites are the great scavengers of Indian cities, circling over markets and rubbish dumps in the hundreds. "
   "The forked tail, twisting constantly in flight, is the easiest field mark. "
   "They clean up after us, and they deserve more respect than they get.")
sp("BRAHMINY", "Brahminy Kite", "Haliastur indus", "Birds", ["brown", "white", "orange"],
   "Chestnut wings and a snow-white head make the Brahminy Kite one of the most handsome raptors near water. "
   "It snatches fish, frogs and scraps from the surface and is considered sacred to Vishnu in many places.")
sp("BWK", "Black-winged Kite", "Elanus caeruleus", "Birds", ["white", "grey", "black"],
   "Pale grey and white with jet-black shoulders and ruby-red eyes, the Black-winged Kite hovers like a kestrel over open ground. "
   "It hunts rodents, which makes it a friend of every farmer and gardener.")
sp("KESTREL", "Common Kestrel", "Falco tinnunculus", "Birds", ["brown", "orange", "grey"],
   "A small falcon famous for hovering in one spot before dropping onto prey.")
sp("OWLET", "Spotted Owlet", "Athene brama", "Birds", ["brown", "white"],
   "The Spotted Owlet is India's most familiar small owl, nesting in tree hollows, old walls and even buildings. "
   "Pairs sit pressed together in the evening, preening each other and chattering. "
   "Owls are badly hurt by illegal trade and superstition, so I never share exact roost locations.")
sp("PEAFOWL", "Indian Peafowl", "Pavo cristatus", "Birds", ["blue", "green", "brown"],
   "India's national bird needs no introduction, but watching a peacock in the wild, rattling its train at dawn, never gets old. "
   "Peafowl have moved into many towns and campuses, where they are protected by law and by tradition.")
sp("PEAHEN", "Indian Peafowl (female)", "Pavo cristatus", "Birds", ["brown", "green", "white"],
   "The peahen is quieter in colour but does all the work of raising the chicks. "
   "Her green neck shimmers in the right light, a detail most people never notice.")
sp("MONAL", "Himalayan Monal", "Lophophorus impejanus", "Birds", ["blue", "green", "orange"],
   "The state bird of Uttarakhand, the male monal glitters in metallic blue, green and copper. "
   "It lives on high mountain slopes and is hunted for its crest feathers, so every sighting is precious.")
sp("EMU", "Emu", "Dromaius novaehollandiae", "Birds", ["brown", "black", "blue"],
   "The Emu is an Australian bird kept on farms and in parks in India. "
   "Its shaggy double-shafted feathers and curious stare make it a fun subject, but it is not a wild Indian species.")
sp("OSTRICH", "Common Ostrich", "Struthio camelus", "Birds", ["black", "white", "pink"],
   "The world's largest bird, an African species, photographed in the care of a zoo.")
sp("GBE", "Green Bee-eater", "Merops orientalis", "Birds", ["green", "blue", "orange"],
   "The Green Bee-eater is a jewel of open country, sallying out from wires and twigs to snatch bees and dragonflies. "
   "It bashes stinging prey against the perch to remove the venom before swallowing. "
   "On cold mornings bee-eaters huddle in a line on a wire, which is one of my favourite sights.")
sp("CK", "Common Kingfisher", "Alcedo atthis", "Birds", ["blue", "orange"],
   "No bigger than a sparrow, the Common Kingfisher is a flash of electric blue along clean water. "
   "It needs clear water to see fish, so its presence says something good about a lake. "
   "I sit still at a favourite perch and let the bird return; chasing it along the bank only drives it away.")
sp("WTK", "White-throated Kingfisher", "Halcyon smyrnensis", "Birds", ["blue", "brown", "white", "red"],
   "This kingfisher does not need water at all: it hunts lizards, frogs and insects from wires and posts far from any lake. "
   "Its loud, laughing call and turquoise back make it one of the easiest kingfishers to find in a city.")
sp("PIEDKF", "Pied Kingfisher", "Ceryle rudis", "Birds", ["black", "white"],
   "A black-and-white kingfisher that hovers over open water before plunging, something few kingfishers can do.")
sp("IGH", "Indian Grey Hornbill", "Ocyceros birostris", "Birds", ["grey", "black", "yellow"],
   "Hornbills are fig specialists and important seed dispersers. "
   "The Indian Grey Hornbill survives in old city parks with big fruiting trees, and the female seals herself into a tree hole to nest. "
   "Every large old tree we cut is one fewer nest hole for birds like this.")
sp("RRP", "Rose-ringed Parakeet", "Psittacula krameri", "Birds", ["green", "red"],
   "Noisy, bright and endlessly confident, Rose-ringed Parakeets are perfectly at home in Indian cities. "
   "Only adult males wear the black-and-rose ring around the neck. "
   "Sadly they are still trapped and sold as pets; wild birds belong in the trees.")
sp("BARBET", "Brown-headed Barbet", "Psilopogon zeylanicus", "Birds", ["green", "brown", "orange"],
   "The 'kutroo' call of this barbet is the soundtrack of summer in South Indian cities. "
   "Its green plumage hides it perfectly among leaves, so I usually find it by ear first.")
sp("SUNBIRDM", "Purple Sunbird (male)", "Cinnyris asiaticus", "Birds", ["purple", "black", "blue"],
   "In breeding plumage the male Purple Sunbird is glossy purple-black and shines like oil in the sun. "
   "Sunbirds are vital pollinators of garden flowers, sipping nectar with their curved bills.")
sp("SUNBIRDF", "Purple Sunbird (female)", "Cinnyris asiaticus", "Birds", ["yellow", "grey", "brown"],
   "The female sunbird is olive above and pale yellow below. "
   "She builds a hanging purse-shaped nest, often on a balcony plant or a dangling wire, and raises the chicks largely on her own.")
sp("ROBIN", "Indian Robin", "Copsychus fulicatus", "Birds", ["black", "brown", "red"],
   "The male Indian Robin is glossy black with a rusty patch under the cocked tail. "
   "It hops along walls and rooftops, nesting in holes in buildings and garden walls.")
sp("ROBINF", "Indian Robin (female)", "Copsychus fulicatus", "Birds", ["brown", "grey"],
   "The female Indian Robin is a soft grey-brown, with the same cocked tail and rusty undertail as the male.")
sp("RVB", "Red-vented Bulbul", "Pycnonotus cafer", "Birds", ["brown", "black", "red"],
   "One of India's most common garden birds, with a crest, a scaly breast and a red patch under the tail. "
   "Bulbuls eat berries and spread seeds of many native shrubs through the city.")
sp("RWB", "Red-whiskered Bulbul", "Pycnonotus jocosus", "Birds", ["brown", "white", "red", "black"],
   "The tall black crest and red 'whisker' patch make this bulbul unmistakable. "
   "Its cheerful song carries through gardens and scrub all morning.")
sp("YBB", "Himalayan Bulbul", "Pycnonotus leucogenys", "Birds", ["brown", "white", "yellow"],
   "A crested bulbul of the Himalayan foothills with white cheeks and a yellow vent.")
sp("BABBLER", "Babbler", "Argya sp.", "Birds", ["brown", "grey"],
   "Babblers live in tight family groups, the 'seven sisters' of Indian folklore, and almost never travel alone. "
   "They groom each other, raise chicks together and mob any predator that comes close.")
sp("TAILOR", "Common Tailorbird", "Orthotomus sutorius", "Birds", ["green", "orange", "white"],
   "The tailorbird literally stitches leaves together with spider silk and plant fibre to make its nest. "
   "Its loud 'towit-towit' call is far bigger than the bird.")
sp("TAILORCHICK", "Common Tailorbird (chick)", "Orthotomus sutorius", "Birds", ["green", "white", "yellow"],
   "Young tailorbirds leave the nest before they can fly well, and spend a few days on low branches being fed by their parents. "
   "If you find a fledgling like this, the kindest thing is usually to leave it, keep cats away and let the parents return.")
sp("TIT", "Cinereous Tit", "Parus cinereus", "Birds", ["grey", "black", "white"],
   "A busy little bird with a black cap and a white cheek patch, always exploring bark and twigs for insects. "
   "Tits readily use nest boxes, which makes them perfect ambassadors for bird-friendly gardens.")
sp("SPARROW", "House Sparrow", "Passer domesticus", "Birds", ["brown", "grey"],
   "Once everywhere, House Sparrows have declined in many Indian cities as old buildings with nooks have disappeared. "
   "A simple wooden nest box, like the one in this frame, can bring a pair back to a balcony.")
sp("SPARROWM", "House Sparrow (male)", "Passer domesticus", "Birds", ["brown", "grey", "black"],
   "The male sparrow wears a grey crown and a black bib that grows larger as he matures.")
sp("SWALLOW", "Barn Swallow", "Hirundo rustica", "Birds", ["blue", "orange", "white"],
   "Barn Swallows travel thousands of kilometres each year and gather on wires in long lines before moving on. "
   "They catch all their food on the wing, skimming low over lakes and fields.")
sp("WTSWALLOW", "Wire-tailed Swallow", "Hirundo smithii", "Birds", ["blue", "white", "orange"],
   "A neat swallow with a chestnut cap and two long tail wires, usually found near water and bridges.")
sp("ROLLER", "Indian Roller", "Coracias benghalensis", "Birds", ["blue", "brown"],
   "The Indian Roller looks dull on a wire until it opens its wings and turns into a burst of two blues. "
   "It hunts large insects from exposed perches along roads and fields.")
sp("DRONGO", "Black Drongo", "Dicrurus macrocercus", "Birds", ["black"],
   "The drongo is small but fearless, chasing crows and even eagles away from its nest. "
   "Its forked tail and glossy black plumage are a common sight on wires and cattle backs.")
sp("DRONGOASHY", "Ashy Drongo", "Dicrurus leucophaeus", "Birds", ["grey", "blue"],
   "A slate-grey drongo with a long forked tail and a ruby eye, usually seen in wooded gardens in winter.")
sp("TREEPIE", "Rufous Treepie", "Dendrocitta vagabunda", "Birds", ["brown", "black", "grey"],
   "A long-tailed member of the crow family with a musical call, often raiding fruiting trees in gardens.")
sp("CROW", "House Crow", "Corvus splendens", "Birds", ["black", "grey"],
   "Clever, bold and endlessly curious, the House Crow is the true city bird of India. "
   "I find them more interesting the longer I watch: they plan, cooperate and remember faces.")
sp("MYNA", "Common Myna", "Acridotheres tristis", "Birds", ["brown", "yellow", "black"],
   "The yellow eye patch and white wing flashes of the Common Myna are a familiar part of Indian streets. "
   "Mynas walk rather than hop and are quick to take advantage of a water bowl on a hot day.")
sp("PIGEON", "Rock Pigeon", "Columba livia", "Birds", ["grey", "green", "purple"],
   "Rock Pigeons are descended from cliff-dwelling birds, and our buildings are simply cliffs to them.")
sp("DOVE", "Spotted Dove", "Spilopelia chinensis", "Birds", ["brown", "grey", "pink"],
   "A soft-voiced dove with a chequered black-and-white collar, often nesting on balconies and window ledges.")
sp("DOVECHICK", "Dove chick", "Columbidae", "Birds", ["grey", "brown"],
   "Doves build flimsy stick nests in surprising places, and the chicks grow fast on 'crop milk' from both parents.")
sp("GREENPIGEON", "Yellow-footed Green Pigeon", "Treron phoenicopterus", "Birds", ["green", "yellow", "grey"],
   "The state bird of Maharashtra, this green pigeon lives on figs and is easy to overlook among the leaves until it moves.")
sp("KOEL", "Asian Koel", "Eudynamys scolopaceus", "Birds", ["black", "brown", "white", "red"],
   "The koel's rising call announces summer across India. "
   "The male is glossy black with a red eye, while the female is beautifully spotted brown and white, and both lay their eggs in crows' nests.")
sp("WHITEWAG", "White Wagtail", "Motacilla alba", "Birds", ["white", "black", "grey"],
   "A winter visitor that runs and wags along riverbanks and stony streams, picking insects off the rocks.")
sp("PIPIT", "Pipit", "Anthus sp.", "Birds", ["brown", "white"],
   "Pipits are streaky, ground-loving birds that are easy to overlook and hard to identify, which is exactly why I enjoy them.")
sp("BLUETAIL", "Himalayan Bluetail", "Tarsiger rufilatus", "Birds", ["blue", "orange", "white"],
   "A small chat of the Himalayan forests: the male is deep blue with orange flanks. "
   "It moves to lower valleys in winter, where patient birders can find it along forest trails.")
sp("CHICKEN", "Domestic Chicken", "Gallus gallus domesticus", "Birds", ["brown", "black", "red"],
   "Backyard hens forage under hedges much as their wild ancestor, the Red Junglefowl, still does in Indian forests.")
sp("ROOSTER", "Domestic Rooster", "Gallus gallus domesticus", "Birds", ["red", "blue", "brown"],
   "A village rooster carries the same fiery colours as the Red Junglefowl, the wild bird it descends from.")

# ── Mammals ──────────────────────────────────────────────────────────────────
sp("DOG", "Indian Pariah Dog", "Canis lupus familiaris", "Mammals", ["brown", "white", "black"],
   "The Indian pariah dog is one of the oldest dog types in the world, shaped by thousands of years of living alongside people. "
   "Street dogs here are part of every neighbourhood, and I try to photograph them with the same respect as any wild animal. "
   "Feeding, vaccinating and sterilising community dogs keeps both the dogs and the people around them safer.")
sp("PUPPY", "Indian Pariah Dog (puppy)", "Canis lupus familiaris", "Mammals", ["brown", "black", "white"],
   "Street puppies grow up fast and face a tough world of traffic, disease and cold nights. "
   "I photograph them gently and from their eye level, and I always hope someone in the area is looking out for them.")
sp("HUSKY", "Siberian Husky", "Canis lupus familiaris", "Mammals", ["grey", "white", "black"],
   "A cold-climate breed that needs real care in the Indian heat: shade, water and walks only in the cool hours.")
sp("SPITZ", "Indian Spitz", "Canis lupus familiaris", "Mammals", ["white"],
   "A fluffy, alert dog that has been a favourite in Indian homes for decades.")
sp("CAT", "Domestic Cat", "Felis catus", "Mammals", ["orange", "white", "black"],
   "Community cats live on the edge of our homes, half wild and half dependent on us. "
   "I love photographing them, but I also know that free-roaming cats hunt many small birds and lizards, which is why sterilisation programmes matter.")
sp("KITTEN", "Domestic Cat (kittens)", "Felis catus", "Mammals", ["orange", "white"],
   "A litter of street kittens fed by a kind neighbour. "
   "These little ones depend entirely on people who care enough to feed, vaccinate and eventually sterilise them.")
sp("SQUIRREL", "Indian Palm Squirrel", "Funambulus palmarum", "Mammals", ["brown", "grey", "white"],
   "Legend says the three stripes on this squirrel's back were drawn by Lord Rama's fingers. "
   "Palm squirrels are busy all day, chattering alarm calls whenever a cat or a kite is nearby. "
   "They are wonderful subjects for learning wildlife photography, because they are everywhere and full of character.")
sp("GIANTSQ", "Indian Giant Squirrel", "Ratufa indica", "Mammals", ["brown", "orange", "black"],
   "A maroon-and-cream squirrel as long as a cat, living high in the forest canopy and rarely coming to the ground.")
sp("MACAQUE", "Bonnet Macaque", "Macaca radiata", "Mammals", ["brown", "grey"],
   "Macaques have learned to live alongside people in temples and towns, but feeding them causes conflict for both sides. "
   "I watch from a distance and never offer food.")
sp("RHESUS", "Rhesus Macaque", "Macaca mulatta", "Mammals", ["brown", "orange"],
   "The Rhesus Macaque is the familiar monkey of North Indian cities, clever and adaptable.")
sp("DEER", "Spotted Deer (Chital)", "Axis axis", "Mammals", ["brown", "white"],
   "Chital are the most common deer of Indian forests, and their white spots break up their outline in dappled light. "
   "Herds stay close to langurs, who spot predators from the trees and give the alarm.")
sp("SAMBAR", "Sambar Deer", "Rusa unicolor", "Mammals", ["brown", "grey"],
   "India's largest deer, dark and shaggy, and a favourite prey of tigers. Sambar are listed as Vulnerable.")
sp("NILGAI", "Nilgai", "Boselaphus tragocamelus", "Mammals", ["grey", "brown"],
   "Asia's largest antelope. Adult bulls turn blue-grey, while females and young stay tawny brown.")
sp("GAUR", "Gaur (Indian Bison)", "Bos gaurus", "Mammals", ["black", "brown", "white"],
   "The Gaur is the largest wild cattle species on earth, with white 'stockings' on its legs. "
   "It is Vulnerable, and seeing one in the open is a highlight of any forest trip.")
sp("ELEPHANT", "Asian Elephant", "Elephas maximus", "Mammals", ["grey", "brown"],
   "Asian elephants are Endangered, and their migration corridors are under heavy pressure from roads and farms. "
   "They are gentle until they feel threatened, so I always keep a long lens and a long distance.")
sp("BUFFALO", "Water Buffalo", "Bubalus bubalis", "Mammals", ["grey", "black"],
   "The domestic water buffalo is the backbone of many Indian villages and spends hot afternoons wallowing in ponds.")
sp("ZEBU", "Indian Cattle (Zebu)", "Bos indicus", "Mammals", ["white", "grey", "brown"],
   "Free-roaming cattle are a familiar part of Indian streets and fields.")
sp("CATTLE", "Indian Cattle", "Bos indicus", "Mammals", ["white", "brown"],
   "Cows and calves grazing at the edge of town, a scene as Indian as any.")
sp("FLYINGFOX", "Indian Flying Fox", "Pteropus giganteus", "Mammals", ["black", "brown"],
   "One of the largest bats in the world, roosting by day in big colonies in old city trees and flying out at dusk to feed on fruit.")
sp("TIGER", "Bengal Tiger", "Panthera tigris tigris", "Mammals", ["orange", "black", "white"],
   "Every tiger I see stops my breath for a moment. "
   "India now holds most of the world's wild tigers, a conservation success that depends on protected forests and the people living around them. "
   "Zoo and rescue tigers are ambassadors for the wild ones.")
sp("LION", "Asiatic Lion", "Panthera leo leo", "Mammals", ["orange", "brown"],
   "Asiatic lions survive in the wild only in and around Gir in Gujarat, which makes every lion in India special. "
   "The fold of skin along the belly is one way to tell them from African lions.")
sp("SLOTHBEAR", "Sloth Bear", "Melursus ursinus", "Mammals", ["black", "white"],
   "Sloth bears feed on termites and ants, sucking them out of mounds with a gap in their front teeth. "
   "Many of the bears in rescue centres were once 'dancing bears', saved from the streets.")
sp("HYENA", "Striped Hyena", "Hyaena hyaena", "Mammals", ["grey", "black"],
   "India's own hyena is shy, mostly nocturnal and Near Threatened, a scavenger that cleans up the countryside.")
sp("WOLF", "Indian Grey Wolf", "Canis lupus pallipes", "Mammals", ["grey", "brown"],
   "Indian wolves live in grasslands that are often wrongly treated as wasteland. "
   "Fewer than a few thousand remain, and protecting grasslands is protecting them.")
sp("JACKAL", "Golden Jackal", "Canis aureus", "Mammals", ["brown", "orange", "grey"],
   "Golden Jackals still slip through the edges of Indian towns at dusk, surviving where few other wild carnivores can.")
sp("HIPPO", "Hippopotamus", "Hippopotamus amphibius", "Mammals", ["grey", "pink"],
   "An African giant, photographed at a zoo. Hippos spend the day in water and come out at night to graze.")
sp("ZEBRA", "Plains Zebra", "Equus quagga", "Mammals", ["black", "white"],
   "An African species in the care of a zoo. No two zebras have the same stripe pattern.")
sp("GIRAFFE", "Giraffe", "Giraffa camelopardalis", "Mammals", ["orange", "brown", "white"],
   "An African species in the care of a zoo. A giraffe's tongue is dark and up to half a metre long, perfect for stripping leaves from thorny branches.")
sp("BABOON", "Hamadryas Baboon", "Papio hamadryas", "Mammals", ["grey", "pink"],
   "A silver-maned baboon from Africa and Arabia, photographed at a zoo.")

# ── Reptiles ─────────────────────────────────────────────────────────────────
sp("COBRA", "Spectacled Cobra", "Naja naja", "Reptiles", ["brown", "black"],
   "The cobra is one of India's 'big four' venomous snakes and also one of its most misunderstood. "
   "Snakes near homes are usually after rats, and a trained rescuer can move them safely. "
   "I photograph snakes only from a safe distance and never handle or provoke them.")
sp("CKEEL", "Checkered Keelback", "Fowlea piscator", "Reptiles", ["green", "brown", "black"],
   "A non-venomous water snake that hunts fish and frogs in ponds and lake edges. "
   "It is often killed out of fear, though it is harmless to people when left alone.")
sp("BSKEEL", "Buff-striped Keelback", "Amphiesma stolatum", "Reptiles", ["brown", "yellow"],
   "A small, gentle, non-venomous snake of wet grass and paddy fields.")
sp("LIZARD", "Oriental Garden Lizard", "Calotes versicolor", "Reptiles", ["brown", "orange", "green"],
   "The 'bloodsucker' does not suck blood at all; the red throat of a breeding male is simply a display. "
   "Garden lizards keep insect numbers in check in every Indian garden.")
sp("AGAMA", "Oriental Garden Lizard (breeding male)", "Calotes versicolor", "Reptiles", ["orange", "red", "black"],
   "In the breeding season the male garden lizard flushes orange-red with black throat patches and bobs his head to warn rivals.")
sp("SKINK", "Keeled Grass Skink", "Eutropis sp.", "Reptiles", ["brown", "orange", "black"],
   "Skinks are smooth, glossy lizards that bask on walls and kerbs before darting into cover. "
   "They are completely harmless and help control garden insects.")
sp("TURTLE", "Indian Black Turtle", "Melanochelys trijuga", "Reptiles", ["black", "brown"],
   "Freshwater turtles haul out on logs to warm up in the sun. "
   "Lake turtles are threatened by illegal collection and by the loss of quiet basking spots.")

# ── Amphibians ───────────────────────────────────────────────────────────────
sp("FROG", "Painted Burrowing Frog", "Uperodon taprobanicus", "Amphibians", ["brown", "pink", "black"],
   "This frog spends most of the year underground and appears only with the first heavy monsoon rains. "
   "Frogs breathe partly through their skin, so they are among the first animals to suffer when water is polluted.")
sp("FROGX", "Frog", "Anura", "Amphibians", ["brown", "green"],
   "Frogs are the night choir of the monsoon and a sensitive measure of how clean our water is.")

# ── Insects, spiders and other invertebrates ────────────────────────────────
sp("ARGIOPE", "Signature Spider", "Argiope sp.", "Insects & Spiders", ["yellow", "black", "white"],
   "The Signature Spider weaves a zig-zag band of silk, the 'stabilimentum', into the centre of its web. "
   "No one is completely sure why: it may warn birds away, attract insects or shade the spider. "
   "It is harmless to people and a superb pest controller in any garden.")
sp("SPIDER", "Spider", "Araneae", "Insects & Spiders", ["brown", "grey"],
   "Spiders are everywhere once you start looking, and almost all of them are harmless and helpful.")
sp("SPIDERX", "Orb-weaver Spider", "Araneidae", "Insects & Spiders", ["pink", "brown"],
   "Orb-weavers rebuild their webs almost every day, recycling the old silk by eating it.")
sp("JSPIDER", "Jumping Spider", "Salticidae", "Insects & Spiders", ["brown", "black", "white"],
   "Jumping spiders have some of the best eyesight of any invertebrate and stalk their prey like tiny cats. "
   "They are curious, turning to look straight at the camera, which makes them a joy to photograph.")
sp("POTTER", "Potter Wasp", "Eumeninae", "Insects & Spiders", ["orange", "black", "yellow"],
   "Potter wasps build small clay pots, stock them with paralysed caterpillars and lay an egg inside. "
   "They are solitary and calm, and only sting if handled.")
sp("WASP", "Paper Wasp", "Polistes sp.", "Insects & Spiders", ["orange", "brown", "black"],
   "Paper wasps chew wood fibre into paper to build their open-celled nests. "
   "They hunt caterpillars and are quiet helpers in any vegetable garden.")
sp("MANTIS", "Praying Mantis", "Mantodea", "Insects & Spiders", ["green", "brown"],
   "A mantis can turn its head almost all the way round, and it watches the photographer as closely as the photographer watches it. "
   "It is an ambush hunter, waiting motionless among the leaves.")
sp("ANTLION", "Antlion", "Myrmeleontidae", "Insects & Spiders", ["brown", "grey"],
   "Antlion larvae dig funnel traps in sand; the adults are delicate, lacy fliers that look like damselflies.")
sp("TREEHOPPER", "Treehopper", "Membracidae", "Insects & Spiders", ["grey", "brown"],
   "Treehoppers wear strange thorn-shaped shields on their backs, perfect camouflage on a stem.")
sp("GLIDER", "Wandering Glider", "Pantala flavescens", "Insects & Spiders", ["yellow", "orange"],
   "This small dragonfly makes one of the longest insect migrations on earth, crossing the Indian Ocean between India and Africa over several generations.")
sp("SKIMMER", "Fulvous Forest Skimmer", "Neurothemis fulvia", "Insects & Spiders", ["orange", "brown", "red"],
   "A rust-red dragonfly with amber wings that perches on low twigs near forest streams.")
sp("RUBYDARTER", "Crimson Marsh Glider", "Trithemis aurora", "Insects & Spiders", ["red", "pink", "purple"],
   "The male is a glowing magenta-crimson, one of the most beautiful dragonflies of Indian wetlands.")
sp("CLUBTAIL", "Common Clubtail", "Ictinogomphus rapax", "Insects & Spiders", ["yellow", "black", "green"],
   "A big yellow-and-black dragonfly that perches on reed tips over ponds, swollen 'club' at the end of its tail.")
sp("DRAGONFLY", "Dragonfly", "Anisoptera", "Insects & Spiders", ["brown", "yellow"],
   "Dragonflies are expert hunters in the air, catching mosquitoes and midges on the wing.")
sp("MORMON", "Common Mormon", "Papilio polytes", "Insects & Spiders", ["black", "white", "red"],
   "Some female Common Mormons mimic the poisonous Common Rose so that birds leave them alone. "
   "The caterpillars feed on citrus leaves, so a lemon tree in a pot can raise a few of them.")
sp("MORMONF", "Common Mormon (female)", "Papilio polytes", "Insects & Spiders", ["black", "white", "red"],
   "This female wears the red-spotted 'Common Rose' disguise, borrowing the warning colours of a toxic butterfly.")
sp("BLUETIGER", "Blue Tiger", "Tirumala limniace", "Insects & Spiders", ["blue", "black", "white"],
   "Blue Tigers gather in large numbers during their seasonal migrations in South India, resting together on bare branches.")
sp("AMATA", "Wasp Moth", "Amata sp.", "Insects & Spiders", ["black", "orange", "white"],
   "A day-flying moth dressed like a wasp, a clever trick that keeps birds at a distance.")
sp("TASAR", "Silk Moth", "Antheraea sp.", "Insects & Spiders", ["brown", "orange"],
   "Wild silk moths live only a few days as adults and do not feed at all; their only job is to find a mate.")
sp("ATLAS", "Atlas Moth", "Attacus atlas", "Insects & Spiders", ["brown", "orange", "white"],
   "One of the largest moths in the world, with wingtips that look like snake heads.")
sp("CATERPILLAR", "Hawkmoth Caterpillar", "Sphingidae", "Insects & Spiders", ["brown", "grey"],
   "Hawkmoth caterpillars carry a little horn on their tail end and become some of the fastest-flying moths.")
sp("LIMECAT", "Lime Swallowtail Caterpillar", "Papilio demoleus", "Insects & Spiders", ["green", "white", "brown"],
   "Young Lime Swallowtail caterpillars look like bird droppings; older ones turn green to hide among citrus leaves.")
sp("SNAIL", "Land Snail", "Gastropoda", "Insects & Spiders", ["brown", "white"],
   "After rain, snails come out to graze on algae and soft leaves, slow and careful in a fast city.")
sp("SCORPION", "Asian Forest Scorpion", "Heterometrus sp.", "Insects & Spiders", ["black", "blue"],
   "Large black forest scorpions are shy and mostly nocturnal, and their sting is milder than their looks suggest.")

# ── Fish ─────────────────────────────────────────────────────────────────────
sp("CATFISH", "Catfish", "Siluriformes", "Fish", ["grey", "black"],
   "Catfish feel their way through murky water with sensitive whiskers.")
sp("FISHBAIT", "Freshwater Fish", "Actinopterygii", "Fish", ["grey", "green"],
   "Fish are the hidden half of every lake, and everything on the surface depends on them.")
sp("FISHKILL", "Fish kill", "", "Fish", ["grey", "white"],
   "A mass fish death like this is usually caused by sewage and fertiliser running into a lake and stripping the water of oxygen. "
   "I include this image on purpose: it is the side of urban wildlife we prefer not to see.")

# ── Plants & fungi ───────────────────────────────────────────────────────────
sp("HIBISCUS", "Hibiscus", "Hibiscus rosa-sinensis", "Plants & Fungi", ["red", "pink"],
   "Hibiscus flowers feed sunbirds and butterflies in almost every Indian garden.")
sp("TRADESC", "Purple Heart", "Tradescantia pallida", "Plants & Fungi", ["purple", "pink"],
   "A hardy ornamental plant whose small pink flowers attract bees on balconies.")
sp("LEMON", "Lemon Tree", "Citrus limon", "Plants & Fungi", ["green", "yellow"],
   "A potted lemon tree is a host plant for swallowtail butterflies, which lay their eggs on citrus leaves.")
sp("LIME", "Lime", "Citrus aurantiifolia", "Plants & Fungi", ["green"],
   "Citrus leaves are the nursery of several swallowtail butterflies.")
sp("FUNGI", "Mushrooms", "Fungi", "Plants & Fungi", ["white", "brown"],
   "Mushrooms push up after the monsoon rains, the visible tips of a fungal network that recycles fallen wood and leaves.")
sp("PORTERWEED", "Blue Porterweed", "Stachytarpheta sp.", "Plants & Fungi", ["purple", "blue"],
   "Porterweed is planted in butterfly parks because its small violet flowers are a nectar magnet.")
sp("FLOWER", "Flowers", "", "Plants & Fungi", ["white", "yellow"],
   "Flowers are where much of a garden's wildlife begins.")

# ── Sky & landscapes ─────────────────────────────────────────────────────────
sp("MOON", "The Moon", "", "Sky & Landscapes", ["grey", "white"],
   "Nights in the city are rarely dark, but the moon still rises over the rooftops for anyone who looks up.")
sp("LANDSCAPE", "Forest and lake landscapes", "", "Sky & Landscapes", ["green"],
   "The places matter as much as the animals; without them there is nothing to photograph.")

# ── "Animals and me" (photos of the photographer with animals) ───────────────
sp("ME", "Animals and me", "", "Mammals", [],
   "")

# Existing front matter names -> code (used to re-map the 479 entries that were already published).
NAME_TO_CODE = {
    "Indian Pariah Dog": "DOG", "Green Bee-eater": "GBE", "Indian Spectacled Cobra": "COBRA", "Grey Heron": "GH",
    "Rose-ringed Parakeet": "RRP", "Black Kite": "BK", "Common Kingfisher": "CK", "Indian Spot-billed Duck": "SBD",
    "Domestic Cat": "CAT", "Great Cormorant": "GC", "Little Cormorant": "LC", "Black-winged Kite": "BWK",
    "Oriental Garden Lizard": "LIZARD", "Domestic Duck": "DOMDUCK", "Asian Openbill Stork": "AO", "Shikra": "SHIKRA",
    "Spotted Deer": "DEER", "Purple Sunbird": "SUNBIRDM", "Indian Robin": "ROBIN", "Indian Peafowl": "PEAFOWL",
    "Indian Palm Squirrel": "SQUIRREL", "Indian Grey Hornbill": "IGH", "Black-crowned Night Heron": "BCNH",
    "White-throated Kingfisher": "WTK", "Painted Stork": "PS", "Little Egret": "LE", "Indian Pond Heron": "IPH",
    "Common Tailorbird chick": "TAILORCHICK", "Common Coot": "COOT", "Signature Spider": "ARGIOPE",
    "Siberian Husky": "HUSKY", "White-browed Wagtail": "WHITEWAG", "Common Tailorbird": "TAILOR", "Cinereous Tit": "TIT",
    "Barn Swallow": "SWALLOW", "Spotted Owlet": "OWLET", "Red-vented Bulbul": "RVB", "Painted Burrowing Frog": "FROG",
    "Oriental White-eye": "WHITEEYE", "Land snail": "SNAIL", "House Sparrow": "SPARROW", "Himalayan Bluetail": "BLUETAIL",
    "Domestic Chicken": "CHICKEN", "Checkered Keelback": "CKEEL", "Buff-striped Keelback": "BSKEEL",
    "Brown-headed Barbet": "BARBET", "Brahminy Kite": "BRAHMINY", "Black-winged Stilt": "BWS",
    "Wandering Glider": "GLIDER", "Rufous Treepie": "TREEPIE", "Purple Heron": "PURPLEHERON", "Praying Mantis": "MANTIS",
    "Pied Kingfisher": "PIEDKF", "Large Grey Babbler": "BABBLER", "Indian Water Buffalo": "BUFFALO",
    "Indian Giant Squirrel": "GIANTSQ", "Indian Flying Fox": "FLYINGFOX", "Emu": "EMU", "Dung Beetle": "DUNG",
    "Common Myna": "MYNA", "Common Hoopoe": "HOOPOE", "Blue Tiger": "BLUETIGER", "Black Drongo": "DRONGO",
    "Bengal Tiger": "TIGER", "Atlas Moth": "ATLAS", "Wire-tailed Swallow": "WTSWALLOW",
    "White-breasted Waterhen": "WBW", "Water Lily": "WATERLILY", "Spider": "SPIDER", "Small bird in nest box": "SPARROW",
    "Skink": "SKINK", "Rock Pigeon": "PIGEON", "Rhesus Macaque": "RHESUS", "Red Ixora flower": "IXORA",
    "Purple Heart": "TRADESC", "Potter wasp": "POTTER", "Plumeria": "PLUMERIA", "Orb-weaver Spider": "SPIDER",
    "Moth": "AMATA", "Moon": "MOON", "Little Grebe": "GREBE", "Jumping Spider": "JSPIDER", "Indian Roller": "ROLLER",
    "Indian Golden Oriole": "ORIOLE", "Ictinogomphus clubtail dragonfly": "CLUBTAIL", "Himalayan Bulbul": "YBB",
    "Hawkmoth caterpillar": "CATERPILLAR", "Great Egret": "GE", "Glossy Ibis": "IBIS", "Great Egret and Glossy Ibis": "IBIS",
    "Fulvous Forest Skimmer": "SKIMMER", "Freshwater fish": "FISHBAIT", "Forest sunrise": "LANDSCAPE", "Dead fish": "FISHKILL",
    "Crimson Marsh Glider": "RUBYDARTER", "Cotton Stainer Bug": "COTTONBUG", "Common Mormon": "MORMON",
    "Common Kestrel": "KESTREL", "Cattle Egret": "CATTLEEGRET", "Caterpillar": "CATERPILLAR2",
    "Cabbage White butterfly larva": "CABBAGE", "Butterfly": "MORMON", "Bird at nest box": "SPARROW",
    "Asian Pied Starling": "PIEDSTARLING", "Ashy Prinia": "PRINIA", "Grey bird": "BWK", "Vegetation": "LANDSCAPE",
    "Tree branches": "LANDSCAPE", "Dead bird": "LANDSCAPE", "Airplane": "MOON",
}

sp("WHITEEYE", "Indian White-eye", "Zosterops palpebrosus", "Birds", ["yellow", "green", "white"],
   "A tiny yellow-green bird with a perfect white eye-ring, moving through gardens in chattering flocks. "
   "White-eyes visit flowers for nectar and help pollinate many trees.")
sp("DUNG", "Dung Beetle", "Onthophagus sp.", "Insects & Spiders", ["black", "brown"],
   "Dung beetles bury animal waste, returning nutrients to the soil and quietly keeping fields and parks clean.")
sp("HOOPOE", "Eurasian Hoopoe", "Upupa epops", "Birds", ["orange", "black", "white"],
   "The hoopoe raises its crest like a fan when alarmed and probes lawns for grubs with its long curved bill.")
sp("WATERLILY", "Water Lily", "Nymphaea sp.", "Plants & Fungi", ["pink", "green"],
   "Water lilies shade the water and shelter fish, frogs and dragonfly larvae underneath.")
sp("IXORA", "Ixora", "Ixora coccinea", "Plants & Fungi", ["red", "green"],
   "Ixora clusters are a favourite nectar stop for butterflies and sunbirds.")
sp("PLUMERIA", "Frangipani", "Plumeria sp.", "Plants & Fungi", ["white", "yellow"],
   "Frangipani blooms are fragrant at night to attract the moths that pollinate them.")
sp("ORIOLE", "Indian Golden Oriole", "Oriolus kundoo", "Birds", ["yellow", "black"],
   "A brilliant yellow bird with a fluting whistle, usually heard long before it is seen high in a leafy tree.")
sp("COTTONBUG", "Cotton Stainer Bug", "Dysdercus cingulatus", "Insects & Spiders", ["red", "black", "white"],
   "Red-and-black cotton stainers gather on mallow plants, often in large mating clusters.")
sp("CATERPILLAR2", "Caterpillar", "Lepidoptera", "Insects & Spiders", ["yellow", "black"],
   "Every caterpillar is a butterfly or moth in progress, and many birds depend on them to feed their chicks.")
sp("CABBAGE", "Cabbage White larva", "Pieris sp.", "Insects & Spiders", ["green", "yellow"],
   "The larva of a white butterfly, munching through leaves on its way to becoming a delicate flier.")
sp("PIEDSTARLING", "Asian Pied Starling", "Gracupica contra", "Birds", ["black", "white", "orange"],
   "A smart black-and-white starling that walks over damp lawns and fields in small, talkative groups.")
sp("PRINIA", "Ashy Prinia", "Prinia socialis", "Birds", ["grey", "orange"],
   "A small, long-tailed warbler with a loud song, common in gardens and scrub.")
sp("GLASSY", "Glassy Tiger", "Parantica aglea", "Insects & Spiders", ["white", "black", "blue"],
   "A milkweed butterfly with pale, glass-like wing panels. Its body stores plant toxins, so birds learn to leave it alone.")
sp("RNIBIS", "Red-naped Ibis", "Pseudibis papillosa", "Birds", ["black", "red"],
   "A dark ibis with a red patch on the back of its head, often seen in pairs on fields, lake edges and, in cities, on lamp posts and pylons.")
sp("TURTLES", "Freshwater Turtles", "", "Reptiles", ["brown", "grey", "green"],
   "Turtles haul out on logs to bask: the sun warms them, helps them digest and dries off algae and parasites from their shells.")
sp("RNI", "Rhinoceros Beetle", "Oryctes rhinoceros", "Insects & Spiders", ["black", "brown"],
   "A heavy, armoured beetle drawn to street lights at night. The horn is used by males to wrestle rivals.")
