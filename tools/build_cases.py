"""Builds work/*.html from the artwork already in assets/designs. Edit the copy here, then run: python3 tools/build_cases.py"""
import json,re,html,os,sys
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
s=open('designs.html').read(); D,_=json.JSONDecoder().raw_decode(s[s.index('const D = ')+10:]); IT=D['items']
SITE='https://forgepreset-dev.github.io/Portfolio/'
def pic(i,alt,cap=None,sizes='(max-width:760px) 50vw, 33vw',eager=False):
    it=IT[i]; k=it[0]; vid=len(it)>7
    if vid:
        P=f'../assets/designs/reels/{k}'
        return f'<figure><button type="button" class="vb" data-v="{P}.mp4" aria-label="Play {html.escape(alt)}"><img src="{P}.webp" width="{it[3]}" height="{it[4]}" loading="lazy" decoding="async" alt=""></button>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
    t=f'../assets/designs/tile/{k}.webp'; f=f'../assets/designs/full/{k}.webp'
    return f'<figure><a href="{f}" data-zoom><img src="{t}" srcset="{t} 560w, {f} {it[5]}w" sizes="{sizes}" width="{it[5]}" height="{it[6]}" loading="{"eager" if eager else "lazy"}" decoding="async" alt="{html.escape(alt)}"></a>'+(f'<figcaption>{cap}</figcaption>' if cap else '')+'</figure>'
