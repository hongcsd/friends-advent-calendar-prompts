#!/usr/bin/env python3
"""Generate clean UTF-8 CC BY 4.0 datasets for friends-advent-calendar-prompts."""
import csv
import json
from pathlib import Path

BASE = Path("/Users/hongmacperson/Documents/develop/ourfriendsadvent.com/open-data/friends-advent-calendar-prompts")
DATA = BASE / "data"
DATA.mkdir(parents=True, exist_ok=True)

# 120 concise, human-sounding advent notes <= 200 chars across 6 categories (20 each)
RAW_NOTES = [
    # 1. gratitude (20)
    ("gratitude", "warm", True, "You are the first person I want to text when something tiny and ridiculous happens. Thank you for making ordinary Tuesdays feel lighter."),
    ("gratitude", "warm", True, "Still grateful for the way you showed up this year without making it a big production. Quiet loyalty is rare."),
    ("gratitude", "warm", False, "Thank you for never judging my half-baked 1 a.m. voice notes and always replying like they are breaking news."),
    ("gratitude", "warm", True, "Your laugh immediately lowers the blood pressure of every room you walk into. Never change it."),
    ("gratitude", "warm", True, "You listen to understand, not just to wait for your turn to talk. That is my favorite thing about you."),
    ("gratitude", "warm", False, "If this year had an MVP award for keeping our group chat alive and sane, it would have your name engraved on it."),
    ("gratitude", "warm", True, "Thank you for remembering the small details—my coffee order, my big days, and when I actually just need a distraction."),
    ("gratitude", "warm", True, "You make people feel welcome in under thirty seconds. Watching you do that all year has been a quiet masterclass."),
    ("gratitude", "warm", False, "I owe you at least four coffees for all the times you talked me off a ledge with two calm sentences."),
    ("gratitude", "warm", True, "Grateful we can sit in complete silence for twenty minutes and neither of us feels the need to fill it."),
    ("gratitude", "warm", True, "You celebrate other people's wins like they are your own. That kind of generosity sticks with everyone around you."),
    ("gratitude", "warm", False, "Thank you for always giving me the honest answer instead of the easy one, even when I needed a minute to hear it."),
    ("gratitude", "warm", True, "Every season of my life has been noticeably better since you joined the cast. Happy December."),
    ("gratitude", "warm", True, "You somehow know the exact difference between when I want advice and when I just want you to agree with me."),
    ("gratitude", "warm", False, "Thank you for being my default plus-one for errands, bad movies, and last-minute food runs."),
    ("gratitude", "warm", True, "I hope you know how many people feel calmer the second they see your name pop up on their screen."),
    ("gratitude", "warm", True, "You worked harder this year than you give yourself credit for. Take today as proof that someone noticed."),
    ("gratitude", "warm", False, "Thanks for never letting a busy month turn into a silent year. Your random check-ins mean everything."),
    ("gratitude", "warm", True, "You turn boring afternoons into stories we still tell three winters later. Thank you for being you."),
    ("gratitude", "warm", True, "Here is your official reminder that you are deeply appreciated by more people than you think."),

    # 2. inside-jokes (20)
    ("inside-jokes", "funny", False, "Reminder: I still have the receipt for that time you insisted we did not need directions. We walked 40 minutes in circles."),
    ("inside-jokes", "funny", True, "I am legally obligated to mention your iconic snack hoarding habit at least once before New Year's."),
    ("inside-jokes", "funny", False, "Friendly December check-in: have you finally finished that hobby you bought $120 of supplies for in March?"),
    ("inside-jokes", "funny", True, "If we ever get stranded on a desert island, I am putting you in charge of playlists and banning you from map reading."),
    ("inside-jokes", "funny", False, "Your ability to say 'I am five minutes away' while still wearing a towel deserves Olympic recognition."),
    ("inside-jokes", "funny", True, "Still thinking about the time you tried to look chill after tripping over absolutely nothing. 10/10 recovery."),
    ("inside-jokes", "funny", False, "Every time I hear that one song in a grocery store, I immediately think of our worst karaoke night."),
    ("inside-jokes", "funny", True, "This door contains one free pass to say 'I told you so' at any point next year. Spend it wisely."),
    ("inside-jokes", "funny", False, "I admire your confidence when ordering the spiciest item on the menu and immediately regretting it."),
    ("inside-jokes", "funny", True, "Just a Secret Friend checking if you have closed any of your 74 open browser tabs yet."),
    ("inside-jokes", "funny", False, "Next time you say 'quick coffee', I am blocking off three hours on my calendar like a seasoned professional."),
    ("inside-jokes", "funny", True, "You are the only person I know who can turn a two-minute story into a gripping three-part documentary."),
    ("inside-jokes", "funny", False, "My favorite genre of thriller is watching you try to keep a surprise for more than six hours."),
    ("inside-jokes", "funny", True, "Official forecast for today: 90% chance you forget where you put your phone while holding it."),
    ("inside-jokes", "funny", False, "We still need to apologize to the waiter who watched us debate dessert for twenty-five straight minutes."),
    ("inside-jokes", "funny", True, "If overthinking burned calories, you would be training for a marathon right now. Breathe and eat a cookie."),
    ("inside-jokes", "funny", False, "This note is redeemable for one completely unhinged rant with zero pushback from me."),
    ("inside-jokes", "funny", True, "Still impressed by how fast you can adopt a brand-new catchphrase and make the entire friend group say it."),
    ("inside-jokes", "funny", False, "Remember when we swore we would go to bed early on that trip? Neither do I."),
    ("inside-jokes", "funny", True, "May your December coffee be hot, your Wi-Fi be fast, and your screenshots stay safely in the right chat."),

    # 3. long-distance (20)
    ("long-distance", "warm", False, "Different zip codes, same exact wavelength. Counting down until we are sitting at the same table again."),
    ("long-distance", "warm", True, "Even from miles away, you still feel like my next-door neighbor. Raising a mug to you this morning."),
    ("long-distance", "warm", False, "Time zones are rude, but our 3 a.m. cross-country text threads are elite. Miss you tons."),
    ("long-distance", "warm", True, "Next time we are in the same city, first round of coffee and pastries is completely on me."),
    ("long-distance", "warm", False, "I walked past a place today that looked 100% like your vibe and instantly wished you were here to see it."),
    ("long-distance", "warm", True, "Distance changed our frequency, never our closeness. Pick up right where we left off whenever you call."),
    ("long-distance", "warm", False, "Putting it in writing behind this door: we are booking a real weekend catch-up before next summer."),
    ("long-distance", "warm", True, "Sending you a warm winter hug across the map. Open the window—if it's freezing, that's my weather arriving."),
    ("long-distance", "warm", False, "I still save the best memes all week just so I can drop them in your inbox on Sunday morning."),
    ("long-distance", "warm", True, "No matter how many miles sit between us, you are still on my emergency contact list for good news."),
    ("long-distance", "warm", False, "Missing our unplanned Friday dinners. Let's do a video call with takeout next week—my treat on picking the movie."),
    ("long-distance", "warm", True, "Some friendships survive distance effortlessly because the foundation was built right. Ours is proof."),
    ("long-distance", "warm", False, "Whenever I land in your time zone, I expect the full local tour and at least one questionable bakery stop."),
    ("long-distance", "warm", True, "Thinking of you from afar today. Hope your morning starts slow and warm."),
    ("long-distance", "warm", False, "Even a five-minute voice note from you feels like hanging out on the couch for an afternoon."),
    ("long-distance", "warm", True, "Miles apart does not mean out of mind. You are part of my favorite memories from every single year."),
    ("long-distance", "warm", False, "I still recommend your favorite spots in my city like you live right around the corner."),
    ("long-distance", "warm", True, "Here is to fewer airport goodbyes and more overlapping calendars in the new year."),
    ("long-distance", "warm", False, "Text me a photo of whatever mug you are drinking out of today—pretending we are having breakfast together."),
    ("long-distance", "warm", True, "Geography really tried to slow this friendship down and failed completely."),

    # 4. mini-challenges (20)
    ("mini-challenges", "playful", True, "Today's tiny mission: buy yourself the slightly nicer coffee or treat without checking the price twice."),
    ("mini-challenges", "playful", True, "December dare: step outside for 10 minutes with zero podcasts, zero scrolling, just winter air."),
    ("mini-challenges", "playful", False, "Send the group chat the very last photo in your camera roll with zero context. Rules are rules."),
    ("mini-challenges", "playful", True, "Put on the song you were most obsessed with in 2018 and play it at full volume while making breakfast."),
    ("mini-challenges", "playful", True, "Drink a full glass of water right now and drop your shoulders away from your ears. You're welcome."),
    ("mini-challenges", "playful", False, "Text me one tiny thing you are weirdly proud of from this year—no humblebrags, full credit."),
    ("mini-challenges", "playful", True, "Tonight's assignment: go to bed 30 minutes earlier than usual with your phone charging across the room."),
    ("mini-challenges", "playful", True, "Take a photo of the coziest light you see today—a lamp, sunset, or street glow—and save it in a December folder."),
    ("mini-challenges", "playful", False, "Pick one restaurant we have never tried and drop the name in chat. Next hangout is officially decided."),
    ("mini-challenges", "playful", True, "Write down three things from this year you do NOT want to carry into January, then throw the paper away."),
    ("mini-challenges", "playful", True, "Compliment a stranger today—jacket, dog, haircut, anything. Watch how fast their whole face lights up."),
    ("mini-challenges", "playful", False, "Reply to whoever you think wrote this door with your honest guess. Winner gets bragging rights."),
    ("mini-challenges", "playful", True, "Make yourself a warm drink and read ten pages of anything that is not a work email."),
    ("mini-challenges", "playful", True, "Delete 15 blurry screenshots from your phone right now. Tiny digital reset for December."),
    ("mini-challenges", "playful", False, "Send a 10-second voice note rating your week so far on a scale of 'burnt toast' to 'fresh croissant'."),
    ("mini-challenges", "playful", True, "Do one small task you have been putting off for three weeks. It takes four minutes; go crush it."),
    ("mini-challenges", "playful", True, "Cook or order your ultimate comfort meal tonight—zero guilt, maximum coziness."),
    ("mini-challenges", "playful", False, "Drop your top 3 songs of the year in our chat today so I can steal at least one."),
    ("mini-challenges", "playful", True, "Look back at photos from January and notice how much you survived and outgrew since then."),
    ("mini-challenges", "playful", True, "Take five slow breaths before opening your first work app today. Calendar owner's privilege."),

    # 5. nostalgia (20)
    ("nostalgia", "reflective", False, "Remember our very first hangout? I had no idea we would still be laughing about life years later."),
    ("nostalgia", "reflective", True, "One of my favorite memories of this year was just walking and talking with you until it got dark."),
    ("nostalgia", "reflective", False, "Still cannot believe how chaotic that weekend trip was—and I would book the exact same mess all over again."),
    ("nostalgia", "reflective", True, "Every winter reminds me of the quiet conversations we had when things felt uncertain. Look how far we came."),
    ("nostalgia", "reflective", False, "I found an old photo of us from three years ago and immediately smiled. We looked so clueless and happy."),
    ("nostalgia", "reflective", True, "Funny how the best nights are never the expensive planned ones—they're always the kitchen-floor talks at midnight."),
    ("nostalgia", "reflective", False, "Still grateful for the day our paths randomly crossed. Best plot twist in my personal timeline."),
    ("nostalgia", "reflective", True, "I hope twenty years from now we are still retelling the same five stories and laughing just as hard."),
    ("nostalgia", "reflective", False, "Remember when we thought our biggest problem was figuring out where to eat? Good times."),
    ("nostalgia", "reflective", True, "You have seen me through at least three different haircuts and two career pivots. True hall-of-fame friend."),
    ("nostalgia", "reflective", False, "That late-night drive with the windows cracked and the playlist on shuffle still lives rent-free in my head."),
    ("nostalgia", "reflective", True, "Looking back on this year, every highlight reel moment had your voice somewhere in the background."),
    ("nostalgia", "reflective", False, "We have collected enough ridiculous memories to write a sitcom nobody would believe is based on real events."),
    ("nostalgia", "reflective", True, "Thank you for keeping our old traditions alive even when everyone's schedules got twice as busy."),
    ("nostalgia", "reflective", False, "Still remember how hard we laughed when everything went wrong on that outing and we just rolled with it."),
    ("nostalgia", "reflective", True, "Some friendships fade when a chapter ends; ours just keeps getting better sequels."),
    ("nostalgia", "reflective", False, "I still remember the exact pep talk you gave me when I almost chickened out. Changed my whole year."),
    ("nostalgia", "reflective", True, "May next year bring us just as many unscheduled afternoons that turn into core memories."),
    ("nostalgia", "reflective", False, "From our earliest coffee chats to right now, you have stayed 100% genuine the whole way through."),
    ("nostalgia", "reflective", True, "Here is a toast to the version of us from five years ago—they would be so proud of who you are today."),

    # 6. anonymous-compliments (20)
    ("anonymous-compliments", "secret", True, "Secret Friend note: you have the best taste in music, clothes, and small details in the entire group."),
    ("anonymous-compliments", "secret", True, "You probably do not realize how often people quote your advice when you are not in the room."),
    ("anonymous-compliments", "secret", True, "From an anonymous admirer in your circle: your quiet kindness is the glue that holds people together."),
    ("anonymous-compliments", "secret", True, "Guess who? Just someone who thinks you are way braver and smarter than you give yourself credit for."),
    ("anonymous-compliments", "secret", True, "Secret truth: whenever I see you are invited to a gathering, my RSVP immediately flips from maybe to yes."),
    ("anonymous-compliments", "secret", True, "You have a rare gift for making awkward newcomers feel like old friends within five minutes."),
    ("anonymous-compliments", "secret", True, "Anonymous reminder: your energy is genuinely contagious—in the calm, warm, best possible way."),
    ("anonymous-compliments", "secret", True, "Someone in your friend group secretly looks up to how steady you stay when things get stressful."),
    ("anonymous-compliments", "secret", True, "No name attached, just pure truth: you are effortlessly funny without ever being mean."),
    ("anonymous-compliments", "secret", True, "Secret note: the way you remember small things people mention once makes everyone feel truly seen."),
    ("anonymous-compliments", "secret", True, "You bring out the most honest, relaxed version of everyone around you. Do not underestimate that superpower."),
    ("anonymous-compliments", "secret", True, "Anonymous compliment: your creative instincts are sharp—trust them more next year."),
    ("anonymous-compliments", "secret", True, "Signed Secret Friend: if there were a prize for most reliable human in December, you would sweep it."),
    ("anonymous-compliments", "secret", True, "You have a way of lighting up a room without trying to be the loudest person in it."),
    ("anonymous-compliments", "secret", True, "Just a secret door to say: watching you grow this year has quietly inspired more of us than you know."),
    ("anonymous-compliments", "secret", True, "Mystery friend check-in: you deserve the same patience and warmth you hand out so freely to everyone else."),
    ("anonymous-compliments", "secret", True, "Secret fan club update: membership is thriving, and we are all rooting for your biggest goal next year."),
    ("anonymous-compliments", "secret", True, "You make hard conversations feel safe and ordinary days feel worth showing up for."),
    ("anonymous-compliments", "secret", True, "No clue who wrote this? Good. Just accept the compliment: you are one of the best people I know."),
    ("anonymous-compliments", "secret", True, "Final secret message: whatever you are doubting right now, you are way more ready than you think."),
]

