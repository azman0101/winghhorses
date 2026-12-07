#!/usr/bin/env python3
"""Static site generator for the Wingh Horses GitHub Pages site.

All content lives in this file (data + templates). Run:

    python3 build.py

and the pages are written to ./site/. No dependency beyond the standard library.
"""
from __future__ import annotations

import html
import json
from pathlib import Path

OUT = Path(__file__).parent / "site"
SITE_URL = "https://www.winghhorses.com"
WHATSAPP = "212785644200"
SOCIAL = {
    "instagram": "https://www.instagram.com/wingh.horses/",
    "tiktok": "https://www.tiktok.com/@winghhorses",
    "facebook": "https://www.facebook.com/people/Wingh-horses/61574771101948/",
    "whatsapp": f"https://wa.me/{WHATSAPP}",
}

# Ranch position, from the location saved in the original site settings
# ("wingh horses", Tamri, Souss-Massa).
RANCH = {"name": "Wingh Horses Ranch", "lat": 30.703664, "lng": -9.848319,
         "address": "Tamri, Souss-Massa, Morocco"}

e = html.escape


# --------------------------------------------------------------------------- #
# Content
# --------------------------------------------------------------------------- #

TRANSPORT = ("<strong>Transportation</strong> can be arranged from Agadir and Taghazout "
             "for an additional fee. Please let us know in advance if you require transportation.")

RIDES = [
    {
        "id": "discovery-ride-2h", "title": "Discovery Ride 2 Hours", "price": 60, "img": "ride-2h",
        "short": "A peaceful morning ride or a beautiful sunset ride through the banana valley to the Atlantic beach.",
        "body": [
            "Discover the landscapes of Tamri on a 2-hour horseback riding experience with Wingh Horses. With only two rides offered each day, you can choose between a peaceful morning ride or a beautiful sunset experience along the Atlantic coast.",
            "Our ride begins at the ranch and takes us through the banana valley towards the beach, before returning along a different path to discover more of the surrounding landscape.",
            "Before the ride, you are welcome to arrive early and spend some time with your horse. Catching, grooming, and saddling your horse are part of the experience, a moment to build <strong>connection and trust before heading out together</strong>.",
            TRANSPORT,
        ],
        "facts": [("Level", "Beginners &amp; experienced riders"), ("Included", "Traditional tea break"),
                  ("Pace", "Walk only for beginners. Walk, trot &amp; canter for experienced riders"),
                  ("Helmets", "Available upon request")],
    },
    {
        "id": "half-day", "title": "Half-Day Experience (3–4 Hours)", "price": 100, "img": "ride-halfday",
        "short": "Banana valley, the small desert of Tamri and the fishermen's village, with a Moroccan tea break.",
        "body": [
            "Discover the diverse landscapes of Tamri on a half-day horseback riding adventure. This experience takes you beyond the ranch, exploring some of the most beautiful and authentic surroundings of our region.",
            "We start from Wingh Horses ranch and ride through the beautiful banana valley before continuing towards the small desert of Tamri and the fishermen's village. Along the way, we take a break to enjoy traditional Moroccan tea and experience the peaceful atmosphere of the Atlantic coast.",
            "After our break, we make our way back to the ranch along a different route, discovering more of the landscape and enjoying the connection with our horses.",
            "At Wingh Horses, we encourage guests to spend time with their horses before riding. You are welcome to arrive early to catch, groom, and saddle your horse, making the preparation part of the experience.",
            TRANSPORT,
        ],
        "facts": [("Level", "Experienced riders"), ("Included", "Traditional Moroccan tea break"),
                  ("Pace", "Walk, trot &amp; canter for experienced riders"), ("Helmets", "Available upon request")],
    },
    {
        "id": "full-day", "title": "Full-Day River, Villages & Atlantic Coast Ride", "price": 180, "img": "ride-fullday",
        "short": "River paths, traditional villages, lunch above the ocean and a ride back along the cliffs.",
        "body": [
            "Spend a full day exploring the diverse landscapes of Tamri on horseback, combining river paths, traditional villages, panoramic views, and the wild beauty of Morocco's Atlantic coastline.",
            "We start from Wingh Horses ranch and follow the river towards the water tank, passing through local villages where we stop to water the horses. From there, we continue towards the next small villages, where we take a traditional Moroccan tea break at a local spot, either inside a family home or outdoors, depending on the day.",
            "Our journey then continues towards a special lunch spot: a beautiful dome overlooking the Atlantic Ocean and the small desert of Tamri. After lunch, we take time to relax, let the horses roll, and groom and clean them before continuing our adventure.",
            "For the return journey, we follow the spectacular Atlantic Ocean cliffs, enjoying breathtaking coastal scenery and longer canter sections for experienced riders. We eventually reach the beach, where a final gallop may be possible depending on the tide and beach conditions, before returning to the ranch.",
            "At Wingh Horses, the connection starts before the ride. You are welcome to arrive early to catch, groom, and saddle your horse, making the preparation part of the experience.",
            "More than a horseback ride, this is a full day of discovering Tamri through its landscapes, local communities, and the connection between horses, nature, and people.",
            TRANSPORT,
        ],
        "facts": [("Level", "Experienced riders"), ("Included", "Traditional Moroccan tea break and lunch"),
                  ("Pace", "Walk, trot and canter. Longer canter sections and a final beach gallop may be possible depending on rider ability, horse suitability and conditions"),
                  ("Helmets", "Available upon request")],
    },
    {
        "id": "sunset-2h-bbq", "title": "2-Hour Sunset Ride + BBQ & Live Music", "price": 80, "img": "ride-sunset-2h",
        "short": "Ride to the coast in the golden light, then a traditional BBQ and live music back at the ranch.",
        "body": [
            "Experience the beauty of Tamri at sunset with a 2-hour horseback riding adventure, followed by a traditional BBQ and live music.",
            "We begin at the ranch and ride through the beautiful landscapes of Tamri, following the paths towards the Atlantic coast. As the golden light of the sunset transforms the landscape, we enjoy the peaceful atmosphere of the valley and the ocean, discovering the beauty of the region on horseback.",
            "Before heading out, you are welcome to arrive early and spend time with your horse. Catching, grooming, and saddling are part of the experience, allowing you to build a connection before the ride.",
            "After returning to the ranch, the evening continues with a traditional BBQ, live music, and a welcoming atmosphere. Share good food, local culture, and beautiful moments surrounded by nature.",
            "More than a horseback ride, this is an invitation to experience the Wingh lifestyle — where horses, nature, and people come together.",
            TRANSPORT,
        ],
        "facts": [("Level", "Beginners &amp; experienced riders"), ("Included", "2-hour horseback ride, traditional BBQ and live music"),
                  ("Pace", "Walk for beginners. Walk, trot &amp; canter for experienced riders, depending on ability, horse and conditions"),
                  ("Helmets", "Available upon request")],
    },
    {
        "id": "sunset-1h-bbq", "title": "1-Hour Sunset Ride + BBQ & Live Music", "price": 50, "img": "ride-sunset-1h",
        "short": "A gentle sunset ride for every level, followed by an evening of BBQ and music at the ranch.",
        "body": [
            "Experience the magic of a Moroccan sunset on horseback, followed by a traditional BBQ and live music.",
            "We begin with a peaceful 1-hour ride through the beautiful surroundings of Tamri, enjoying the golden light of the late afternoon and the changing colors of the landscape as the sun sets over the Atlantic coast.",
            "Whether you are discovering horseback riding for the first time or already have experience, this ride offers a special moment to connect with the horses and enjoy the beauty of nature at a slower pace.",
            "After the ride, the evening continues at our ranch with a traditional BBQ, live music, and a warm, welcoming atmosphere. Share good food, local culture, and beautiful moments around the ranch, surrounded by horses and nature.",
            "At Wingh Horses, the connection starts before the ride. You are welcome to arrive early to catch, groom, and saddle your horse, making the preparation part of the experience.",
            "An evening of horses, sunset, local flavors, and music — a little taste of the Wingh lifestyle.",
            TRANSPORT,
        ],
        "facts": [("Level", "Beginners &amp; experienced riders"), ("Included", "1-hour horseback ride, traditional BBQ and live music"),
                  ("Pace", "Walk for beginners. Walk, trot &amp; canter for experienced riders, depending on ability, horse and conditions"),
                  ("Helmets", "Available upon request")],
    },
]