CASES=[
dict(slug='zofeur-black',kind='Sub-brand launch',title='Zofeur Black',card='Dressing a full-time chauffeur service as Zofeur’s premium tier, from uniform to launch film.',
 sum='Zofeur sells a driver by the minute. Zofeur Black sells one full time. It needed its own look, without losing the family resemblance.',
 facts=[('Client','Zofeur, Dubai'),('Role','Visual design and motion'),('Channels','Uniform, email, app store, social, print, film'),('Tools','Photoshop, Illustrator, After Effects, Premiere Pro')],
 hero=686,heroalt='Zofeur Black social post: a chauffeur in a black suit with the line Zofeur Black is your full time personal chauffeur',cover=686,pos='50% 22%',duo=(686,1753),duoalt='Back of the Zofeur Black suit with the logo between the shoulders',
 text=[('The brief','Introduce Zofeur Black, a monthly subscription that gives members a full-time personal chauffeur.'),
  ('The audience','UAE residents who want a driver every day but don’t want to sponsor a visa, arrange insurance or manage cover for absences.'),
  ('The challenge','Make it clearly more premium than the everyday service, and still recognisable as Zofeur at a glance.')],
 secs=[('Black does the talking','White lockup on solid black, tailored silhouettes and plenty of empty space. The brand blue stays, but only as one small accent per layout: a word, a button, an icon.','g3 crop','3/4',[(1719,'Zofeur Black logo lockup, white on black','The lockup'),(1707,'Zofeur Black vertical screen with a suited chauffeur outside a villa','Vertical screen'),(110,'App store screen reading Full-time monthly chauffeur','App store screen')]),
  ('A uniform that carries the brand','The chauffeur is the product, so the uniform came into the system too. The lockup sits small on the chest, sleeve and upper back, and every garment was drawn from front, back and side.','g4 crop','3/4',[(1755,'Black suit, front view with chest logo','Suit'),(1753,'Black suit, back view with logo between the shoulders','Suit, back'),(1759,'Waistcoat over white shirt','Waistcoat'),(1763,'White shirt with chest logo','Shirt')]),
  ('One promise per card','The launch email splits the offer into single-line cards. Each one answers a worry a customer would have about hiring a driver.','g4 crop','1/1',[(159,'Introducing Zofeur Black, your full-time chauffeur','Opening card'),(160,'Highly trained chauffeurs','Training'),(161,'No absences, we provide replacements when needed','Cover'),(162,'No visa or insurance worries, we handle it all','Paperwork')]),
  ('On film','A presenter-led launch film in landscape, recut for vertical, and a reel that hides the car until you take a screenshot.','g3',None,[(1878,'Zofeur Black launch film','Launch film, 1:09'),(1879,'Zofeur Black launch film, vertical cut','Vertical cut'),(1929,'Screenshot to reveal your Black mode','Screenshot to reveal')])],
 ship=['Suit, waistcoat and shirt artwork','Launch email with seven message cards','App store and Google Play screens','Social posts and stories','Vouchers and vertical screens','Launch film in two formats, plus a social reel']),
dict(slug='world-cup',kind='Integrated campaign',title='Every stage leads to Zofeur',card='A World Cup campaign that followed the tournament from first match to final, across email, app and social.',
 sum='Football fans plan how to watch. Few plan how to get home. This campaign put Zofeur at the end of every match.',
 facts=[('Client','Zofeur, Dubai'),('Role','Visual design and motion'),('Channels','Email, in-app, social, reels'),('When','World Cup season, summer 2026')],
 hero=257,heroalt='Email hero: fans with flags arrive at a Dubai fan zone as a chauffeur opens a car door. Headline: Wherever there’s football, there’s Zofeur',cover=257,pos='50% 0%',duo=(257,765),duoalt='In-app banner: a chauffeur beside a car on a floodlit pitch. Going for the match?',ar='4/5',
 text=[('The brief','Keep Zofeur relevant through the tournament and give riders a reason to book on match nights.'),
  ('The audience','People in the UAE watching away from home: fan zones, sports bars, restaurants and private parties.'),
  ('The challenge','Everyone is advertising football. The idea had to be about the ride home and still feel like part of the match.')],
 secs=[('The pitch becomes the map','The first email turns a football pitch into a route plan. Four places to watch, one chauffeur waiting at the centre circle.','g3 crop','4/5',[(256,'Football pitch diagram linking fan zone, sports bar, restaurant and private party to a chauffeur icon','Email hero, first route'),(258,'Four venue cards laid out on a pitch','Venue cards'),(260,'Venue cards shown inside a phone','Venue cards, in the app')]),
  ('The bracket leads home','For the knockout rounds the tournament bracket became the layout. Every line runs through quarter-final, semi-final and final, and ends at “Home with Zofeur”.','g4 crop','3/4',[(253,'Every stage leads to Zofeur, chauffeur beside a bracket','Knockout email'),(278,'Every stage leads to Zofeur, dark stadium version','Alternative layout'),(277,'Now every match matters','Final rounds'),(563,'Bracket ending in Home with Zofeur next to the app','Bracket module')]),
  ('The stadium has its star','On social, the chauffeur icon from the logo takes the spotlight. In the app, the same night-match lighting carries a direct prompt to book.','g4 crop','4/5',[(611,'Chauffeur icon in stadium lights: Your safe ride after the final whistle','Social post'),(612,'Chauffeur icon in stadium lights: The stadium has its star','Headline test'),(765,'Going for the match? In-app banner','In-app banner'),(766,'Going for the match? Fan zone version','In-app, fan zone')]),
  ('In motion','Four reels ran alongside: a stadium opener, chauffeurs picking their teams, a group chat deciding who drives, and a film for the final.','g4 crop','9/16',[(1931,'The stadium has its star reel','Match night'),(1933,'Kick-off talk reel','Kick-off talk'),(1934,'Group chat reel','Who’s driving?'),(1939,'The final is here reel','The final')])],
 ship=['Two email phases: group stage and knockout','In-app banners','Social posts in three headline versions','Four reels']),
dict(slug='mcgettigans',kind='Partner campaign',title='Drinks on you. Driving on us.',card='A co-branded campaign with McGettigan’s that puts the ride home on the table, literally.',
 sum='The best moment to offer a safe ride home is while people are still sitting at the bar. So the campaign lives there.',
 facts=[('Clients','McGettigan’s and Zofeur'),('Role','Visual design'),('Channels','Table tents, roll-up, voucher cards, social, screens'),('Tools','Photoshop, Illustrator, InDesign')],
 hero=1232,heroalt='Photograph of the printed McGettigan’s and Zofeur table tent standing on a wooden bar table',cover=1232,hpos='50% 42%',pos='50% 32%',
 text=[('The brief','Give McGettigan’s guests a simple way to get themselves and their car home, with an offer code for first-time and returning riders.'),
  ('The audience','Groups on a night out who drove to the venue.'),
  ('The challenge','Two brands, two offers, two codes and a QR code, all readable across a dim, busy table.')],
 secs=[('Their colours, our promise','McGettigan’s green leads inside the venue, so the piece belongs on the table. The headline splits the deal between the two brands: “Drinks on you” in light type, “Driving on us” in bold.','g3 crop','4/5',[(1236,'Green A6 card with headline, two offer codes and a QR code','A6 table card'),(1552,'Pair of table tents','Table tents'),(1606,'Green roll-up banner','Roll-up banner')]),
  ('Something to take home','Voucher cards pair a photo of the venue with the codes and QR, sized for a wallet.','g3 crop','3/2',[(1220,'Voucher card front with a photo of the venue','Front'),(1221,'Voucher card back with offer codes and QR','Back'),(1671,'Both voucher cards, mockup','Printed pair')]),
  ('Outside the venue','Online there’s no bar to set the scene, so the message is blunter: “If you drink, don’t drive”. Zofeur black takes over from the green.','g3 crop','4/5',[(1078,'If you drink, don’t drive, feed post','Feed post'),(1079,'If you drink, don’t drive, story','Story'),(1704,'Drinks on you, driving on us, digital screen','Digital screen')])],
 ship=['A6 card and table tents','Roll-up banner','Double-sided voucher cards','Feed, story and landscape social formats','Digital screens with two offer versions']),
dict(slug='zofeur-brand',kind='Brand in use',title='One brand, every surface',card='Taking Zofeur off the phone and onto cars, kiosks, uniforms, gift boxes and parking garages.',
 sum='Zofeur lives in an app, but people meet it in car parks, hotels and offices. The brand had to hold up on all of them.',
 facts=[('Client','Zofeur, Dubai'),('Role','Brand and print design'),('Channels','Vehicles, signage, merchandise, stationery'),('Tools','Illustrator, Photoshop, InDesign')],
 hero=1795,heroalt='Zofeur tote bag with a black jacket, cap and box, each carrying the white logo',cover=1798,
 text=[('The brief','Extend the Zofeur identity to every physical place a customer, partner or chauffeur sees it.'),
  ('The audience','Drivers in a garage, hotel and restaurant guests, partner companies, and the chauffeurs themselves.'),
  ('The challenge','A logo that works on a phone icon also has to work across a car door, on a wristband and from the far side of a car park.')],
 secs=[('Black, white and one figure','The chauffeur from the logo is strong enough to stand alone. Cropped large, he becomes the cover of the company folder. Small, he signs off everything else.','g3 crop','4/5',[(1423,'Folder cover with a cropped chauffeur figure, white on black','Folder, black'),(1422,'Folder cover with a cropped chauffeur figure, black on white','Folder, white'),(1656,'Branded envelopes','Envelopes')]),
  ('On the move','The livery splits the car in two, black and white, so it reads as Zofeur before you can read the name.','g3 crop','3/2',[(1237,'Photograph of a fleet car with black and white livery','Fleet car'),(1468,'Livery from above with a QR code on the roof','Roof'),(1590,'Side view of the livery','Side')]),
  ('Where people are tired of driving','“Tired? Let Zofeur take the wheel” appears where the feeling happens: at the parking barrier and on the column by your car.','g3 crop','1/1',[(1695,'Parking totem with the Tired? message','Parking totem'),(1092,'Parking column with the Tired? message','Column wrap'),(1233,'Zofeur garage kiosks','Garage kiosks')]),
  ('For the team','Merchandise and awards treat chauffeurs as the face of the company.','g4 crop','1/1',[(1798,'Open gift box with notebook, pen and flask','Welcome box'),(1778,'Star Chauffeur wristbands','Star Chauffeur bands'),(1661,'ID cards and lanyard','ID cards'),(1791,'Back of a chauffeur polo shirt','Polo, back')])],
 ship=['Vehicle livery','Garage kiosks and parking media','Folders, envelopes, ID cards and certificates','Uniform polos, merchandise and gift boxes','Flags, roll-ups and office glass']),
dict(slug='zofeur-2',kind='App launch and CRM',title='Zofeur 2.0, from store to second ride',card='Store screens, launch visuals and a message for each stage of a rider’s first three months.',
 sum='A new version of the app is only news once. The harder job is what a rider sees on day one, day fourteen and day sixty.',
 facts=[('Client','Zofeur, Dubai'),('Role','Visual design for store, launch and CRM'),('Channels','App stores, email, WhatsApp'),('Tools','Figma, Photoshop')],
 hero=62,heroalt='Zofeur 2.0 app shown on a phone held over a desk',cover=62,
 text=[('The brief','Launch Zofeur 2.0, then keep new riders coming back with email and WhatsApp.'),
  ('The audience','People who just installed the app, riders after their first trip, and riders who had gone quiet.'),
  ('The challenge','Dozens of offers and codes, sent for months, without looking like the same discount every week.')],
 secs=[('The store explains the service','Each store screen makes one point in two or three words of blue and a line of white. Together they answer what it is, how it works and what it costs.','g4 crop','9/16',[(30,'On-demand chauffeur for all your car needs','What it is'),(24,'Chauffeurs by the minute','How you pay'),(28,'Nearest chauffeur assigned','How it works'),(29,'Track your car in real time','Why it’s safe')]),
  ('The launch','The announcement shows the new home screen straight away, then sets old and new side by side.','g3 crop','4/5',[(282,'What’s new in Zofeur 2.0 email','Launch email'),(245,'Where we started and where we are now','Then and now'),(17,'Live activity on a phone lock screen','Live activity')]),
  ('A message for each moment','Same photography and type, different reasons to come back. The offer code sits in one clear block, so it can change without redesigning the message.','g4 crop','1/1',[(220,'Your second Zofeur ride just got better','After ride one'),(219,'Your 20% off is about to expire','Reminder'),(174,'Your ride streak is on','After ride two'),(175,'Life’s better with Zofeur','Gone quiet')]),
  ('When the discount isn’t the point','Some emails sell the feeling instead.','g3 crop','4/5',[(228,'Remember the comfort?','Remember the comfort?'),(229,'The ride that changes your routine','The third ride'),(227,'There’s more to Zofeur than you remember','More than you remember')])],
 ship=['Store screens for iPhone, iPad and Android phones and tablets','Launch email and mockups','Email journeys from sign-up to win-back','WhatsApp cards with swappable offer codes','Seasonal emails'])]