rows = []
for idx, (cat, tone, anon, text) in enumerate(RAW_NOTES, start=1):
    assert len(text) <= 200, f"Note {idx} too long ({len(text)}): {text}"
    rows.append({
        "id": f"note-{idx:03d}",
        "category": cat,
        "tone": tone,
        "char_count": len(text),
        "anonymous_friendly": "true" if anon else "false",
        "prompt_text": text,
    })

csv_path = DATA / "friends-advent-calendar-notes-2026.csv"
with csv_path.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["id", "category", "tone", "char_count", "anonymous_friendly", "prompt_text"])
    w.writeheader()
    w.writerows(rows)

json_path = DATA / "friends-advent-calendar-notes-2026.json"
json_path.write_text(json.dumps({
    "dataset": "friends-advent-calendar-notes-2026",
    "license": "CC-BY-4.0",
    "updated": "2026-12-02",
    "max_char_limit": 200,
    "source_url": "https://ourfriendsadvent.com/ideas",
    "count": len(rows),
    "items": rows,
}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

# Tool comparison dataset (publicly verifiable facts as of 2026-12-02)
TOOLS = [
    {
        "tool_name": "OurFriendsAdvent",
        "url": "https://ourfriendsadvent.com/",
        "multi_friend_fill": "Yes (each friend fills up to 3 of 24 doors via one share link)",
        "no_login_required": "Yes (password-free browser token)",
        "free_tier": "Yes (full 24-door calendar, Story card PNG, .ics reminders)",
        "paid_option": "Optional $4.99 one-time Gilded upgrade (no subscription)",
        "anonymous_notes": "Yes (Secret Friend toggle)",
        "server_spoiler_lock": "Yes (notes hidden on server until Dec 1-24 date)",
        "verified_date": "2026-12-02",
    },
    {
        "tool_name": "AdventWithFriends",
        "url": "https://adventwithfriends.com/",
        "multi_friend_fill": "Yes (friends fill doors via shared invite link)",
        "no_login_required": "Browser-based flow",
        "free_tier": "Yes (free core calendar)",
        "paid_option": "Varies by seasonal upgrades",
        "anonymous_notes": "Optional friend attribution",
        "server_spoiler_lock": "Date-based unlock in December",
        "verified_date": "2026-12-02",
    },
    {
        "tool_name": "AdventMyFriend",
        "url": "https://adventmyfriend.com/",
        "multi_friend_fill": "No (single creator fills all 24 doors for one recipient)",
        "no_login_required": "Yes (email/link creation)",
        "free_tier": "Yes (ad-supported free calendars)",
        "paid_option": "Optional paid customization",
        "anonymous_notes": "Single sender model",
        "server_spoiler_lock": "Date-based door unlock",
        "verified_date": "2026-12-02",
    },
    {
        "tool_name": "MyAdvent",
        "url": "https://www.myadvent.net/",
        "multi_friend_fill": "No (single creator builds calendar with photos/videos/voice)",
        "no_login_required": "Email verification for editing",
        "free_tier": "Yes (free personal calendars with ads)",
        "paid_option": "Paid ad-free / business tiers",
        "anonymous_notes": "Single sender model",
        "server_spoiler_lock": "Date-based unlock",
        "verified_date": "2026-12-02",
    },
    {
        "tool_name": "Tuerchen",
        "url": "https://tuerchen.com/",
        "multi_friend_fill": "Single creator / team admin model",
        "no_login_required": "Account required for full management",
        "free_tier": "Limited free personal tier",
        "paid_option": "Paid personal & business plans",
        "anonymous_notes": "Admin-managed content",
        "server_spoiler_lock": "Date-based unlock",
        "verified_date": "2026-12-02",
    },
]

tools_csv = DATA / "online-advent-calendar-tools-2026.csv"
with tools_csv.open("w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(TOOLS[0].keys()))
    w.writeheader()
    w.writerows(TOOLS)

print(f"Generated {len(rows)} notes (max len={max(r['char_count'] for r in rows)}) and {len(TOOLS)} tool rows.")