TREKS = [
    {
        "id": "3-days-valleys-atlantic", "title": "3 Days From Valleys to Atlantic Coast Horseback Adventure", "price": 450, "img": "trek-3days",
        "short": "Three days from the valleys to the ocean: coastal trails, open spaces and nights in the wild.",
        "body": [
            "Embark on a captivating horseback journey along Morocco's stunning Atlantic coast and discover pristine landscapes and breathtaking ocean views like never before.",
            "Feel the freedom and serenity of open spaces as you explore untouched trails. This experience connects you with nature in a uniquely refreshing way.",
        ],
        "bullets": ["Experience breathtaking views along the Atlantic coast.", "Guided horseback rides for all skill levels.",
                    "Immerse in local Moroccan culture and landscapes."],
    },
    {
        "id": "3-days-2-nights-tamri", "title": "3 Days / 2 Nights Horseback Trek – Tamri Experience", "price": 450, "img": "trek-3d2n",
        "short": "Ocean, golden dunes, argan forests, mountain paths and hidden villages in one journey.",
        "body": [
            "A full immersion into the wild spirit of Tamri, where the Atlantic Ocean, golden dunes, argan forests, mountain paths, and hidden villages come together in one unforgettable journey on horseback.",
            "This 3-day adventure is designed for riders who want to completely disconnect from routine and live the true rhythm of horses, nature, and local life. From long coastal rides and mountain crossings to peaceful nights in traditional stays, every moment is about freedom, connection, and discovery.",
            "Each day brings a new landscape, a new energy, and a deeper connection with the horses and the land, creating a journey that feels timeless, raw, and real.",
        ],
    },
    {
        "id": "2-days-1-night-tamri", "title": "2 Days / 1 Night Horseback Trek – Tamri Experience", "price": 300, "img": "trek-2d1n",
        "short": "Coastal rides, hidden trails and a night in a traditional guesthouse.",
        "body": [
            "A full immersion into the wild spirit of Tamri where the Atlantic Ocean, golden dunes, argan forests, and mountain paths come together in one unforgettable journey on horseback.",
            "This 2-day adventure is designed for riders who want to disconnect from everything and live the real rhythm of horses, nature, and local life. From long coastal rides to hidden trails and a peaceful night in a traditional guesthouse, every moment is about freedom, connection, and discovery.",
        ],
        "bullets": ["Departure from Tamri (Wingh Horses Ranch)", "Available all year round",
                    "Guaranteed departure for groups of 3 riders", "Private groups &amp; custom dates available on request"],
    },
    {
        "id": "grand-journey", "title": "Morocco on Horseback — The Grand Journey", "price": 1350, "img": "trek-grand",
        "short": "7 days, 3 regions, different horses and one unforgettable journey across Morocco.",
        "lead": "7 Days, 3 Regions, Different Horses, and One Unforgettable Journey.",
        "body": [
            "This is not a traditional horse trek.",
            "Over seven days, we travel across Morocco from the <strong>Atlantic coast to the mountains and desert landscapes of the south</strong>, riding with different local ranches that share our philosophy of respecting horses, traveling slowly and experiencing Morocco authentically.",
            "From the wild coastline of <strong>Imi Ouadar and Tamri</strong>, to the beaches of <strong>Sidi Kaouki</strong>, the historic streets of <strong>Essaouira</strong>, and the dramatic landscapes of <strong>Ouarzazate</strong>, every day brings a completely different environment, a new horse and a new story.",
            "We ride, explore, eat together, meet local people and take the time to enjoy each place rather than simply passing through it.",
            "One country. Different landscapes. Different horses. Different stories. One journey.",
        ],
    },
]

