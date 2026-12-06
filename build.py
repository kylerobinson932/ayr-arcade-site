# Builds the static pages from one shared layout. Run: python3 build.py
EMAIL = 'kylerobinson932@gmail.com'
UPDATED = '1 December 2026'
LOGO = '''<svg width="36" height="36" viewBox="0 0 12 12" shape-rendering="crispEdges" aria-hidden="true"><rect x="5" y="1" width="2" height="2" fill="#c8283a"/><rect x="4" y="2" width="4" height="2" fill="#c8283a"/><rect x="5" y="4" width="2" height="4" fill="#b8a690"/><rect x="2" y="8" width="8" height="3" fill="#e8c23a"/><rect x="3" y="9" width="1" height="1" fill="#120d0b"/><rect x="8" y="9" width="1" height="1" fill="#c8283a"/></svg>'''
FAV = "data:image/svg+xml," + LOGO.replace('"', "'").replace('#', '%23').replace('<svg width=\'36\' height=\'36\'', '<svg xmlns=\'http://www.w3.org/2000/svg\'')

def page(name, title, desc, body):
    nav = ''.join(f'<a href="{href}"{" class=on" if href == name else ""}>{label}</a>' for href, label in [('index.html', 'Apps'), ('support.html', 'Support'), ('privacy.html', 'Privacy')])
    html = f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="icon" href="{FAV}">