SVGA='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M12 5l7 7-7 7"/></svg>'
NAV='<a href="../index.html#work"{w}>Work</a><a href="../index.html#about">About</a><a href="../index.html#path">Experience</a><a href="../index.html#showreel">Showreel</a><a href="../resume.html">Resume</a><a href="../index.html#contact">Contact</a>'
for n,c in enumerate(CASES):
    nx=CASES[(n+1)%len(CASES)]; h=IT[c['hero']]; cov=IT[c['cover']]; cimg=f"assets/designs/{'reels' if len(cov)>7 else 'full'}/{cov[0]}.webp"
    secs=''.join(f'''
<section class="c-sec"><div class="in"><h2>{t}</h2><p>{p}</p></div><div class="gal {cl}"{f' style="--ar:{ar}"' if ar else ''}>{''.join(pic(i,a,cp,'(max-width:760px) 50vw, '+('25vw' if 'g4' in cl else '33vw')) for i,a,cp in im)}</div></section>''' for t,p,cl,ar,im in c['secs'])
    k=h[0]; tall=h[6]/h[5]>.75
    hs='aspect-ratio:16/10;object-fit:cover;object-position:'+c.get('hpos','50% 35%') if tall else ''
    hero=f'<img src="../assets/designs/full/{k}.webp" srcset="../assets/designs/tile/{k}.webp 560w, ../assets/designs/full/{k}.webp {h[5]}w" sizes="92vw" width="{h[5]}" height="{h[6]}" fetchpriority="high" alt="{html.escape(c["heroalt"])}" style="{hs}">'
    if c.get('duo'):
        a,b=c['duo']; hero='<div class="gal g2 crop" style="--ar:'+c.get("ar","1/1")+'">'+''.join(f'<img src="../assets/designs/full/{IT[i][0]}.webp" srcset="../assets/designs/tile/{IT[i][0]}.webp 560w, ../assets/designs/full/{IT[i][0]}.webp {IT[i][5]}w" sizes="46vw" width="{IT[i][5]}" height="{IT[i][6]}" {"fetchpriority=high" if i==a else ""} alt="{html.escape(t)}">' for i,t in ((a,c['heroalt']),(b,c['duoalt'])))+'</div>'
    desc=html.escape(c['card'])
    open(f'work/{c["slug"]}.html','w').write(f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(c['title'])} | Stephen J, Senior Visual Designer</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}work/{c['slug']}.html">