SHOOTS = [
    {
        "id": "bareback-cinematic", "title": "Bareback Cinematic Experience", "short_title": "Bareback Cinematic", "price": 100,
        "img": "photo-bareback", "img2": "photo-bareback-2",
        "short": "Riding without a saddle through the wild landscapes of Tamri: bareback riding, artistic portraits and sunset gallops.",
        "body": [
            "Experience <strong>the freedom of riding without a saddle</strong> through the wild landscapes of Tamri. This cinematic experience includes bareback riding, artistic portraits, and sunset gallops captured in a natural and emotional storytelling style.",
            "Our horses are specially trained and comfortable around cameras, allowing us to create elegant and authentic moments safely and naturally.",
            "Because bareback riding requires balance and confidence, this experience is exclusively available for <strong>advanced and professional riders only</strong>.",
        ],
    },
    {
        "id": "galloping-with-fire", "title": "Galloping With Fire Experience", "short_title": "Galloping With Fire", "price": 150,
        "img": "photo-fire", "img2": "photo-fire-2",
        "short": "Horses, speed and fire: gallops through the beach and dunes surrounded by dramatic fire elements.",
        "body": [
            "A powerful cinematic experience combining horses, <strong>speed, and fire</strong> in the wild landscapes of Tamri. During this unique session, riders gallop through the beach and dunes surrounded by dramatic fire elements, creating unforgettable movie-like moments.",
            "<strong>Our horses are trained</strong> and comfortable around cinematic setups, allowing us to safely create intense and artistic scenes while capturing professional photos and videos.",
            "Because this experience involves fast riding and fire effects, it is exclusively reserved for <strong>advanced and confident riders only</strong>. <strong>Safety</strong> for both horses and riders always remains our highest priority.",
        ],
    },
    {
        "id": "wedding-experience", "title": "Wedding Experience with Horses", "short_title": "Wedding Experience", "price": 150,
        "img": "photo-wedding", "img2": "photo-wedding-2",
        "short": "Celebrate your wedding in a cinematic way, surrounded by the raw beauty of Morocco's wild landscapes.",
        "body": [
            "<strong>Celebrate your wedding</strong> in a truly cinematic and unforgettable way, surrounded by the raw beauty of Morocco's wild landscapes. This experience is designed for couples who want more than photos: it's about capturing emotion, movement, and connection in its most natural form.",
            "From open fields to intimate moments with our horses, every frame is crafted with a storytelling approach inspired by cinema. Whether it's a bridal entrance on horseback, slow-motion walks through nature, or sunset vows in the wild, we shape each scene to reflect your <strong>unique story</strong>.",
            "Our horses are calm, well-trained, and comfortable around cameras, allowing everything to flow naturally and safely while keeping the focus on authentic emotion and elegance.",
            "This is a high-end cinematic wedding experience tailored for <strong>couples who value art, nature, and timeless memories</strong>.",
        ],
    },
    {
        "id": "ground-portraits", "title": "Intimate Ground Portraits with a Resting Horse", "short_title": "Ground Portraits", "price": 150,
        "img": "photo-ground", "img2": "photo-ground-2",
        "short": "A quiet, intimate shoot with a horse lying peacefully on the ground. For riders and non-riders.",
        "body": [
            "A quiet, intimate cinematic shoot featuring you and a horse in a <strong>moment of calm connection</strong>. The horse lies peacefully on the ground while you interact naturally around it, creating soft, emotional, and grounded imagery inspired by trust and presence.",
            "This experience focuses on stillness, texture, and raw emotion — capturing details that often go unnoticed in motion: hands touching the earth, the horse's breath, light falling across the scene, and the silent bond between <strong>human and animal</strong>.",
            "Shot in natural outdoor environments, each frame is composed with a minimalist, artistic approach that highlights authenticity over performance. <strong>The result is a powerful visual story that feels personal, timeless, and deeply connected to nature.</strong>",
            "<strong>This session is suitable for riders and non-riders</strong>, as the emphasis is on presence, comfort, and respect for the horse rather than technical riding skills.",
        ],
    },
]

# Trek calendar. "end" (ISO date) lets the page hide dates already past.
JOURNEYS = [
    {"month": "October 2026", "title": "Morocco on Horseback — The Grand Journey", "dates": "12 – 19 October",
     "status": "Few places left", "kind": "few", "end": "2026-10-19", "trek": "grand-journey",
     "text": "7 days, 3 regions, different horses, and one unforgettable journey."},
    {"month": "December 2026", "title": "3 Days From Valleys to Atlantic Coast", "dates": "06 – 08 December",
     "status": "Places available", "kind": "open", "end": "2026-12-08", "trek": "3-days-valleys-atlantic",
     "text": "Feel the freedom and serenity of open spaces as you explore untouched trails."},
    {"month": "December 2026", "title": "3 Days From Valleys to Atlantic Coast", "dates": "19 – 21 December",
     "status": "Places available", "kind": "open", "end": "2026-12-21", "trek": "3-days-valleys-atlantic",
     "text": "Feel the freedom and serenity of open spaces as you explore untouched trails."},
    {"month": "January 2027", "title": "3 Days From Valleys to Atlantic Coast", "dates": "30 December – 01 January",
     "status": "5 places left", "kind": "few", "end": "2027-01-01", "trek": "3-days-valleys-atlantic",
     "text": "Ring in the new year on horseback, between the valleys and the ocean."},
    {"month": "March 2027", "title": "3 Days From Valleys to Atlantic Coast", "dates": "27 – 29 March",
     "status": "Fully booked", "kind": "full", "end": "2027-03-29", "trek": "3-days-valleys-atlantic",
     "text": "Fully booked — ask us about the next departure or a private date."},
]

# Positions: map centres stored in the original site for each stay (the original
# markers all pointed to New York, which is why no pin was showing).
STAYS = [
    {
        "id": "apartments", "title": "Apartments", "img": "stay-apartment",
        "lead": "Our selection of apartments offers the perfect balance between comfort, privacy, and authentic local living.",
        "body": ["Located in the calm village of Tamri, this Moroccan-style 2-bedroom apartment offers comfort, privacy, and a peaceful base for guests joining Wingh Horses experiences. It includes two bedrooms, a living room, a fully equipped kitchen, a bathroom, and a private rooftop terrace perfect for relaxing after a ride, surf session, or day exploring Tamri."],
        "where": "In a quiet and safe <strong>neighborhood</strong> of Tamri with mountain views and beach access. Easy access to nature, local life, surfing and Wingh Horses adventures.",
        "lat": 30.697787, "lng": -9.824881,
    },
    {
        "id": "domes", "title": "Domes Experience", "img": "stay-domes",
        "lead": "Spend the night surrounded by nature in one of Tamri's most unique stays.",
        "body": ["With breathtaking ocean views, unforgettable sunsets, and peaceful evenings under the stars, the domes offer the perfect retreat after a day of horseback riding and adventure. Whether you're joining us for a trek, a sunset ride, or a multi-day experience, this is the ideal place to slow down and reconnect with nature."],
        "where": "In Timlalin, with stunning views of the <strong>dunes</strong>, a <strong>5-minute drive</strong> from the ranch and close to the canyon.",
        "lat": 30.760777, "lng": -9.820223,
    },
    {
        "id": "fishermen-house", "title": "Fishermen’s House (Caves)", "img": "stay-fishermen",
        "lead": "Perched above the Atlantic Ocean.",
        "body": ["The Tamri Beach House offers a truly unique coastal experience inspired by the traditional fishermen's shelters of the region. Wake up to the sound of the waves, enjoy spectacular ocean views, and experience the peaceful rhythm of life by the sea. Whether you're joining us for a horse-riding adventure, a trek, or simply looking to disconnect, this one-of-a-kind stay offers an authentic connection to Tamri's coastal heritage."],
        "where": "Along the <strong>Atlantic coastline</strong>, with direct access to some of the region's most beautiful beaches and scenic trails.",
        "lat": 30.754205, "lng": -9.834512,
    },
    {
        "id": "rooms", "title": "Rooms — La Bananeraie", "img": "stay-rooms",
        "lead": "Nestled in the heart of Tamri's famous Banana Valley, these comfortable rooms offer a peaceful retreat surrounded by nature.",
        "body": ["Wake up to the fresh air of the valley, enjoy the relaxed atmosphere of the countryside, and experience the authentic charm of rural Tamri. Whether you're joining us for a horse-riding adventure, a trek, or a relaxing getaway, La Bananeraie provides the perfect balance between comfort, nature, and local hospitality."],
        "where": "In the <strong>Banana Valley</strong>, a 2-minute walk to our farm ranch and a 5-minute drive to our main ranch, a short distance from the Atlantic coast.",
        "lat": 30.703113, "lng": -9.846098,
    },
]