<link rel="stylesheet" href="assets/font.css">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<header><div class="wrap"><a class="brand" href="index.html">{LOGO}<b>AYR ARCADE</b></a><nav>{nav}</nav></div></header>
<main class="wrap">
{body}
</main>
<footer><div class="wrap"><span>Ayr Arcade · made in Ayrshire, Scotland</span><span><a href="mailto:{EMAIL}">{EMAIL}</a></span></div></footer>
</body>
</html>
'''
    open(name, 'w').write(html)

APPS = [
  ('glen-gallop', 'Glen Gallop', 'Coming soon', 'An old-school arcade horse race. Ride through the glens, dodge the mud, use your items and win the Bronze, Silver and Gold Cups against rival jockeys. Plays offline, no ads.'),
  ('red-thistle', 'Red Thistle', 'In development', 'Classic base-building strategy in the style of the 90s greats. Harvest ore, build your army and take down the Iron Pact across an 8-mission campaign and random skirmish maps. Fully offline, no raids, no timers, no ads.'),
  ('tally-up', 'Tally Up', 'In development', 'Simple money tracking for side hustles and home. Import your bank files, tag spending, see your bills and renewals, and know what to set aside for tax. Everything stays on your phone.'),
  ('quote-sorted', 'Quote Sorted', 'In development', 'Quotes and invoices for trades and makers. Price a job or a handmade order properly, send a smart PDF quote, chase it, then invoice the deposit and the rest. No subscription, no account.'),
  ('brain-dump', 'Brain Dump', 'In development', 'A gentle to-do list for busy, ADHD-style brains. Empty your head, sort it later, then just do one thing with a focus timer and tiny steps. Missed tasks quietly move to today. No account, no ads.'),
  ('mileage-log', 'Mileage Log', 'In development', 'Log your business miles in seconds and see what you can claim at HMRC approved mileage rates. Regular trips in one tap, tax year totals and a spreadsheet for your accountant. No account, no tracking.'),
  ('feed-and-nap', 'Feed &amp; Nap', 'In development', 'A calm baby log for UK parents. One-tap feeds, nappies and sleep, a feed timer that remembers which side is next, a dark night mode, and your baby\u2019s vaccinations and health visitor checks. No account, no ads.'),
  ('horse-care', 'Horse Care', 'In development', "Farrier, worming, jabs, dentist, vet and rides. Every horse's care in one place, with a gentle reminder when the next visit is due. No account, no ads."),
  ('farrier-diary', 'Farrier Diary', 'In development', "A simple booking diary for farriers. Visits by yard with a job for each horse, every horse's shoeing cycle tracked, who's due, who owes you, and text reminders. No account, no ads."),
  ('pt-diary', 'PT Diary', 'In development', "A simple booking diary for personal trainers. Sessions with weekly repeats, packs that count down, check-ins for clients running low or gone quiet, progress and money owed. No account, no ads."),
  ('job-diary', 'Job Diary', 'In development', "A job diary for trades. Every job from enquiry to final payment, multi-day bookings, quotes to chase, deposits, materials and who still owes you. No account, no ads."),
  ('subs-tracker', 'Subs Tracker', 'In development', "Every subscription and bill in one place, what they really cost a year, payments coming up and a reminder before each one, including free trials. No bank login, no account."),
  ('countdown', 'Countdown', 'In development', "Count down the days to holidays, birthdays, Christmas and the big day, with a home screen widget that ticks down on its own. Sleeps, weeks and working days too. No account, no ads."),
  ('tartan-sort', 'Tartan Sort', 'In development', "A calm colour sort puzzle. Sort the tartan buttons, one colour to a bobbin. Hundreds of solver-checked levels and a new daily puzzle. No ads, no timers, no lives."),
  ('daily-arrows', 'Daily Arrows', 'In development', "A tap-away arrow puzzle. Send each arrow flying off the board in the right order. A new daily puzzle for everyone, endless levels, no ads, no timers, no lives."),
  ('wild-haggis', 'Wild Haggis', 'In development', "A one-tap retro platformer. Help Hamish the wild haggis hop, spin and wall-kick his way home across five Scottish levels. Medals, ghosts, a wardrobe of tartans. No ads, no lives."),
  ('fitba-legends', 'Fitba Legends', 'In development', "Take a wee Scottish club from the Lowland League to the Premiership. Play every big moment: pass, shoot, save and win it on penalties. No card packs, no buying players."),
]

cards = ''.join(f'''
<article class="app" id="{slug}"><img src="assets/{slug}.png" alt="{name} app icon" width="96" height="96">
<div><h2>{name}<span class="tag">{status}</span></h2><p>{text}</p>
<div class="links"><a href="support.html#{slug}">Support</a><a href="privacy.html#{slug}">Privacy</a></div></div></article>''' for slug, name, status, text in APPS)

page('index.html', 'Ayr Arcade · small, honest apps and games', 'Ayr Arcade makes small, honest iPhone and iPad apps and games. No ads, no tracking, no pay to win.', f'''
<section class="hero"><h1>SMALL APPS.<br>HONEST GAMES.</h1>
<p>Ayr Arcade makes iPhone and iPad games and apps that are fun and useful, and that respect you. Pay once if you want the extras, then just enjoy it.</p>
<ul class="promise"><li>No ads</li><li>No tracking</li><li>No pay to win</li><li>Works offline</li></ul></section>
<section class="apps">{cards}
</section>''')

def faq(items):
    return ''.join(f'<h3>{q}</h3><p>{a}</p>' for q, a in items)

mail = lambda app: f'mailto:{EMAIL}?subject={app.replace(" ", "%20")}%20support'

page('support.html', 'Support · Ayr Arcade', 'Help and support for Ayr Arcade apps and games.', f'''
<section class="doc"><h1>SUPPORT</h1><p class="updated">Need a hand? Check the answers below, or email us and we'll get back to you, usually within two working days.</p>
<div class="card"><b>Contact</b><br><a class="button" href="mailto:{EMAIL}">Email {EMAIL}</a><br><small>Please tell us which app, your iPhone or iPad model, and what happened.</small></div>

<h2 id="glen-gallop">GLEN GALLOP</h2>
{faq([
 ('My progress has gone', 'Glen Gallop saves on your device, with a backup copy inside the app. Deleting the app removes your saves. If you reinstall and your progress is missing, email us and we will help.'),
 ('A race feels too hard', 'Bronze is the easiest cup. Upgrading your horse in the tack shop and using items at the right moment makes a big difference. If you lose a few races in a row, the game eases off a little.'),
 ('Can I restore a purchase?', 'If you bought an extra on a new device, use Restore Purchases in the game. Purchases are handled by Apple, so refunds are requested through Apple at reportaproblem.apple.com.'),
])}
<a class="button" href="{mail('Glen Gallop')}">Email about Glen Gallop</a>

<h2 id="red-thistle">RED THISTLE</h2>
{faq([
 ('How do I control my army?', 'Tap a unit to select it, tap the ground to move, tap an enemy to attack. Hold a finger still then drag to box select. Hold 1, 2 or 3 to save a squad. The full guide is under How to play in the game.'),
 ('I can’t finish a mission', 'The counter at the top shows what is left. Tap it to jump to the nearest target. You can switch to Easy on the briefing screen, and the game offers Easy after two defeats in a row.'),
 ('Will I lose my game if I leave the app?', 'No. Red Thistle saves every 30 seconds and whenever you leave the app, so Continue picks up where you were.'),
 ('Is there multiplayer?', 'No. Red Thistle is a single-player game that works fully offline. Nobody can attack your base while you are away.'),
])}
<a class="button" href="{mail('Red Thistle')}">Email about Red Thistle</a>