<meta property="og:type" content="article"><meta property="og:title" content="{html.escape(c['title'])} | Stephen J"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SITE}{cimg}"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#060606">
<link rel="icon" href="../assets/site/icon.svg" type="image/svg+xml">
<link rel="preload" href="../assets/site/InterTight.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../assets/site/site.css">
</head>
<body class="case">
<a class="skip" href="#main">Skip to content</a>
<header><a class="mark" href="../index.html" aria-label="ST. Stephen J, home"><em>S</em>T<em>.</em></a><nav class="topnav" aria-label="Main">{NAV.format(w=' aria-current="true"')}</nav><nav class="mnav" aria-label="Main, short"><a href="../index.html#work">Work</a><a href="../resume.html">Resume</a><a href="../index.html#contact">Contact</a></nav></header>
<main id="main">
<section class="c-hero"><p class="kind">{c['kind']}</p><h1>{c['title']}</h1><p class="sum">{c['sum']}</p>
<dl class="facts">{''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in c['facts'])}</dl></section>
<div class="c-wide">{hero}</div>
<section class="c-text" aria-label="Background">{''.join(f'<div><h2>{a}</h2><p>{b}</p></div>' for a,b in c['text'])}</section>{secs}
<section class="c-sec"><div class="in"><h2>What was delivered</h2></div><ul class="ship">{''.join(f'<li>{x}</li>' for x in c['ship'])}</ul></section>
<section class="nextp"><div><small>Next project</small><a class="t" href="{nx['slug']}.html">{nx['title']}</a></div><div class="bs"><a class="b b-main" href="../index.html#contact">Contact Stephen</a><a class="b" href="../resume.html">View resume</a></div></section>
</main>
<footer><a href="mailto:stephenvj162@gmail.com">stephenvj162@gmail.com</a><a href="tel:+919941111062">+91 99411 11062</a><a href="https://www.linkedin.com/in/stephen-j-98195b1a4" target="_blank" rel="noopener">LinkedIn</a><span>Chennai, India. Available immediately.</span></footer>
<script src="../assets/site/case.js" defer></script>
</body>
</html>
''')
cards=''
for n,c in enumerate(CASES):
    cov=IT[c['cover']]; v=len(cov)>7; p=f"assets/designs/{'reels' if v else 'tile'}/{cov[0]}.webp"; f=p if v else f"assets/designs/full/{cov[0]}.webp"
    ss='' if v else f' srcset="{p} 560w, {f} {cov[5]}w" sizes="{"(max-width:760px) 92vw, 62vw" if n==0 else "(max-width:760px) 92vw, 46vw"}"'
    cards+=f'''
    <a class="card{' lead' if n==0 else ''}" href="work/{c['slug']}.html"><span class="pic"><img src="{p}"{ss} width="{cov[3]}" height="{cov[4]}" loading="lazy" decoding="async" alt=""{f' style="object-position:{c["pos"]}"' if c.get('pos') else ''}></span><span class="tx"><span class="kind">{c['kind']}</span><h3>{c['title']}</h3><p>{c['card']}</p><span class="go">View case study</span></span></a>'''
open('/tmp/cards.html','w').write(cards)
print(len(CASES),'case studies')