HORSES = [
    ("Napoleon", "Arab – Barb", "9 years old", "horse-napoleon",
     "Elegant, calm, and incredibly smooth to ride. Perfect for peaceful walks, comfortable trots, and riders looking for a relaxed yet powerful experience. Gentle, reliable, and fast when needed, he's an ideal horse for all levels."),
    ("Itri", "Arab – Barb", "6 years old", "horse-itri",
     "Young, spicy, and full of energy. Itri loves adventure and is always ready for long trips as well as short scenic rides. Curious, lively, and playful, he brings a dynamic spirit to every experience while creating a strong connection with his rider."),
    ("Ice", "Arab", "9 years old", "horse-ice",
     "Ice is fast, responsive, and elegant. He is recommended for experienced riders who want a more adventurous ride."),
    ("Alca-Hill", "", "", "horse-alcahill",
     "Alca-Hill is strong and well trained, ideal for riders looking for stability and confidence. He adapts perfectly to desert paths and long beaches."),
    ("Philibert", "Arab – Barb", "11 years old", "horse-philibert",
     "Philibert is a calm and elegant horse, perfect for beginners and relaxed rides. He is ideal for discovering the cinematic landscapes around the area in a peaceful and authentic atmosphere."),
]

FAQ = [
    ("Can beginners trot or gallop?",
     "<p>For safety reasons, trot and gallop are only allowed for riders with previous horse-riding experience. Beginners ride at a walking pace.</p>"),
    ("What should I wear?",
     "<p>We recommend comfortable clothes, closed shoes, sunscreen, and a light jacket for sunset or evening rides. Helmets are available upon request.</p>"),
    ("Are the rides private or in groups?",
     "<p>We offer both private and group experiences depending on availability and your preference.</p>"),
    ("How long are the experiences?",
     "<p>We offer different formats:</p><ul><li><a href='tours.html#discovery-ride-2h'>2-Hour Discovery Ride</a></li><li><a href='tours.html#half-day'>Half-Day Experience</a></li><li><a href='tours.html#full-day'>Full-Day Adventure</a></li><li><a href='treks.html'>Multi-Day Horseback Trips</a></li></ul>"),
    ("Where exactly is the ranch?",
     "<p>Wingh Horses is in Tamri, between Agadir / Taghazout and Imsouane / Essaouira, on the Atlantic coast. "
     "GPS coordinates: <strong class='coord-inline'>{lat}, {lng}</strong> — "
     "<a href='https://www.google.com/maps/search/?api=1&amp;query={lat},{lng}' target='_blank' rel='noopener'>open in Google Maps</a> "
     "or see the <a href='contact.html#find-us'>map on the contact page</a>.</p>"),
    ("How can I reach Wingh Horses?",
     "<p>By public transport: bus 33 from Agadir or Taghazout (10 DH), or a shared taxi (25 DH). You can also book a private taxi from Agadir, Taghazout, Imsouane or Essaouira, or a private tourist transfer from anywhere in Morocco. We can arrange transportation from Agadir and Taghazout for an additional fee.</p>"),
    ("How can I book?",
     "<p>Send us a message through the <a href='contact.html'>booking form</a>, on <a href='https://wa.me/" + WHATSAPP + "' target='_blank' rel='noopener'>WhatsApp</a> or on <a href='" + SOCIAL["instagram"] + "' target='_blank' rel='noopener'>Instagram</a> to reserve your experience.</p>"),
    ("Are the horses well cared for?",
     "<p>Absolutely. The well-being of our horses is one of our biggest priorities. Our philosophy is based on respect, patience, and connection with the animals. <a href='about.html#horses'>Meet our horses</a>.</p>"),
]


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #

def img(name: str, alt: str, cls: str = "", eager: bool = False) -> str:
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img src="assets/img/{name}.webp" alt="{e(alt)}" {load} decoding="async"{c}>'


def price(p: int) -> str:
    return f"${p:,}"


def dms(value: float, pos: str, neg: str) -> str:
    h = pos if value >= 0 else neg
    v = abs(value)
    d = int(v)
    m = int((v - d) * 60)
    s = (v - d - m / 60) * 3600
    return f"{d}°{m:02d}′{s:04.1f}″{h}"


def book_link(item_id: str, title: str, label: str = "Book now", cls: str = "btn") -> str:
    return f'<a class="{cls}" href="contact.html?experience={item_id}#book">{e(label)}</a>'


ICONS = {
    "instagram": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.9.9 1.4.2.4.4 1 .4 2.2.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.9.7-1.4.9-.4.2-1 .4-2.2.4-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.9-.9-1.4-.2-.4-.4-1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.9-.7 1.4-.9.4-.2 1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 4.6a5.2 5.2 0 1 0 0 10.4 5.2 5.2 0 0 0 0-10.4zm0 8.6a3.4 3.4 0 1 1 0-6.8 3.4 3.4 0 0 1 0 6.8zm5.4-9.9a1.2 1.2 0 1 0 0 2.4 1.2 1.2 0 0 0 0-2.4z"/></svg>',
    "tiktok": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.6 2h-3.4v13.4a2.9 2.9 0 1 1-2.9-2.9c.3 0 .6 0 .9.1V9.1a6.3 6.3 0 1 0 5.4 6.3V8.6a8 8 0 0 0 4.6 1.5V6.7A4.6 4.6 0 0 1 16.6 2z"/></svg>',
    "facebook": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.5 21.9v-8h2.7l.4-3.1h-3.1v-2c0-.9.3-1.5 1.6-1.5h1.7V4.5c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.5-4 4.1v2.3H7.6v3.1h2.8v8z"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.4.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9 1.6.7 2.3.8 3.1.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7zm0 9.5a2.5 2.5 0 1 1 0-5 2.5 2.5 0 0 1 0 5z"/></svg>',
    "copy": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16 1H4a2 2 0 0 0-2 2v14h2V3h12V1zm3 4H8a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h11a2 2 0 0 0 2-2V7a2 2 0 0 0-2-2zm0 16H8V7h11v14z"/></svg>',
}


def social_links(cls: str = "social") -> str:
    labels = {"instagram": "Instagram", "tiktok": "TikTok", "facebook": "Facebook", "whatsapp": "WhatsApp"}
    items = "".join(
        f'<a href="{SOCIAL[k]}" target="_blank" rel="noopener" aria-label="{labels[k]}">{ICONS[k]}</a>'
        for k in labels)
    return f'<div class="{cls}">{items}</div>'