<h2 id="tally-up">TALLY UP</h2>
{faq([
 ('My bank file won’t import', 'Tally Up reads CSV and QIF files exported from your bank. Most UK banks are recognised automatically. If yours is not, email us the column headings (not your data) and we will add it.'),
 ('Is my data safe?', 'Tally Up never connects to your bank and has no account or cloud server. Your records stay on your phone. See the privacy policy for details.'),
 ('Is the tax figure exact?', 'It is an estimate to help you set money aside. Please check your actual tax with HMRC or an accountant.'),
 ('How do I move to a new phone?', 'Use the backup option in More to save a backup file, then restore it on the new phone.'),
])}
<a class="button" href="{mail('Tally Up')}">Email about Tally Up</a>

<h2 id="quote-sorted">QUOTE SORTED</h2>
{faq([
 ('How is the price worked out?', 'For a job, materials are charged at your cost plus your markup, labour at your hourly rate, and any other charges as you enter them. For things you make, Quote Sorted adds up materials, packaging, machine time and your time, then sets a price that keeps your chosen margin after selling fees. You can always set your own price.'),
 ('Are the Etsy and eBay fees right?', 'They are typical fees to get you close. Platforms change their fees, so check your own fees and use Your own fees if they differ.'),
 ('How many quotes are free?', 'Your first three quotes are free. A one-off purchase unlocks unlimited quotes, your logo on PDFs and removes the Made with Quote Sorted line. There is no subscription, and quotes you have already made always stay open.'),
 ('I bought the unlock on another device', 'Tap Restore purchase in More while signed in with the same Apple ID.'),
 ('How do I move to a new phone?', 'Use Back up or restore in More to save a backup file, then restore it on the new phone.'),
])}
<a class="button" href="{mail('Quote Sorted')}">Email about Quote Sorted</a>

<h2 id="feed-and-nap">FEED &amp; NAP</h2>
{faq([
 ('Can my partner and I both log?', 'Not yet. Feed &amp; Nap works on one phone for now. You can send a summary of today to your partner from More. Sharing between two phones is planned.'),
 ('Is the vaccination list right for my baby?', 'Feed &amp; Nap shows the NHS routine schedule for babies, which is the same across the UK from January 2026. Your GP surgery or local immunisation team sends the actual appointments, and your Red Book is the official record.'),
 ('Does Feed &amp; Nap give medical advice?', 'No. It is a log to help you keep track. If you are worried about your baby, speak to your health visitor or GP, or call NHS 111. In an emergency, call 999.'),
 ('Is logging free?', 'Yes, logging feeds, nappies, sleep and everything else is free. Feed &amp; Nap Plus is a one-off purchase that adds weigh-ins, reminders and a summary for your health visitor. There is no subscription.'),
 ('How do I move to a new phone?', 'Use Back up or restore in More to save a backup file, then restore it on the new phone.'),
])}
<a class="button" href="{mail('Feed and Nap')}">Email about Feed &amp; Nap</a>

<h2 id="brain-dump">BRAIN DUMP</h2>
{faq([
 ('What does Pro add?', 'Brain Dump Pro is a one-off purchase that gives you unlimited lists and all the colour themes. The free version includes 3 lists and everything else. There is no subscription.'),
 ('I bought Pro on another device', 'Tap Restore purchase in More while signed in with the same Apple ID.'),
 ('Why did my task move to today?', 'Anything you did not get to moves to today as carried over, so nothing gets lost and there is nothing overdue to feel bad about.'),
 ('Is Brain Dump a medical app?', 'No. It is a planning tool for anyone whose brain works this way. It does not diagnose or treat any condition.'),
 ('How do I move to a new phone?', 'Use Back up or restore in More to save a backup file, then restore it on the new phone.'),
])}
<a class="button" href="{mail('Brain Dump')}">Email about Brain Dump</a>