def map_card(name: str, lat: float, lng: float, zoom: int = 15, note: str = "", tall: bool = False) -> str:
    """Embedded map with a visible pin, plus the precise coordinates and open-in links."""
    q = f"{lat},{lng}"
    embed = f"https://www.google.com/maps?q={q}&amp;z={zoom}&amp;output=embed"
    gmaps = f"https://www.google.com/maps/search/?api=1&amp;query={q}"
    directions = f"https://www.google.com/maps/dir/?api=1&amp;destination={q}"
    waze = f"https://waze.com/ul?ll={q}&amp;navigate=yes"
    apple = f"https://maps.apple.com/?ll={q}&amp;q={e(name)}"
    return f"""
<figure class="map-card{' map-card--tall' if tall else ''}">
  <div class="map-frame">
    <iframe src="{embed}" title="Map: {e(name)}" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe>
  </div>
  <figcaption>
    <div class="map-name">{ICONS['pin']}<span>{e(name)}</span></div>
    <div class="coords">
      <code class="coord-dec">{lat:.6f}, {lng:.6f}</code>
      <span class="coord-dms">{dms(lat, 'N', 'S')} {dms(lng, 'E', 'W')}</span>
      <button type="button" class="copy-btn" data-copy="{lat:.6f}, {lng:.6f}" aria-label="Copy GPS coordinates">{ICONS['copy']}<span>Copy</span></button>
    </div>
    <div class="map-links">
      <a href="{directions}" target="_blank" rel="noopener">Directions</a>
      <a href="{gmaps}" target="_blank" rel="noopener">Google Maps</a>
      <a href="{apple}" target="_blank" rel="noopener">Apple Maps</a>
      <a href="{waze}" target="_blank" rel="noopener">Waze</a>
    </div>
    {f'<p class="map-note">{note}</p>' if note else ''}
  </figcaption>
</figure>"""


NAV = [("tours.html", "Tours"), ("treks.html", "Treks"), ("photoshoot.html", "Photoshoot"),
       ("stay.html", "Stay"), ("about.html", "About"), ("faq.html", "FAQ")]


def page(filename: str, title: str, description: str, body: str, hero: bool = True,
         extra_head: str = "") -> None:
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == filename else ""}>{label}</a>'
        for href, label in NAV)
    full_title = "Wingh Horses — Horse Riding in Tamri, Morocco" if filename == "index.html" else f"{title} — Wingh Horses"
    canonical = SITE_URL + ("/" if filename == "index.html" else "/" + filename.replace(".html", ""))
    ld = {
        "@context": "https://schema.org", "@type": "TouristAttraction",
        "name": "Wingh Horses", "url": SITE_URL,
        "description": "Horse riding ranch in Tamri, Morocco, between Agadir / Taghazout and Imsouane / Essaouira.",
        "address": {"@type": "PostalAddress", "addressLocality": "Tamri", "addressRegion": "Souss-Massa", "addressCountry": "MA"},
        "geo": {"@type": "GeoCoordinates", "latitude": RANCH["lat"], "longitude": RANCH["lng"]},
        "telephone": "+" + WHATSAPP,
        "sameAs": [SOCIAL["instagram"], SOCIAL["tiktok"], SOCIAL["facebook"]],
    }
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{e(full_title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:site_name" content="Wingh Horses">
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:type" content="website">
<meta property="og:image" content="{SITE_URL}/assets/img/about-hero-ride.webp">
<meta name="theme-color" content="#141210">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..125,400..900&amp;family=Inter:wght@400;500;600&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
<script type="application/ld+json">{json.dumps(ld)}</script>
{extra_head}
</head>
<body class="{'has-hero' if hero else 'no-hero'}">
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="index.html">WINGH HORSES</a>
    <nav class="main-nav" id="main-nav" aria-label="Main">{nav}<a class="btn btn-small nav-cta" href="contact.html#book">Book now</a></nav>
    <button class="nav-toggle" aria-controls="main-nav" aria-expanded="false"><span class="sr">Menu</span><i></i><i></i><i></i></button>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      <p class="brand">WINGH HORSES</p>
      <p class="muted">European rides, the Moroccan way. Horse riding, treks and cinematic experiences on the wild Atlantic coast of Tamri.</p>
      {social_links()}
    </div>
    <div>
      <h2 class="footer-title">Explore</h2>
      <ul class="footer-links">
        <li><a href="tours.html">Tours</a></li><li><a href="treks.html">Treks</a></li>
        <li><a href="photoshoot.html">Photoshoot</a></li><li><a href="stay.html">Stay in Tamri</a></li>
        <li><a href="about.html">About</a></li><li><a href="faq.html">FAQ</a></li><li><a href="contact.html">Contact</a></li>
      </ul>
    </div>
    <div>
      <h2 class="footer-title">Find us</h2>
      <p>{RANCH['address']}</p>
      <p><a href="https://www.google.com/maps/search/?api=1&amp;query={RANCH['lat']},{RANCH['lng']}" target="_blank" rel="noopener" class="footer-coords">{ICONS['pin']} {RANCH['lat']:.6f}, {RANCH['lng']:.6f}</a></p>
      <p><a href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">WhatsApp +212 785 644 200</a></p>
    </div>
  </div>
  <div class="wrap footer-bottom"><span>© <span data-year>2026</span> Wingh Horses · Tamri, Morocco</span><span>Hakuna Matata.</span></div>
</footer>
<script src="assets/js/main.js" defer></script>
</body>
</html>
"""
    (OUT / filename).write_text(doc, encoding="utf-8")


# --------------------------------------------------------------------------- #
# Sections
# --------------------------------------------------------------------------- #

def hero(title_html: str, text: str = "", image: str | None = None, video: bool = False,
         cta: str = "", align: str = "left", size: str = "") -> str:
    media = ""
    if video:
        media = ('<video class="hero-media" autoplay muted loop playsinline preload="metadata" '
                 'poster="assets/img/hero-poster.jpg"><source src="assets/video/hero.mp4" type="video/mp4"></video>')
    elif image:
        media = img(image, "", "hero-media", eager=True)
    return f"""
<section class="hero hero--{align} {size}">
  {media}
  <div class="hero-shade"></div>
  <div class="wrap hero-content">
    <h1>{title_html}</h1>
    {f'<p class="hero-text">{text}</p>' if text else ''}
    {cta}
  </div>
</section>"""


def marquee(words: list[str]) -> str:
    row = "".join(f"<span>{e(w)}</span><span aria-hidden='true'>❋</span>" for w in words)
    return f'<div class="marquee" aria-hidden="true"><div class="marquee-track">{row * 4}</div></div>'


def journeys_section() -> str:
    items = []
    last_month = None
    for idx, j in enumerate(JOURNEYS):
        side = "tl-left" if idx % 2 == 0 else "tl-right"
        month = ""
        if j["month"] != last_month:
            month = f'<li class="tl-month" data-end="{j["end"]}"><span>{e(j["month"])}</span></li>'
            last_month = j["month"]
        href = "treks.html#" + j["trek"] if j["kind"] == "full" else f"contact.html?experience={j['trek']}&amp;dates={e(j['dates'])}#book"
        items.append(f"""{month}
<li class="tl-item {side}" data-end="{j['end']}">
  <a href="{href}" class="tl-card">
    <span class="tl-dates">{e(j['dates'])}</span>
    <span class="tl-title">{e(j['title'])}</span>
    <span class="tl-text">{e(j['text'])}</span>
    <span class="badge badge--{j['kind']}">{e(j['status'])}</span>
  </a>
</li>""")
    return f"""
<section class="section journeys" id="journeys">
  <div class="wrap narrow center">
    <p class="eyebrow">Trek calendar</p>
    <h2 class="h-display">Choose your journey</h2>
    <p class="lead">Check the dates below and find a trek that fits you. If you have different dates in mind, let us know: we may open a new trek around your preferred dates.</p>
  </div>
  <div class="wrap">
    <ol class="timeline">{''.join(items)}</ol>
    <p class="center tl-empty" hidden>New dates are coming soon — <a href="contact.html#book">ask us for your preferred dates</a>.</p>
  </div>
</section>"""


def product_card(p: dict, page_href: str) -> str:
    return f"""
<article class="card">
  <a href="{page_href}#{p['id']}" class="card-media">{img(p['img'], p['title'])}</a>
  <div class="card-body">
    <h3 class="card-title"><a href="{page_href}#{p['id']}">{e(p['title'])}</a></h3>
    <p class="card-text">{e(p['short'])}</p>
    <div class="card-foot"><span class="price">{price(p['price'])}</span>{book_link(p['id'], p['title'], 'Book', 'btn btn-small')}</div>
  </div>
</article>"""


def product_row(p: dict, flip: bool, dark: bool = False) -> str:
    facts = ""
    if p.get("facts"):
        facts = "<dl class='facts'>" + "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["facts"]) + "</dl>"
    bullets = ""
    if p.get("bullets"):
        bullets = "<ul class='ticks'>" + "".join(f"<li>{b}</li>" for b in p["bullets"]) + "</ul>"
    lead = f"<p class='row-lead'>{e(p['lead'])}</p>" if p.get("lead") else ""
    body = "".join(f"<p>{para}</p>" for para in p["body"])
    second = img(p["img2"], p["title"], "row-img2") if p.get("img2") else ""
    return f"""
<article class="row{' row--flip' if flip else ''}" id="{p['id']}">
  <div class="row-media">{img(p['img'], p['title'])}{second}</div>
  <div class="row-body">
    <h3 class="row-title">{e(p['title'])}</h3>
    <p class="price price--lg">{price(p['price'])}<span> / person</span></p>
    {lead}{body}{bullets}{facts}
    <div class="row-actions">{book_link(p['id'], p['title'])}<a class="btn btn-ghost" href="https://wa.me/{WHATSAPP}?text={e('Hello Wingh Horses! I would like information about: ' + p['title'])}" target="_blank" rel="noopener">Ask on WhatsApp</a></div>
  </div>
</article>"""


def find_us_section() -> str:
    return f"""
<section class="section find-us" id="find-us">
  <div class="wrap split split--map">
    <div>
      <p class="eyebrow">Find us</p>
      <h2 class="h-display">The ranch in Tamri</h2>
      <p class="lead">On the wild Atlantic coast, between Agadir / Taghazout and Imsouane / Essaouira.</p>
      <ul class="ticks">
        <li>On the N1 coastal road, north of Agadir and Taghazout</li>
        <li>Bus 33 from Agadir or Taghazout (10 DH), or a shared taxi (25 DH)</li>
        <li>Transfers from Agadir and Taghazout on request</li>
      </ul>
    </div>
    {map_card(RANCH['name'], RANCH['lat'], RANCH['lng'], zoom=15, tall=True)}
  </div>
</section>"""


# --------------------------------------------------------------------------- #
# Pages
# --------------------------------------------------------------------------- #

def build_index() -> None:
    trek = TREKS[0]
    body = hero(
        "European rides<br>the Moroccan way",
        "Horseback riding, treks and cinematic experiences on the wild Atlantic coast of Tamri, Morocco.",
        video=True, size="hero--full",
        cta='<div class="hero-ctas"><a class="btn btn-light" href="tours.html">Yallah ziiD</a><a class="btn btn-outline-light" href="#journeys">Trek dates</a></div>')
    body += f"""
<section class="section intro">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Our story</p>
      <h2 class="h-display">Wingh Horses</h2>
      <p class="lead"><strong>Wingh Horses</strong> was born from a simple dream of creating a place where nature, horses, and people connect in a real and peaceful way.</p>
      <p>What started with passion, curiosity, and no real background in horses slowly became a journey of learning, growing, and building unforgettable experiences along the wild Atlantic coast of Morocco.</p>
      <p>Today, Wingh Horses is more than a ranch: it's a place to slow down, feel free, create memories through every ride, and live the spirit of “<em>Hakuna Matata</em>” — no stress, just freedom, nature, and good energy.</p>
      <a class="btn btn-ghost" href="about.html">Explore now</a>
    </div>
    <div class="intro-media">{img('about-hero-ride', 'A rider on Itri, a grey Arab-Barb horse, on the Atlantic coast in Tamri')}</div>
  </div>
</section>

<section class="feature-trek">
  {img('trek-grand', 'Three riders crossing a river during a horseback trek in Morocco', 'feature-bg')}
  <div class="feature-shade"></div>
  <div class="wrap feature-inner">
    <div class="feature-copy">
      <p class="eyebrow eyebrow--light">Multi-day trek</p>
      <h2 class="h-display">Three days trek!</h2>
      <h3 class="feature-title">{e(trek['title'])}</h3>
      <p>{trek['body'][0]}</p>
      <ul class="ticks ticks--light">{''.join(f'<li>{b}</li>' for b in trek['bullets'])}</ul>
      <p class="price price--lg">{price(trek['price'])}<span> / person</span></p>
      <div class="row-actions">{book_link(trek['id'], trek['title'], 'Book this trek', 'btn btn-light')}<a class="btn btn-outline-light" href="treks.html">View all treks</a></div>
    </div>
    <a class="feature-card" href="treks.html#{trek['id']}">{img(trek['img'], 'Camp tents and 4x4 during the 3-day trek')}<span>3 days · 2 nights · valleys to ocean</span></a>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h-display">Create unforgettable memories on horseback</h2>
      <a class="link-arrow" href="tours.html">All tours</a>
    </div>
    <div class="cards">{''.join(product_card(p, 'tours.html') for p in RIDES[:3])}</div>
  </div>
</section>

<section class="section quote">
  <div class="wrap narrow center">
    <p class="big-quote">Join us and let your soul experience the Moroccan dream, where nature, freedom, and tradition meet under the open skies of Tamri.</p>
  </div>
</section>

<section class="section dark">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h-display">Photoshoots &amp; cinematic experiences</h2>
      <a class="link-arrow" href="photoshoot.html">Discover</a>
    </div>
    <div class="cards cards--3">
      {''.join(f'''<article class="card card--story"><a href="photoshoot.html#{s['id']}" class="card-media">{img(s['img2'], s['title'])}</a><div class="card-body"><h3 class="card-title">{e(s['short_title'])}</h3><p class="card-text">{e(s['short'])}</p></div></article>''' for s in [SHOOTS[2], SHOOTS[1], SHOOTS[0]])}
    </div>
  </div>
</section>

<section class="section sand">
  <div class="wrap">
    <div class="section-head">
      <h2 class="h-display">Accommodation</h2>
      <a class="link-arrow" href="stay.html">Stay in Tamri</a>
    </div>
    <div class="stay-strip">{''.join(f'<a href="stay.html#{s["id"]}" class="stay-thumb">{img(s["img"], s["title"])}<span>{e(s["title"])}</span></a>' for s in STAYS)}</div>
  </div>
</section>
{journeys_section()}
{find_us_section()}
"""
    page("index.html", "Home",
         "Wingh Horses is a horse riding ranch in Tamri, Morocco, between Agadir / Taghazout and Imsouane / Essaouira: sunset rides, beach rides, multi-day treks and cinematic photoshoots on the Atlantic coast.",
         body)


def build_tours() -> None:
    body = hero("Ride into the Moroccan dream<br>with Wingh Horses",
                "Immersive experiences through the wild landscapes of Tamri, from short discovery rides to full-day adventures, each designed to connect you with nature, the Atlantic coast, and the authentic local lifestyle.",
                image="tours-hero", cta='<a class="btn btn-light" href="#tours">See the tours</a>')
    body += marquee(["2H ride", "Sunset & BBQ", "Half-day ride", "Full-day ride", "Treks"])
    body += f"""
<section class="section" id="tours">
  <div class="wrap">
    <h2 class="h-display center">Our tours</h2>
    <nav class="chips" aria-label="Tours">{''.join(f'<a href="#{p["id"]}">{e(p["title"])}</a>' for p in RIDES)}</nav>
    {''.join(product_row(p, i % 2 == 1) for i, p in enumerate(RIDES))}
  </div>
</section>
{journeys_section()}"""
    page("tours.html", "Tours", "Horse riding tours in Tamri, Morocco: 2-hour discovery rides, sunset rides with BBQ and live music, half-day and full-day rides along the Atlantic coast.", body)


def build_treks() -> None:
    body = hero("Where every trail<br>tells a story",
                "Explore the wild beauty of Tamri on horseback, where ocean, mountains, dunes, and hidden paths come together. Our treks take you deeper into nature, far from noise and routine, and into the real rhythm of Morocco.",
                image="treks-hero", cta='<a class="btn btn-light" href="#treks">See the treks</a>')
    body += marquee(["Treks", "2 days", "3 days", "7 days"])
    body += f"""
<section class="section" id="treks">
  <div class="wrap">
    <h2 class="h-display center">Our treks</h2>
    {''.join(product_row(p, i % 2 == 1) for i, p in enumerate(TREKS))}
  </div>
</section>
{journeys_section()}"""
    page("treks.html", "Treks", "Multi-day horseback treks from Tamri, Morocco: 2-day, 3-day and the 7-day Grand Journey across the Atlantic coast, mountains and desert.", body)


def build_photoshoot() -> None:
    body = hero("Photoshoots &amp;<br>cinematic experiences",
                "Telling stories, capturing emotions, and creating memories that feel alive forever.",
                image="photo-fire-2", cta='<a class="btn btn-light" href="#experiences">See the experiences</a>')
    body += f"""
<section class="section">
  <div class="wrap split">
    <div>
      <p class="eyebrow">Behind the camera</p>
      <h2 class="h-display">A cinematographer's eye</h2>
      <p class="lead">At Wingh Horses, photography and filmmaking are more than just taking pictures: they are about telling stories, capturing emotions, and creating memories that feel alive forever.</p>
      <p>The founder of Wingh Horses, Youssef, is a cinematographer and director of photography with more than 10 years of experience in documentaries, commercials, television programs, and cinematic productions for Moroccan TV and the cinema industry.</p>
      <p>His work includes documentaries about the Atlantic coast, Moroccan culture, surf communities, traditional music, and local stories, as well as commercial and promotional content for brands, tourism experiences, and lifestyle projects. His visual style is deeply inspired by natural light, movement, emotions, and the connection between humans and nature.</p>
      <p>Today, Wingh Horses combines this cinematic background with the world of horses to create unique visual experiences where adventure, storytelling, and authenticity meet. <strong>Yallaaah!</strong></p>
    </div>
    <div class="intro-media">{img('photo-hero', 'A film crew setting up a professional camera indoors')}</div>
  </div>
</section>
<section class="section sand" id="experiences">
  <div class="wrap">
    {''.join(product_row(s, i % 2 == 1) for i, s in enumerate(SHOOTS))}
  </div>
</section>"""
    page("photoshoot.html", "Photoshoot", "Cinematic photoshoots with horses in Tamri, Morocco: bareback sessions, galloping with fire, weddings with horses and intimate ground portraits.", body)


def build_stay() -> None:
    body = hero("Stay in Tamri",
                "Nestled between the Atlantic Ocean, golden dunes, and the famous Banana Valley, Tamri is one of Morocco's hidden gems. Hakuna Matata — slow down and enjoy the journey.",
                image="stay-hero", cta='<a class="btn btn-light" href="#stays">Our accommodations</a>')
    rows = []
    for i, s in enumerate(STAYS):
        rows.append(f"""
<article class="stay{' stay--alt' if i % 2 else ''}" id="{s['id']}">
  <div class="wrap stay-grid">
    <div class="stay-media">{img(s['img'], s['title'])}</div>
    <div class="stay-body">
      <h3 class="row-title">{e(s['title'])}</h3>
      <p class="row-lead">{e(s['lead'])}</p>
      {''.join(f'<p>{p}</p>' for p in s['body'])}
      <p class="stay-where">{ICONS['pin']}<span>{s['where']}</span></p>
      {book_link(s['id'], s['title'], 'Ask for availability', 'btn btn-small')}
    </div>
    <div class="stay-map">{map_card(s['title'], s['lat'], s['lng'], zoom=14)}</div>
  </div>
</article>""")
    body += f"""
<section class="section" id="stays">
  <div class="wrap narrow center">
    <h2 class="h-display">Our accommodations</h2>
    <p class="lead">At <strong>Wingh Horses</strong>, where you stay is part of the adventure.</p>
    <p>We carefully select accommodations that reflect the spirit of Tamri: authentic, peaceful, connected to nature, and far from the crowds. Whether you dream of waking up to the sound of the Atlantic Ocean, spending a night under the stars, or experiencing local life in a traditional setting, each stay is designed to complement your journey.</p>
    <p>More than a place to sleep, our accommodations are an invitation to slow down, disconnect from everyday life, and fully embrace the rhythm of Tamri.</p>
  </div>
</section>
{''.join(rows)}"""
    page("stay.html", "Stay in Tamri", "Accommodation in Tamri, Morocco: apartments, domes in Timlalin, the fishermen's house above the ocean and rooms in the Banana Valley, close to the Wingh Horses ranch.", body)


def build_about() -> None:
    horses = "".join(f"""
<article class="horse">
  <div class="horse-media">{img(img_name, name + ' — ' + (breed or 'horse'))}</div>
  <h3>{e(name)}</h3>
  <p class="horse-meta">{' · '.join(x for x in (breed, age) if x)}</p>
  <p>{e(text)}</p>
</article>""" for name, breed, age, img_name, text in HORSES)
    body = f"""
<section class="section page-top">
  <div class="wrap split split--top">
    <div>
      <h1 class="h-hello">Hello,</h1>
      <p class="lead">My name is <strong>Youssef</strong>, owner of Wingh Horses, and I'm a cinematographer. My story started during a documentary shoot in the north of Morocco, where I fell in love with horses: their energy, their freedom, and the connection they create with people and nature.</p>
      <p>When I came back home, I decided to follow a dream that at the time felt almost impossible: building my own horse riding project from nothing. I started building the ranches myself, step by step. Soon after, I bought my first horses with absolutely zero knowledge about horses or riding. Everything became a journey of self-learning, patience, mistakes, and growth. My friends shared their experience with me, my family supported me through every difficult step, and little by little, this dream started becoming reality.</p>
      <p>Today, after more than a year of trusting the process, learning every day, and growing with the horses, many people who ride with us ask me if I was born around horses. The truth is: everything here was built through passion, hard work, and belief.</p>
      <p>At <strong>Wingh Horses</strong> in Tamri, riding is not about speed or performance. It's about slowing down, connecting with nature, meeting locals, discovering the beauty of the Atlantic coast, and sharing a real human experience. Every ride also tells part of my story: the story of a Moroccan boy who decided to start from nothing and build a life around freedom, horses, and meaningful connections.</p>
    </div>
    <div class="about-media">
      {img('about-youssef', 'Youssef with a grey horse at the ranch', eager=True)}
      {img('about-beach', 'Two riders on horseback on a beach')}
    </div>
  </div>
</section>
<section class="section sand" id="horses">
  <div class="wrap">
    <h2 class="h-display">Meet our horses</h2>
    <div class="horses">{horses}</div>
  </div>
</section>
<section class="section cta-band">
  <div class="wrap split split--center">
    <h2 class="h-display">Ready to join us for an unforgettable experience?</h2>
    <div class="row-actions"><a class="btn" href="contact.html#book">Book your experience</a><a class="btn btn-ghost" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">WhatsApp us</a></div>
  </div>
</section>"""
    page("about.html", "About", "Meet Youssef, the cinematographer who built Wingh Horses from nothing in Tamri, Morocco, and meet our horses: Napoleon, Itri, Ice, Alca-Hill and Philibert.", body, hero=False)


def build_contact() -> None:
    options = ['<option value="">Choose an experience (optional)</option>']
    for group, items in (("Tours", RIDES), ("Treks", TREKS), ("Photoshoots", SHOOTS), ("Stay", STAYS)):
        options.append(f'<optgroup label="{group}">' + "".join(
            f'<option value="{p["id"]}">{e(p["title"])}</option>' for p in items) + "</optgroup>")
    body = f"""
<section class="section page-top" id="book">
  <div class="wrap split split--top">
    <div>
      <h1 class="h-display h-page">Book your experience.<br>Ride the Moroccan dream.</h1>
      <p class="lead">Fill out the form and connect with the Wingh Horses team. Together, we'll create an unforgettable experience and guide you through the wild beauty of Tamri, where horses, nature, and freedom come together.</p>
      <form class="book-form" id="book-form" novalidate>
        <div class="field-row">
          <label>First name<input name="first" autocomplete="given-name" required></label>
          <label>Last name<input name="last" autocomplete="family-name" required></label>
        </div>
        <label>Experience<select name="experience">{''.join(options)}</select></label>
        <div class="field-row">
          <label>Preferred date<input type="date" name="date"></label>
          <label>Riders<input type="number" name="riders" min="1" max="20" value="1"></label>
        </div>
        <label>Riding experience
          <select name="level"><option>Never ridden</option><option>Beginner (a few rides)</option><option>Intermediate (walk, trot, canter)</option><option>Advanced / confident at gallop</option></select>
        </label>
        <label>Message<textarea name="message" rows="4" placeholder="Tell us about your plans, how regularly you ride, if you need transportation…"></textarea></label>
        <p class="form-help">Sending opens WhatsApp with your request ready to send to +212 785 644 200.</p>
        <div class="row-actions"><button class="btn" type="submit">{ICONS['whatsapp']} Send on WhatsApp</button></div>
        <p class="form-error" role="alert" hidden>Please add your first and last name.</p>
      </form>
    </div>
    <div class="contact-media">{img('contact-ride', 'A rider on a grey horse above the ocean in Tamri', eager=True)}</div>
  </div>
</section>
{find_us_section()}
{journeys_section()}"""
    page("contact.html", "Contact & booking", "Book a horse ride, trek or photoshoot with Wingh Horses in Tamri, Morocco. Contact us on WhatsApp and find the ranch's exact GPS location.", body, hero=False)


def build_faq() -> None:
    items = "".join(f"""
<details class="faq-item"{' open' if i == 0 else ''}>
  <summary><span>{e(q)}</span><i aria-hidden="true"></i></summary>
  <div class="faq-answer">{a.format(lat=f"{RANCH['lat']:.6f}", lng=f"{RANCH['lng']:.6f}")}</div>
</details>""" for i, (q, a) in enumerate(FAQ))
    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a.format(lat=RANCH['lat'], lng=RANCH['lng'])}}
        for q, a in FAQ]}
    body = f"""
<section class="section page-top faq-page">
  <div class="wrap faq-wrap">
    <div class="faq-intro">
      <p class="eyebrow">Good to know</p>
      <h1 class="h-display h-page">Frequently asked questions</h1>
      <p class="lead">Everything you need to prepare your ride in Tamri. Can't find your answer?</p>
      <a class="btn btn-small" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{ICONS['whatsapp']} Ask us on WhatsApp</a>
    </div>
    <div class="faq-list">{items}</div>
  </div>
</section>"""
    page("faq.html", "FAQ", "Frequently asked questions about riding with Wingh Horses in Tamri, Morocco: levels, what to wear, how to get to the ranch, booking and horse welfare.", body, hero=False,
         extra_head=f'<script type="application/ld+json">{json.dumps(faq_ld)}</script>')


def build_404() -> None:
    body = """
<section class="section page-top center">
  <div class="wrap narrow">
    <h1 class="h-display h-page">Lost on the trail?</h1>
    <p class="lead">This page doesn't exist (anymore). Let's get you back to the ranch.</p>
    <a class="btn" href="index.html">Back to home</a>
  </div>
</section>"""
    page("404.html", "Page not found", "Page not found.", body, hero=False)


def main() -> None:
    OUT.mkdir(exist_ok=True)
    for build in (build_index, build_tours, build_treks, build_photoshoot, build_stay,
                  build_about, build_contact, build_faq, build_404):
        build()
    print("Built", sorted(p.name for p in OUT.glob("*.html")))


if __name__ == "__main__":
    main()