<h2 id="mileage-log">MILEAGE LOG</h2>
{faq([
 ('Which mileage rates does it use?', 'HMRC approved mileage rates. For the 2026-27 tax year that is 55p a mile for the first 10,000 business miles in a car or van, then 25p. Motorbikes are 24p and bicycles 20p. If HMRC changes the rates before the app is updated, you can set them yourself in More, Mileage rates.'),
 ('Does it track my location?', 'No. Mileage Log never uses your location. You type in each trip, or log a saved regular trip with one tap.'),
 ('What does Pro add?', 'Mileage Log Pro is a one-off purchase that gives you unlimited trips every tax year and spreadsheet export. The free version includes 25 business trips each tax year and everything else. There is no subscription.'),
 ('I bought Pro on another device', 'Tap Restore purchase in More while signed in with the same Apple ID.'),
 ('Is this tax advice?', 'No. Mileage Log keeps your records and works out the approved amount. If you are not sure what you can claim, check with an accountant or HMRC.'),
 ('How do I move to a new phone?', 'Use Back up or restore in More to save a backup file, then restore it on the new phone.'),
])}
<a class="button" href="{mail('Mileage Log')}">Email about Mileage Log</a>

<h2 id="horse-care">HORSE CARE</h2>
{faq([
 ("How does it know when things are due?", "When you log the farrier, a wormer, a jab, the dentist or a saddle check, Horse Care adds the usual gap to work out the next date. You can change how often each job is due in More, or set a different date on any record."),
 ("My pony is barefoot", "Open the horse, tap Edit and turn off farrier reminders. You can still log trims."),
 ("What does Pro add?", "Horse Care Pro is a one-off purchase that looks after every horse on the yard, shares a horse's full history and splits your costs by type and horse. The free version looks after one horse. There is no subscription."),
 ("I bought Pro on another device", "Tap Restore purchase in More while signed in with the same Apple ID."),
 ("Is this veterinary advice?", "No. Horse Care keeps track of what you've done. Always follow your vet on worming, vaccination and dental care."),
 ("How do I move to a new phone?", "Use Back up or restore in More to save a backup file, then restore it on the new phone."),
])}
<a class="button" href="{mail('Horse Care')}">Email about Horse Care</a>

<h2 id="farrier-diary">FARRIER DIARY</h2>
{faq([
 ("How does it know when a horse is due?", "When you mark a visit done, each horse's next date is its usual cycle after that visit. Set the cycle for each horse, or the usual one for everyone in More."),
 ("How do text reminders work?", "Tap Text reminder on a visit and your Messages app opens with the reminder written out, ready to send. Change the wording in More, Reminder text."),
 ("What does Pro add?", "Farrier Diary Pro is a one-off purchase that gives you unlimited customers and horses, yearly money totals and lets you add bookings to the iPhone Calendar. The free version includes 8 customers. There is no subscription."),
 ("I bought Pro on another device", "Tap Restore purchase in More while signed in with the same Apple ID."),
 ("How do I move to a new phone?", "Use Back up or restore in More to save a backup file, then restore it on the new phone."),
])}
<a class="button" href="{mail('Farrier Diary')}">Email about Farrier Diary</a>

<h2 id="pt-diary">PT DIARY</h2>
{faq([
 ("How do packs work?", "Open a client and tap Sell a pack. Sessions booked from the pack count it down when they're done. Choose in More whether a no show uses a session."),
 ("How do text reminders work?", "Tap Text reminder on a session and your Messages app opens with the reminder written out, ready to send. Change the wording in More, Reminder text."),
 ("What does Pro add?", "PT Diary Pro is a one-off purchase that gives you unlimited clients, yearly money totals and lets you add sessions to the iPhone Calendar. The free version includes 6 clients. There is no subscription."),
 ("I bought Pro on another device", "Tap Restore purchase in More while signed in with the same Apple ID."),
 ("How do I move to a new phone?", "Use Back up or restore in More to save a backup file, then restore it on the new phone."),
])}
<a class="button" href="{mail('PT Diary')}">Email about PT Diary</a>

<h2 id="job-diary">JOB DIARY</h2>
{faq([
 ("How do I book a job over several days?", "When you book a job in, choose +1, +2 or +4 days. The same start time is booked on the following weekdays, skipping anything that clashes."),
 ("Does it do quotes and invoices?", "Job Diary keeps track of jobs, bookings and payments. For proper quote and invoice documents, our sister app Quote Sorted does that."),
 ("What does Pro add?", "Job Diary Pro is a one-off purchase that gives you unlimited open jobs, materials and profit for each job, yearly money totals and lets you add bookings to the iPhone Calendar. The free version includes 10 open jobs at a time. There is no subscription."),
 ("I bought Pro on another device", "Tap Restore purchase in More while signed in with the same Apple ID."),
 ("How do I move to a new phone?", "Use Back up or restore in More to save a backup file, then restore it on the new phone."),
])}
<a class="button" href="{mail('Job Diary')}">Email about Job Diary</a>

<h2 id="subs-tracker">SUBS TRACKER</h2>
{faq([
 ("Does it connect to my bank?", "No. You add each subscription yourself. Subs Tracker never asks for bank details and has no account."),
 ("Can it cancel subscriptions for me?", "No. It reminds you before each payment and before free trials end, so you can cancel with the company yourself. Then mark it cancelled to see what you're saving."),
 ("What does Pro add?", "Subs Tracker Pro is a one-off purchase that lets you track every subscription and bill and see your spending by type. The free version tracks 6. There is no subscription."),
 ("I bought Pro on another device", "Tap Restore purchase in More while signed in with the same Apple ID."),
 ("How do I move to a new phone?", "Use Back up or restore in More to save a backup file, then restore it on the new phone."),
])}
<a class="button" href="{mail('Subs Tracker')}">Email about Subs Tracker</a>

<h2 id="countdown">COUNTDOWN</h2>
{faq([
 ("How do I add the widget?", "Press and hold an empty space on your home screen, tap Edit then Add Widget, search for Countdown and pick a size. Open a countdown in the app and tap Show on my widget to choose which one it shows."),
 ("Does the widget update by itself?", "Yes. It works out the days itself and ticks down every midnight, even if you don't open the app."),
 ("What does Pro add?", "Countdown Pro is a one-off purchase that gives you unlimited countdowns and the medium and large widgets. The free version includes 3 countdowns and the small and lock screen widgets. There is no subscription."),
 ("I bought Pro on another device", "Tap Restore purchase in More while signed in with the same Apple ID."),
 ("How do I move to a new phone?", "Use Back up or restore in More to save a backup file, then restore it on the new phone."),
])}
<a class="button" href="{mail('Countdown')}">Email about Countdown</a>

<h2 id="tartan-sort">TARTAN SORT</h2>
{faq([
 ("Can every level be solved?", "Yes. Every level is checked by a solver before you get it. If you get stuck, undo or add a spare bobbin."),
 ("Is there a colour-blind mode?", "Yes. In Settings, turn on Symbols on buttons and each colour gets its own shape."),
 ("What does Pro add?", "Every level is free. Tartan Sort Pro is a one-off purchase that adds hints, three spare bobbins a level and extra themes. There is no subscription."),
 ("I bought Pro on another device", "Tap Settings, then Restore purchase, while signed in with the same Apple ID."),
])}
<a class="button" href="{mail('Tartan Sort')}">Email about Tartan Sort</a>

<h2 id="daily-arrows">DAILY ARROWS</h2>
{faq([
 ("Can every board be cleared?", "Yes. Every board is built so it can always be cleared. Bumps only cost you stars."),
 ("Is the daily puzzle the same for everyone?", "Yes. Everyone gets the same puzzle each day, so you can share your result and compare."),
 ("What does Pro add?", "All levels and the daily puzzle are free. Daily Arrows Pro is a one-off purchase that adds the last 60 days of daily puzzles, hints and extra themes. There is no subscription."),
 ("I bought Pro on another device", "Tap Settings, then Restore purchase, while signed in with the same Apple ID."),
])}
<a class="button" href="{mail('Daily Arrows')}">Email about Daily Arrows</a>

<h2 id="wild-haggis">WILD HAGGIS</h2>
{faq([
 ("How do I play?", "Tap to hop, hold to jump higher, and tap in the air to spin. Bounce off walls, bop the baddies and reach the flag."),
 ("Do I have to buy anything?", "No. Every level is free, and you earn oats to spend in the wardrobe just by playing. The Highland Pass is an optional one-off thank you."),
 ("What does the Highland Pass add?", "Four exclusive tartans for Hamish and double oats from every daily challenge. It's a one-off purchase, never a subscription."),
 ("I bought the pass on another device", "Open the Highland Pass from the title screen and tap Restore, signed in with the same Apple ID."),
])}
<a class="button" href="{mail('Wild Haggis')}">Email about Wild Haggis</a>

<h2 id="fitba-legends">FITBA LEGENDS</h2>
{faq([
 ("How do I play a match?", "Each match is a run of big moments. Tap a team-mate to pass, swipe to shoot, and drag to make saves. Cup draws go to penalties."),
 ("Can I pay to win?", "No. There's nothing to buy that helps you win. Training points come from playing."),
 ("What does the Chairman's Pass add?", "Four extra kit colours and two extra badges. It's a one-off cosmetic purchase, never a subscription."),
 ("I bought the pass on another device", "Open the Chairman's Pass from the first screen and tap Restore, signed in with the same Apple ID."),
])}
<a class="button" href="{mail('Fitba Legends')}">Email about Fitba Legends</a>
</section>''')

page('privacy.html', 'Privacy policy · Ayr Arcade', 'Privacy policy for Ayr Arcade apps and games.', f'''
<section class="doc"><h1>PRIVACY POLICY</h1><p class="updated">Last updated {UPDATED}</p>
<p>Ayr Arcade apps and games are made by Kyle Robinson, trading as Ayr Arcade, in Ayrshire, Scotland. This policy covers Glen Gallop, Red Thistle, Tally Up, Quote Sorted, Feed &amp; Nap, Brain Dump, Mileage Log, Horse Care, Farrier Diary, PT Diary, Job Diary, Subs Tracker, Countdown, Tartan Sort, Daily Arrows, Wild Haggis and Fitba Legends.</p>
<div class="card"><b>In short</b><ul>
<li>We do not collect any personal data.</li>
<li>No accounts, no sign-in, no advertising, no analytics and no tracking.</li>
<li>Your saves and records stay on your device.</li>
<li>Purchases are handled by Apple. We never see your payment details.</li></ul></div>

<h2 id="all-apps">ALL APPS</h2>
<h3>What we collect</h3><p>Nothing. Our apps do not send any information about you or how you use them to us or to anyone else. We do not use third-party analytics, advertising or tracking tools.</p>
<h3>Data on your device</h3><p>Game saves, settings and app records are stored on your device so the app works. Your device may include this in its own iCloud or computer backup, which is controlled by you and Apple. Deleting an app removes its data from your device.</p>
<h3>Purchases</h3><p>If an app offers optional in-app purchases, they are processed by Apple under Apple's terms. Apple tells us that a purchase was made so the app can unlock it, but we never receive your name, address or payment details.</p>
<h3>Children</h3><p>Our apps do not collect personal data from anyone, including children.</p>
<h3>Contacting us</h3><p>If you email us, we use your email address and message only to reply to you, and we do not share them.</p>

<h2 id="glen-gallop">GLEN GALLOP</h2>
<p>Glen Gallop plays fully offline. Your horse, jockey, progress and settings are saved on your device, with a backup copy kept in the app's own storage so iOS clearing web data does not wipe your progress. Nothing is sent to us.</p>

<h2 id="red-thistle">RED THISTLE</h2>
<p>Red Thistle is a single-player game that plays fully offline. Your mission saves, campaign stars and settings are stored on your device, with a backup copy in the app's own storage. Nothing is sent to us.</p>

<h2 id="tally-up">TALLY UP</h2>
<p>Tally Up does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Everything you add stays on your device, including transactions, receipt photos, mileage, invoices and any bank files you import.</li>
<li>Tally Up never connects to your bank. Bank files are only read when you choose to import one.</li>
<li>Receipt reading uses Apple's on-device text recognition. Photos are not uploaded anywhere.</li>
<li>Camera and photo access are only used when you choose to add a receipt.</li>
<li>Reminders for bills and renewals are scheduled on your device as local notifications.</li>
<li>When you share an invoice, summary, spreadsheet or backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using "Delete everything and start again" in More, removes all of your records.</li></ul>

<h2 id="quote-sorted">QUOTE SORTED</h2>
<p>Quote Sorted does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your quotes, invoices, customers, price list and business details stay on your device.</li>
<li>Customer details you enter are only used to make your quotes and invoices, and are not sent to us.</li>
<li>Photo access is only used when you choose a logo.</li>
<li>Reminders to chase quotes and overdue invoices are scheduled on your device as local notifications.</li>
<li>When you share a quote, invoice, spreadsheet or backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="feed-and-nap">FEED &amp; NAP</h2>
<p>Feed &amp; Nap does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Everything you log about your baby, including feeds, nappies, sleep, weights, vaccinations, notes and any photo, stays on your device.</li>
<li>Nothing about your baby is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Photo access is only used when you choose a photo of your baby.</li>
<li>Feed and appointment reminders are scheduled on your device as local notifications.</li>
<li>When you share a summary, a text update or a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="brain-dump">BRAIN DUMP</h2>
<p>Brain Dump does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your tasks, lists, steps and notes stay on your device.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Reminders and focus timers are scheduled on your device as local notifications.</li>
<li>When you save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="mileage-log">MILEAGE LOG</h2>
<p>Mileage Log does not collect any data. There is no account and no sign-in, and it never uses your location.</p>
<ul>
<li>Your trips, places and notes stay on your device.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>The Friday reminder is scheduled on your device as a local notification.</li>
<li>When you export a spreadsheet or save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="horse-care">HORSE CARE</h2>
<p>Horse Care does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your horses, records, costs and notes stay on your device.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Reminders are scheduled on your device as local notifications.</li>
<li>When you share a horse's history or save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="farrier-diary">FARRIER DIARY</h2>
<p>Farrier Diary does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your customers, horses, visits and notes stay on your device.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Text reminders open in your own Messages app and are only sent if you send them.</li>
<li>Evening reminders are scheduled on your device as local notifications.</li>
<li>When you export to your calendar or save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="pt-diary">PT DIARY</h2>
<p>PT Diary does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your clients, sessions, packs, check-ins and notes stay on your device.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Text reminders open in your own Messages app and are only sent if you send them.</li>
<li>Evening reminders are scheduled on your device as local notifications.</li>
<li>When you export to your calendar or save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="job-diary">JOB DIARY</h2>
<p>Job Diary does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your customers, jobs, bookings, payments and notes stay on your device.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Texts open in your own Messages app and are only sent if you send them. Directions open in Apple Maps with the address you entered.</li>
<li>Evening reminders are scheduled on your device as local notifications.</li>
<li>When you export to your calendar or save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="subs-tracker">SUBS TRACKER</h2>
<p>Subs Tracker does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your subscriptions, prices, dates and notes stay on your device.</li>
<li>Subs Tracker never asks for bank details and does not connect to any bank.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Reminders are scheduled on your device as local notifications.</li>
<li>When you save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="countdown">COUNTDOWN</h2>
<p>Countdown does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your countdowns, dates and notes stay on your device.</li>
<li>The home screen widget reads them from your device only.</li>
<li>Nothing you add is sent to us or to anyone else, and none of it is used for advertising.</li>
<li>Reminders are scheduled on your device as local notifications.</li>
<li>When you share a countdown or save a backup, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app, or using Delete everything in More, removes all of your records.</li></ul>

<h2 id="tartan-sort">TARTAN SORT</h2>
<p>Tartan Sort does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your progress, stars and settings stay on your device.</li>
<li>There are no ads and no tracking, and nothing is sent to us or to anyone else.</li>
<li>Deleting the app removes your progress.</li></ul>

<h2 id="daily-arrows">DAILY ARROWS</h2>
<p>Daily Arrows does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your progress, stars and streak stay on your device.</li>
<li>There are no ads and no tracking, and nothing is sent to us or to anyone else.</li>
<li>When you share a result, it goes only where you send it, using your device's share sheet.</li>
<li>Deleting the app removes your progress.</li></ul>

<h2 id="wild-haggis">WILD HAGGIS</h2>
<p>Wild Haggis does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your progress, oats, outfits and best times stay on your device.</li>
<li>There are no ads and no tracking, and nothing is sent to us or to anyone else.</li>
<li>Deleting the app removes your progress.</li></ul>

<h2 id="fitba-legends">FITBA LEGENDS</h2>
<p>Fitba Legends does not collect any data. There is no account and no sign-in.</p>
<ul>
<li>Your club, squad, results and trophies stay on your device.</li>
<li>There are no ads and no tracking, and nothing is sent to us or to anyone else.</li>
<li>Deleting the app removes your career.</li></ul>

<h2 id="changes">CHANGES</h2>
<p>If this policy changes we will update this page and the date at the top.</p>
<h3>Contact</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p>
</section>''')
print('built')
