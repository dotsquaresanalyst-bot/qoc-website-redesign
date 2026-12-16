#!/usr/bin/env python3
"""Builds the QOC inner pages from shared partials. Run from the site root: python3 tools/build.py"""
import html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HEADER = open(os.path.join(ROOT, 'tools/_header.html')).read()
FOOTER = open(os.path.join(ROOT, 'tools/_footer.html')).read()
IMG = 'https://www.qocweb.org/sites/default/files'
Q = 'https://www.qocweb.org'
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
TRI = '<svg viewBox="0 0 33 33" aria-hidden="true"><polygon points="16.5,3 30,28 3,28" fill="#fff" stroke="#c2187d" stroke-width="3" stroke-linejoin="round"/></svg>'
FIN = '<svg viewBox="0 0 33 33" aria-hidden="true"><circle cx="16.5" cy="16.5" r="14" fill="#fff" stroke="#c2187d" stroke-width="3"/><circle cx="16.5" cy="16.5" r="8.5" fill="none" stroke="#c2187d" stroke-width="3"/></svg>'

MAPS = {
    'hoyles': f'{IMG}/migrate-images/crop-91-meadowood-excerpt.jpg',
    'pohick': f'{IMG}/migrate-images/crop-86-pohick-bay-regional-park.jpg',
    'patapsco': f'{IMG}/migrate-images/crop-68-patapsco-state-park-avalon.jpg',
    'pwf': f'{IMG}/migrate-images/crop-30-prince-william-forest-turkey-run-ridge-and-pine-grove.jpg',
}
PHOTO = lambda name: f'{IMG}/styles/max_2600x2600/public/{name}'


def page(fname, title, desc, body, current=None):
    head = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} | Quantico Orienteering Club</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="theme-color" content="#242469">
<link rel="preload" href="assets/fonts/open-sans-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/css/site.css">
<script>document.documentElement.classList.add('js')</script>
</head>
<body>
'''
    out = head + HEADER + '<main id="main">\n' + body + '\n</main>\n\n' + FOOTER + '<script src="assets/js/site.js"></script>\n</body>\n</html>\n'
    open(os.path.join(ROOT, fname), 'w').write(out)
    print('wrote', fname, len(out))


def hero(crumb, h1, lede, side='', actions=''):
    split = ' split' if side else ''
    return f'''<section class="page-hero on-navy{split}" aria-labelledby="page-title">
  <svg class="contours" aria-hidden="true" focusable="false"></svg>
  <div class="wrap">
    <div>
      <p class="crumbs"><a href="index.html">Home</a><span aria-hidden="true">/</span>{crumb}</p>
      <h1 id="page-title">{h1}</h1>
      <p class="lede">{lede}</p>
      {actions}
    </div>
    {side}
  </div>
</section>'''


def map_card(img, date, park, fmt, href, alt):
    return f'''<a class="map-card" href="{href}"><span class="map"><img src="{img}" alt="{html.escape(alt)}" width="800" height="800"><span class="flag" aria-hidden="true"></span></span><span class="tag"><span class="date tabnum">{date}</span><span class="park">{park}</span><span class="fmt">{fmt}</span></span></a>'''


def sheet(items, finish_label='Finish'):
    """items: list of (id, label). Renders the control-description nav."""
    lis = [f'<li><a href="#top"><span class="mk tri">{TRI}</span>Start</a></li>']
    for n, (i, label) in enumerate(items, 1):
        lis.append(f'<li><a href="#{i}"><span class="mk">{n}</span>{label}</a></li>')
    lis.append(f'<li><a href="#finish"><span class="mk fin">{FIN}</span>{finish_label}</a></li>')
    return f'''<nav class="sheet" aria-label="On this page"><p class="sheet-h">On this page</p><div class="track"><span class="prog" aria-hidden="true"></span><ol>{''.join(lis)}</ol></div></nav>'''


def sec(i, n, title, inner):
    return f'''<section class="sec" id="{i}" aria-labelledby="{i}-t"><h2 id="{i}-t"><span class="num" aria-hidden="true">{n}</span>{title}</h2>
{inner}
</section>'''


def finish_card():
    return f'''<section class="sec" id="finish" aria-labelledby="finish-t">
<div class="close-card on-navy">
  <div class="body">
    <span class="when tabnum">Next event · Sunday 20 December</span>
    <h2 id="finish-t">Hoyle's Mill, Germantown</h2>
    <p>Classic courses from Maryland SoccerPlex, fields 12–13 parking. Register online by noon on Saturday, and ask for beginner instruction when you check in.</p>
    <div class="btn-row"><a class="btn btn-green" href="{Q}/events/2026/12/20/hoyles-mill">Event details and registration {ARROW}</a><a class="btn btn-ghost" href="events.html">All upcoming events</a></div>
  </div>
  <div class="map"><img src="{MAPS['hoyles']}" alt="Orienteering map excerpt of Hoyle's Mill" width="1038" height="1011" loading="lazy"></div>
</div>
</section>'''


def sheet_page(fname, title, desc, hero_html, items, sections_html, finish_label='Next event'):
    body = hero_html + f'''
<div class="wrap sheet-layout" id="top">
  {sheet(items, finish_label)}
  <div class="content">
{sections_html}
{finish_card()}
  </div>
</div>'''
    page(fname, title, desc, body)


LADDER = '''<div class="ladder" role="group" aria-labelledby="ladder-title"><h3 id="ladder-title">The course colours</h3><p class="note">Length as the crow flies between controls</p><ol id="ladder"></ol><div class="scale" aria-hidden="true"><span></span><span></span><span><span>0 km</span><span>5</span><span>10 km</span></span><span></span></div></div>'''

FEES = '''<div class="scroll"><table class="tbl">
<thead><tr><th scope="col">Entry, per map</th><th scope="col" class="num">Adult</th><th scope="col" class="num">Junior (under 21)</th></tr></thead>
<tbody>
<tr><td><b>Club member</b><br><span class="muted">QOC, or any Orienteering USA or foreign club</span></td><td class="num">$10</td><td class="num">$5</td></tr>
<tr><td><b>Non-member</b></td><td class="num">$20</td><td class="num">$5</td></tr>
<tr><td><b>Group</b> sharing one e&#8209;punch<br><span class="muted">Usually up to 4 people; each gets a map</span></td><td class="num" colspan="2">Individual rates, $30 at most</td></tr>
</tbody></table></div>
<div class="scroll"><table class="tbl">
<thead><tr><th scope="col">Other</th><th scope="col" class="num">Cost</th></tr></thead>
<tbody>
<tr><td>Beginner instruction</td><td class="num">Free</td></tr>
<tr><td>Compass loan</td><td class="num">Free</td></tr>
<tr><td>Lost compass</td><td class="num">$15</td></tr>
<tr><td>Lost loaned e&#8209;punch</td><td class="num">$60</td></tr>
<tr><td>Whistle (to keep; recommended)</td><td class="num">$1</td></tr>
</tbody></table></div>'''

# ------------------------------------------------------------------ About orienteering
about_hero = hero('Orienteering', 'Orienteering, from your first event on',
    'Orienteering is an outdoor sport for all ages and fitness levels: a detailed map shows where checkpoints, called controls, have been placed, and you find them in order. <strong>Free beginner instruction at every QOC event.</strong>',
    side=f'<figure class="hero-photo" style="margin:0"><img src="{PHOTO("Discover%20Orienteering%202.jpg.avif")}" alt="A compass resting on an orienteering map" width="1920" height="1194"></figure>',
    actions=f'<div class="hero-actions"><a class="btn btn-green" href="events.html">Find your first event {ARROW}</a></div>')

about_secs = ''.join([
 sec('what', 1, 'What happens at an event', f'''<p class="lead">You follow a course of controls using a detailed orienteering map and, if you like, a compass. Newcomers and experienced orienteers take part side by side, each on their own course and at their own pace.</p>
<p>Courses are colour-coded by difficulty, from White (beginner, mostly on trails) to Blue (long and advanced). You can go out on your own or as a group. At each control you'll find an orange-and-white flag and a timing box.</p>
<figure class="fig"><div class="frame"><img src="{PHOTO("Greg%20Adventure%202.jpg.avif")}" alt="An orienteer reading a map on an open hillside" width="1920" height="1194" loading="lazy"></div><figcaption>Your map shows the course in magenta: a triangle for the start, numbered circles for controls, a double circle for the finish.</figcaption></figure>'''),
 sec('first-event', 2, 'Your first event', '''<ol class="steps">
<li><div><b>Register online in advance</b><span>Registration usually opens at 6pm on the Monday before the event and closes at noon the day before. Walk-up registration is not available. Each event's page has its own details.</span></div></li>
<li><div><b>Pick a check-in window</b><span>Most events have eight 15-minute windows from 9:45am, then two 45-minute windows. Arrive during yours, not before it opens, and start within 15 minutes after it ends. The last start is usually 1:30pm.</span></div></li>
<li><div><b>Ask for beginner instruction</b><span>Tell the volunteers at check-in. A few minutes covers map symbols, basic navigation and how to use a compass, which is all you need for a beginner course.</span></div></li>
<li><div><b>Punch the start, every control and the finish</b><span>Your e&#8209;punch records each control. Check the control code on the flag matches your control descriptions before you punch.</span></div></li>
<li><div><b>Download by 3:00pm, finished or not</b><span>Downloading is our proof that you're back safely. If you don't download, we may end up searching the woods for you.</span></div></li>
</ol>
<div class="cols-2">
<div><h3>What to wear</h3><p class="muted">Whatever you're comfortable walking or running in through the woods, for the weather. Long pants protect against thorns and insects, and long sleeves help too. Layers in the cold, rain gear if it's forecast, and a change of clothes for afterwards.</p></div>
<div><h3>What to bring</h3><p class="muted">Shoes you don't mind getting dirty: hiking or running shoes are fine for beginner courses. A compass if you have one (you can borrow one free), a whistle for emergencies, a watch, and water. Most courses have at least one water stop.</p></div>
</div>
<p class="callout"><b>Finding the event:</b> each event page has directions and a map link to the parking area. Near the venue, follow the orange-and-white orienteering signs. Registration is usually within sight of the parking.</p>'''),
 sec('courses', 3, 'Which course should I go on?', f'''<p>We recommend a White course for your first time. If you're confident with maps and in the outdoors, Yellow may suit you. Not sure? Ask the event director or course setter, or look at the White and Yellow maps before deciding.</p>
{LADDER}
<p class="muted">Finish quickly and want more? Register for an early check-in window, and with the Event Director's approval you can try the next course up.</p>'''),
 sec('epunch', 4, 'How e&#8209;punching works', '''<p>Instead of a paper card, you carry an e&#8209;card: a small plastic stick on your finger, with a lanyard around your wrist. You insert it into a box at each control, and it beeps and flashes to confirm.</p>
<ul class="timeline">
<li><b>Clear and check</b><span>Before you start, hold your e&#8209;card in the "clear" box until it beeps, then in the "check" box.</span></li>
<li><b>Start, controls, finish</b><span>Punch the Start box, a box at every control on your course, then the Finish box.</span></li>
<li><b>Download</b><span>At the results table, insert your e&#8209;card in the download box. You'll get a printout of your time and split times for each leg.</span></li>
</ul>
<p class="muted">E&#8209;cards are lent free at events (a lost one costs $60). They're also sold online as SI-cards or finger sticks, but not at events.</p>'''),
 sec('safety', 5, 'Safety and etiquette', '''<div class="cols-2">
<div><h3>If you're lost or hurt</h3><p class="muted">Follow the safety bearing printed on your map and in the meet notes. If you're injured or hopelessly lost, blow three sharp whistle blasts and repeat them until help arrives. If you hear that signal, stop your course and help.</p></div>
<div><h3>Ticks, chiggers and poison ivy</h3><p class="muted">The Mid-Atlantic has deer ticks, which can carry Lyme disease. Long sleeves, long pants and repellent help. Check yourself carefully when you finish, and again at home.</p></div>
</div>
<div class="faq">
<details><summary>Course etiquette</summary><div>Visit controls in order (unless it's a score-O), don't linger at controls and give away their location, and don't follow or help others, except someone who needs medical help or is hopelessly lost. Groups stay together, stay out of areas marked out-of-bounds (purple cross-hatching), let faster runners pass, and give horses a wide berth.</div></details>
<details><summary>Special formats: score-O, sprint, middle, Night-O</summary><div>In a score-O you find as many controls as you can, in any order, within a time limit. Middle-distance courses are shorter and more technical; sprints are shorter still, often on campuses. Any special format is explained in the event announcement, and White and Yellow courses are usually offered too.</div></details>
<details><summary>Can young children take part?</summary><div>Yes. Some events offer a streamer course for very young children; the event page will say so. On a course with children, talk through route choices together and let them help decide.</div></details>
</div>'''),
 sec('groups', 6, 'For group leaders and Scouts', f'''<p class="lead">Groups are very welcome. Basic instruction is free at every event, but leaders of large groups should contact the event director in advance.</p>
<ul class="roles">
<li><b>Register online first</b><span>Every event needs advance registration and payment.</span></li>
<li><b>Up to 4 per starting group</b><span>Larger groups split into smaller ones, each sharing an e&#8209;punch.</span></li>
<li><b>$30 at most per group</b><span>Each member pays their rate up to $30; two non-member Scouts pay $10 together.</span></li>
<li><b>Maps for your own event</b><span>JROTC and adventure-race directors can license QOC maps: $3 a copy non-profit, $5 commercial.</span></li>
</ul>
<p><a href="{Q}/sites/default/files/QOC%20Policy%20on%20Junior%20Athlete%20Safety%20-%20Final%20-%20Adopted%2012052018.pdf">QOC Policy on Junior Athlete Safety (PDF)</a></p>'''),
])
sheet_page('about-orienteering.html', 'About orienteering', 'What happens at a QOC orienteering event, how to prepare for your first one, the course colours, e-punching, safety and group leaders.',
           about_hero, [('what', 'What happens'), ('first-event', 'Your first event'), ('courses', 'Which course'), ('epunch', 'E-punching'), ('safety', 'Safety'), ('groups', 'Group leaders')], about_secs)

# ------------------------------------------------------------------ Events
EVENTS = [
 ('2026-12-20', 'Dec', '20', 'Sun', "Hoyle's Mill", 'Maryland SoccerPlex, fields 12–13 parking, Germantown', 'MD', 'Classic', '/events/2026/12/20/hoyles-mill', 'hoyles'),
 ('2027-01-03', 'Jan', '3', 'Sun', 'Pohick Bay', 'Pohick Bay Regional Park, Shelter 1, Lorton', 'VA', 'Classic', 'event-pohick-bay.html', 'pohick'),
 ('2027-01-10', 'Jan', '10', 'Sun', 'Patapsco McKeldin', 'Patapsco Valley State Park, McKeldin Area, Shelter 576, Marriottsville', 'MD', 'Classic', '/events/2027/01/10/patapsco-mckeldin', 'patapsco'),
 ('2027-01-23', 'Jan', '23', 'Sat', 'PWF – Turkey Run', 'Prince William Forest Park, Turkey Run Ridge, Triangle', 'VA', 'Night-O', '/events/2027/01/23/pwf-turkey-run', 'pwf'),
 ('2027-01-24', 'Jan', '24', 'Sun', 'PWF – Turkey Run', 'Prince William Forest Park, Turkey Run Ridge, Triangle', 'VA', 'Classic', '/events/2027/01/24/pwf-turkey-run', 'pwf'),
 ('2027-02-06', 'Feb', '6', 'Sat', 'Bowie State', 'Bowie State University, Loop Road parking, Bowie', 'MD', 'Classic/Bumble', '/events/2027/02/06/bowie-state', None),
 ('2027-02-21', 'Feb', '21', 'Sun', 'Seneca Creek', 'Seneca Creek State Park, Smokey Glen Farm, Gaithersburg', 'MD', 'Classic', '/events', None),
 ('2027-02-28', 'Feb', '28', 'Sun', 'Great Falls', 'Great Falls', 'VA', 'Classic', '/events', None),
 ('2027-03-07', 'Mar', '7', 'Sun', "King's Landing", "King's Landing, main parking area, Huntingtown", 'MD', 'Classic', '/events', None),
 ('2027-03-13', 'Mar', '13', 'Sat', 'Quantico Orienteering Challenge', 'Location to be announced', '', 'Classic', '/events', None),
 ('2027-03-21', 'Mar', '21', 'Sun', 'Gambrill', 'Gambrill State Park, Shelter 3, Frederick', 'MD', 'Rogaine', '/events/2027/03/21/gambrill', None),
 ('2027-04-04', 'Apr', '4', 'Sun', 'Rosaryville', 'Rosaryville State Park, pavilion parking area, Rosaryville', 'MD', 'Classic & MTBO', '/events/2027/04/04/rosaryville', None),
 ('2027-04-10', 'Apr', '10', 'Sat', 'Balls Bluff', 'Balls Bluff Regional Park, Leesburg', 'VA', 'Classic', '/events/2027/04/10/balls-bluff', None),
 ('2027-04-18', 'Apr', '18', 'Sun', 'Bacon Ridge', 'Bacon Ridge', '', 'Classic', '/events/2027/04/18/bacon-ridge', None),
 ('2027-04-25', 'Apr', '25', 'Sun', 'Lake Accotink', 'Lake Accotink Park, McLaren-Sargent Pavilion, Springfield', 'VA', 'Classic & MTBO', '/events/2027/04/25/lake-accotink', None),
 ('2027-05-02', 'May', '2', 'Sun', 'Swanson Road', 'Swanson Road Natural Area, north end, Upper Marlboro', 'MD', 'Classic', '/events/2027/05/02/swanson-road', None),
 ('2027-05-16', 'May', '16', 'Sun', 'Charles Branch', 'Charles Branch', '', 'Classic', '/events/2027/05/16/charles-branch', None),
 ('2027-05-23', 'May', '23', 'Sun', 'Seneca Creek: The Chase!', 'Seneca Creek State Park, Clopper Lake, Blue Jay Pavilion, Gaithersburg', 'MD', 'The Chase!', '/events/2027/05/23/seneca-creek', None),
]
def ev_row(e, k):
    iso, mon, day, wd, name, where, st, fmt, path, mp = e
    href = path if path.endswith('.html') else Q + path
    kind = 'classic' if fmt == 'Classic' else 'special'
    th = f'<span class="th"><img src="{MAPS[mp]}" alt="" loading="lazy"></span>' if mp else '<span class="th blank" aria-hidden="true"></span>'
    loc = where + (f', {st}' if st else '')
    return f'''<li class="ev" data-state="{st or 'other'}" data-kind="{kind}" style="--k:{k}"><a href="{href}">
<span class="dt"><small>{mon}</small><b>{day}</b><i>{wd}</i></span>
<span><span class="nm">{html.escape(name)}</span><span class="where">{html.escape(loc)}<span class="fm"> · {fmt}</span></span></span>
<span class="fmtc"><span class="fmt-tag{' special' if kind == 'special' else ''}">{fmt}</span></span>
{th}</a></li>'''

events_hero = hero('Events', 'Upcoming events',
    'Most Sundays from September to June, across Virginia, Maryland and D.C. <strong>Advance online registration is required for every event</strong>; it opens at 6pm on the Monday before.',
    actions=f'<div class="hero-actions"><a class="btn btn-green" href="#list">See the schedule {ARROW}</a><a class="btn btn-ghost" href="#info">Times and fees</a></div>')
events_body = events_hero + f'''
<div class="wrap" style="padding-top:clamp(40px,5vw,64px);padding-bottom:clamp(48px,6vw,96px)">
  <div class="next-feature">
    <div>
      <span class="when tabnum">Next event · Sunday 20 December</span>
      <h2>Hoyle's Mill, Germantown</h2>
      <p class="muted">Classic courses from Maryland SoccerPlex, fields 12–13 parking. Registration closes at noon on Saturday 19 December.</p>
      <div class="btn-row"><a class="btn btn-navy" href="{Q}/events/2026/12/20/hoyles-mill">Event details and registration {ARROW}</a></div>
    </div>
    {map_card(MAPS['hoyles'], 'Sun 20 Dec', "Hoyle's Mill", 'Classic · Germantown, MD', Q + '/events/2026/12/20/hoyles-mill', "Orienteering map excerpt of Hoyle's Mill")}
  </div>
  <section id="list" aria-labelledby="list-t">
    <h2 id="list-t">The 2026–27 season</h2>
    <div class="filters" role="group" aria-label="Filter events">
      <button class="chip" type="button" data-f="all" aria-pressed="true">All events</button>
      <button class="chip" type="button" data-f="VA" aria-pressed="false">Virginia</button>
      <button class="chip" type="button" data-f="MD" aria-pressed="false">Maryland</button>
      <button class="chip" type="button" data-f="classic" aria-pressed="false">Classic courses</button>
      <button class="chip" type="button" data-f="special" aria-pressed="false">Special formats</button>
    </div>
    <p class="count" aria-live="polite"><span id="ev-count">{len(EVENTS)}</span> events</p>
    <ol class="ev-list" id="ev-list">
{''.join(ev_row(e, k) for k, e in enumerate(EVENTS))}
    </ol>
    <p class="muted" style="margin-top:16px">Schedule taken from qocweb.org on 14 December 2026. Events and locations can change: always check the event page before you travel. Also see <a href="{Q}/content/events-hosted-other-organizations">events hosted by other organizations</a>.</p>
  </section>
  <section id="info" aria-labelledby="info-t" style="padding-top:clamp(48px,6vw,80px)">
    <h2 id="info-t">General event information</h2>
    <div class="cols-2">
      <div>
        <h3>On the day</h3>
        <ul class="timeline">
          <li><b>9:45am</b><span>First check-in window opens. Arrive during the window you registered for.</span></li>
          <li><b>10:00am</b><span>Courses open. Start within 15 minutes after your window ends.</span></li>
          <li><b>1:30pm</b><span>Last start (the last window is usually 12:30–1:15pm).</span></li>
          <li><b>3:00pm</b><span>Courses close. Everyone must be back and download, finished or not.</span></li>
        </ul>
        <p class="muted">Classic events usually include a full range of courses, including ones for beginners, found in order and on foot. Exceptions are described in each event's announcement.</p>
      </div>
      <div>
        <h3>Fees</h3>
        {FEES}
        <p class="muted">Membership isn't sold at events: <a href="get-involved.html#membership">join online</a> in advance.</p>
      </div>
    </div>
  </section>
</div>'''
page('events.html', 'Upcoming events', 'The QOC orienteering schedule for Virginia, Maryland and D.C., with times, fees and how registration works.', events_body)

# ------------------------------------------------------------------ Event page (Pohick Bay)
ev_hero = hero('<a href="events.html">Events</a><span aria-hidden="true">/</span>Pohick Bay', 'Pohick Bay',
    'Sunday 3 January 2027 · Pohick Bay Regional Park, Shelter 1, Lorton, Virginia. <strong>A full set of classic courses, White through Blue.</strong>',
    side=f'<div class="hero-card">{map_card(MAPS["pohick"], "Sun 3 Jan", "Pohick Bay", "Classic · Lorton, VA", "#course", "Orienteering map excerpt of Pohick Bay Regional Park")}</div>',
    actions=f'<div class="hero-actions"><a class="btn btn-green" href="#registration">How to register {ARROW}</a><a class="btn btn-ghost" href="#directions">Directions</a></div>')
ev_body = ev_hero + f'''
<div class="wrap event-layout">
  <div class="content">
    <p class="callout warn"><b>Pre-registration is required.</b> It opens Monday 28 December at 6pm and closes at noon on Saturday 2 January. There will be no day-of registration.</p>
    <section class="sec" id="course" aria-labelledby="course-t"><h2 id="course-t">About the venue</h2>
      <p>Pohick Bay Regional Park sits on the northern part of the Mason Neck peninsula in Fairfax County, Virginia, along the Potomac. QOC has run events from both the main part of the park, near its main entrance, and from Camp Wilson, a former Boy Scout camp that forms the park's northernmost section.</p>
      <p class="muted">Course details, course-setter notes and start-time information will be posted closer to the event.</p>
    </section>
    <section class="sec" id="schedule" aria-labelledby="schedule-t"><h2 id="schedule-t">Schedule</h2>
      <ul class="timeline">
        <li><b>9:45am – 1:15pm</b><span>Check-in, during the window you registered for. Please don't arrive before your window opens.</span></li>
        <li><b>10:00am</b><span>Courses open. Start within 15 minutes after your check-in window ends.</span></li>
        <li><b>1:30pm</b><span>Last start.</span></li>
        <li><b>3:00pm</b><span>Courses close: everyone must be back at the finish and download, finished or not.</span></li>
      </ul>
    </section>
    <section class="sec" id="registration" aria-labelledby="reg-t"><h2 id="reg-t">Registration and fees</h2>
      <p>Registration opens at 6pm on the Monday before this event and closes at noon the day before. When you register, you choose a check-in window. All registrations are final; refunds are only issued if the event is canceled.</p>
      {FEES}
    </section>
    <section class="sec" id="directions" aria-labelledby="dir-t"><h2 id="dir-t">Directions</h2>
      <p>From southbound I-95, take exit 163 (Lorton). Go left onto Lorton Rd at the end of the exit ramp. Go under the second overpass and turn right onto Lorton Market St, then go about 1.5 miles to the traffic light at Route 1. Go straight through the light (the road becomes Gunston Rd) and go about 4 miles to the park entrance on the left.</p>
      <p>After the gate, stay on the main park road until just past the disc golf course and into the large parking lot on your right. Shelter 1 is southeast of the parking lot: the southernmost of the two shelters.</p>
      <p><a href="{Q}/events/2027/01/03/pohick-bay">Google Maps and Apple Maps links on the event page</a></p>
    </section>
    <section class="sec" id="faq" aria-labelledby="faq-t"><h2 id="faq-t">Questions</h2>
      <div class="faq">
        <details><summary>Do I need experience?</summary><div>No. Free beginner instruction is offered at every event: just ask at check-in. Start on a White course.</div></details>
        <details><summary>What should I bring?</summary><div>Clothes and shoes for walking or running in the woods, a compass if you have one (you can borrow one free), a whistle, a watch and water.</div></details>
        <details><summary>Can I orienteer with a group?</summary><div>Yes. Groups of usually up to 4 share one e&#8209;punch and start together. Each pays their individual rate, up to $30 for the group, and each receives a map.</div></details>
        <details><summary>When do I need to be back?</summary><div>By 3:00pm, when courses close. Download your e&#8209;punch at the finish even if you didn't finish your course.</div></details>
        <details><summary>How can I volunteer?</summary><div>QOC events run entirely on volunteer help. A sign-up link will be posted on the event page closer to the date; meanwhile you can offer help through the <a href="contact.html">contact form</a>.</div></details>
      </div>
    </section>
    <section class="sec" id="social" aria-labelledby="social-t"><h2 id="social-t">After your course</h2>
      <p>Warm up and grab a bite at Casa Tequila Bar and Grill, the club's favourite spot about four miles north of Pohick.</p>
    </section>
  </div>
  <aside class="facts-card" aria-label="Event summary">
    <dl>
      <div><dt>Date</dt><dd>Sunday 3 January 2027</dd></div>
      <div><dt>Start location</dt><dd>Pohick Bay Regional Park, Shelter 1, Lorton, VA</dd></div>
      <div><dt>Courses</dt><dd>Classic, White through Blue</dd></div>
      <div><dt>Registration</dt><dd>Opens Mon 28 Dec, 6pm<br>Closes Sat 2 Jan, noon</dd></div>
      <div><dt>Event directors</dt><dd>Gary and Ginny Quam</dd></div>
      <div><dt>Course designers</dt><dd>Gary and Ginny Quam</dd></div>
    </dl>
    <a class="btn btn-green" href="{Q}/events/2027/01/03/pohick-bay">Register on the event page</a>
  </aside>
</div>'''
page('event-pohick-bay.html', 'Pohick Bay, 3 January 2027', 'Classic orienteering courses at Pohick Bay Regional Park, Lorton, Virginia, on Sunday 3 January 2027.', ev_body)

# ------------------------------------------------------------------ Results
RES = [('Dec 13', 'Iron Hill Park, Newark, Delaware', 'Hosted by DVOA'), ('Dec 6', 'Prince William Forest Park, Oak Ridge Campground, Triangle, VA', ''),
       ('Nov 15', 'Fountainhead Regional Park, Bull Run Marina, Clifton, VA', ''), ('Nov 8', 'Little Bennett Regional Park, Clarksburg, MD', ''),
       ('Nov 1', 'Lake Fairfax Park, Shelter J, Reston, VA', ''), ('Oct 25', 'Cunningham Falls State Park, Manor Area, Thurmont, MD', ''),
       ('Oct 18', 'Hemlock Overlook Regional Park, Clifton, VA', ''), ('Oct 11', 'University of Maryland, College Park, MD', ''),
       ('Oct 4', 'Gunston Hall, Lorton, VA', ''), ('Sep 27', 'Manassas National Battlefield Park, Brownsville Picnic Area, VA', ''),
       ('Sep 20', 'Occoquan Regional Park, Shelter 4, Lorton, VA', ''), ('May 31', 'Patuxent River Park, Upper Marlboro, MD', '')]
res_hero = hero('Results', 'Results, splits and routes',
    'Final results are usually up within 24 hours. Then compare route choices with everyone on your course in <strong>Route Gadget</strong> or <strong>LiveLox</strong>.',
    side=f'<figure class="hero-photo" style="margin:0"><img src="{PHOTO("Sharm%20Beat%20Mary%201920%20x%201194.jpg.avif")}" alt="An orienteer celebrating at the finish" width="1920" height="1194"></figure>')
res_body = res_hero + f'''
<div class="wrap" style="padding-top:clamp(40px,5vw,64px);padding-bottom:clamp(48px,6vw,96px)">
  <h2 class="sr-only">Latest results and tools</h2>
  <div class="cols-2" style="align-items:start">
    <div class="result" style="margin:0">
      <span class="when tabnum">Latest results · Sun 6 Dec 2026</span>
      <h3>Prince William Forest / Oak Ridge</h3>
      <p>215 orienteers enjoyed the demanding terrain of Prince William Forest Park on courses set by Diana Aleksieva and vetted by Videlin Aleksiev.</p>
      <div class="links"><a class="btn btn-navy" href="{Q}/results/last">Results</a><a class="btn btn-line" href="{Q}/content/route-gadget">Route Gadget</a><a class="btn btn-line" href="{Q}/content/livelox">LiveLox</a></div>
    </div>
    <div class="cards" style="margin:0;grid-template-columns:repeat(2,minmax(0,1fr))">
      <a class="card" href="{Q}/content/route-gadget"><h3>Route Gadget</h3><p>Draw the route you took and replay it against everyone else on your course.</p></a>
      <a class="card" href="{Q}/content/livelox"><h3>LiveLox</h3><p>Another way to compare routes, with GPS tracks.</p></a>
      <a class="card" href="{Q}/content/broken-compass-award"><h3>Mid-Atlantic Champs</h3><p>The regional championship results.</p></a>
      <a class="card" href="{Q}/content/qoc-points-system"><h3>Point system</h3><p>How QOC season points are scored.</p></a>
    </div>
  </div>
  <section aria-labelledby="yr-t" style="padding-top:clamp(48px,6vw,80px)">
    <h2 id="yr-t">Results by year</h2>
    <div class="year-tabs">{''.join(f'<a class="chip" style="display:inline-flex;align-items:center;text-decoration:none" href="{Q}/results/{y}"{" aria-current=\"page\"" if y == 2026 else ""}>{y}</a>' for y in range(2026, 2020, -1))}<a class="chip" style="display:inline-flex;align-items:center;text-decoration:none" href="{Q}/results/year">1999–2020</a><a class="chip" style="display:inline-flex;align-items:center;text-decoration:none" href="{Q}/results/name">By name</a></div>
    <h3>2026 so far</h3>
    <div class="scroll"><table class="tbl">
      <thead><tr><th scope="col">Date</th><th scope="col">Event</th><th scope="col"></th></tr></thead>
      <tbody>{''.join(f'<tr><td class="tabnum"><b>{d}</b></td><td>{html.escape(w)}{(" <span class=muted>· " + n + "</span>") if n else ""}</td><td class="num"><a href="{Q}/results/2026">Results</a></td></tr>' for d, w, n in RES)}</tbody>
    </table></div>
    <p class="muted">Showing the most recent 12 events. The full archive goes back to 1999 on qocweb.org.</p>
  </section>
</div>'''
page('results.html', 'Results', 'Results, splits and route analysis for QOC orienteering events, with links to Route Gadget and LiveLox.', res_body)

# ------------------------------------------------------------------ Get better
def skill(title, text, svg):
    return f'<article class="skill">{svg}<div><h3>{title}</h3><p>{text}</p></div></article>'
SVGW = 'viewBox="0 0 300 150" role="img"'
TRI_S = lambda x, y: f'<polygon points="{x},{y-11} {x+10},{y+7} {x-10},{y+7}" fill="none" stroke="#c2187d" stroke-width="2.5"/>'
CIRC = lambda x, y: f'<circle cx="{x}" cy="{y}" r="11" fill="none" stroke="#c2187d" stroke-width="2.5"/>'
SK = [
 ('Handrail', 'A long feature you can follow towards the control without thinking hard about navigation: a trail, a stream, a fence or the edge of a field.',
  f'<svg {SVGW} aria-label="A route following a trail towards a control"><path d="M10 110 C 80 100, 140 70, 290 60" stroke="#2b2b3a" stroke-width="2" fill="none" stroke-dasharray="7 4"/>{TRI_S(30,118)}{CIRC(250,46)}<path class="route" d="M38 112 C 90 102, 150 72, 240 56"/></svg>'),
 ('Catching feature', 'Something you can\'t miss just beyond the control, like a road or a lake shore. If you reach it, you\'ve gone too far.',
  f'<svg {SVGW} aria-label="A route that would stop at a road just beyond the control"><path d="M10 30 H290" stroke="#2b2b3a" stroke-width="4"/><path d="M10 30 H290" stroke="#f4cf00" stroke-width="2"/>{TRI_S(60,125)}{CIRC(200,58)}<path class="route" d="M68 118 L 192 66"/></svg>'),
 ('Attack point', 'An easy-to-find feature near the control. Move fast to the attack point, then go carefully on a compass bearing for the short last leg.',
  f'<svg {SVGW} aria-label="A fast leg to a boulder, then a short careful leg to the control"><circle cx="190" cy="95" r="7" fill="#2b2b3a"/>{TRI_S(30,120)}{CIRC(250,55)}<path class="route" d="M40 118 L 182 97"/><path class="route" d="M196 90 L 241 61"/></svg>'),
 ('Aiming off', 'Aim deliberately to one side of a control on a linear feature, so when you hit the feature you know which way to turn.',
  f'<svg {SVGW} aria-label="A route aimed to one side of a stream, then turning along it to the control"><path d="M220 10 C 230 50, 210 100, 225 145" stroke="#1f5fbf" stroke-width="3" fill="none"/>{TRI_S(40,75)}{CIRC(222,52)}<path class="route" d="M50 78 L 214 98 L 221 64"/></svg>'),
 ('Collecting features', 'Features you tick off as you pass them, to confirm you\'re on the route you planned: a stream crossing, a clearing, a hilltop.',
  f'<svg {SVGW} aria-label="A route passing a stream, a clearing and a knoll before the control"><path d="M90 10 C 100 60, 80 100, 95 145" stroke="#1f5fbf" stroke-width="3" fill="none"/><ellipse cx="160" cy="75" rx="22" ry="14" fill="#f4cf00" opacity=".55"/><circle cx="215" cy="70" r="12" fill="none" stroke="#8a5a2b" stroke-width="2"/>{TRI_S(30,78)}{CIRC(270,72)}<path class="route" d="M40 78 L 258 72"/></svg>'),
]
PERM = ['Bear Branch Park', 'Fountainhead Regional Park', 'Hilton Area of Patapsco Valley State Park, Catonsville, MD (status questionable since 2021)', "Kings Landing Park, Huntingtown, MD", 'Little Bennett Regional Park, Clarksburg, MD', 'Prince William Forest Park, Triangle, VA', 'Ward Farm Recreation & Nature Park, Dunkirk, MD']
gb_hero = hero('Get better', 'Get better at orienteering',
    'After an initial period of rapid improvement, a few techniques make the difference between wandering and flowing. <strong>The best place to practise is a QOC event.</strong>',
    side=f'<div class="hero-card">{map_card(MAPS["patapsco"], "Practise on real maps", "Patapsco Valley", "Every event is a lesson", "events.html", "Orienteering map excerpt of Patapsco Valley State Park")}</div>')
gb_secs = ''.join([
 sec('beginners', 1, 'Technique for beginners', f'''<p class="lead">Free beginner instruction is offered at every event, because learning at an event and practising straight away works best. These are the basics it covers.</p>
<ul class="roles">
<li><b>Map reading</b><span>Relating the map's symbols to the ground around you.</span></li>
<li><b>Colours</b><span>White is runnable forest, green is thicker vegetation, yellow is open land, blue is water, brown is landform, black is rock and man-made features.</span></li>
<li><b>Scale</b><span>How far a centimetre on the map is on the ground.</span></li>
<li><b>Contour interval</b><span>How much height each brown line represents.</span></li>
<li><b>Magnetic north lines</b><span>The lines that let you line up your compass with the map.</span></li>
<li><b>Compass technique</b><span>Orienting the map and following a bearing, and when not to rely on it.</span></li>
<li><b>Thumbing</b><span>Keeping your thumb on the map where you are, so you never lose your place.</span></li>
</ul>
<p><a href="{Q}/content/orienteering-technique-beginners">Read QOC's full guide to technique for beginners</a></p>'''),
 sec('five', 2, 'The five key skills', f'''<p>Diana Todd's article for the club makes the case that these five techniques, used well, will find you any control on any orienteering map. Most legs need several of them together.</p>
<div class="skills">{''.join(skill(*s) for s in SK)}</div>
<p class="callout"><b>A note on bearings:</b> accuracy falls off with distance. Over a 100&nbsp;m leg a 3° error puts you about 5&nbsp;m off; over 500&nbsp;m it's more than 25&nbsp;m. That's why attack points work. <a href="{Q}/content/five-key-skills-orienteering">Read the full article</a></p>'''),
 sec('moving-up', 3, 'Ready to move up?', f'''<p>When White and Yellow feel easy, Orange is the step up: a mix of on- and off-trail navigation that relies on the more obvious mapped features. Brown, Green, Red and Blue are advanced courses, off trail and reliant on the subtler features of the terrain.</p>
{LADDER}
<p><a href="{Q}/content/moving-intermediate-courses">Read QOC's guide to moving up to intermediate courses</a></p>'''),
 sec('permanent', 4, 'Permanent courses', '''<p>Between events you can practise on permanent courses: numbered wooden posts in place of the orange-and-white flags. QOC doesn't maintain them, so posts may have moved or gone. Before you go, make sure the course suits your skill, know the park rules, and tell someone where you're going.</p>
<ul class="board">''' + ''.join(f'<li><b>{html.escape(p)}</b></li>' for p in PERM) + f'''</ul>
<p><a href="{Q}/content/permanent-courses">Maps and details on qocweb.org</a></p>'''),
 sec('resources', 5, 'Library and online resources', f'''<div class="cards">
<a class="card" href="{Q}/content/qoc-library"><h3>QOC Library</h3><p>Books and materials members can borrow.</p></a>
<a class="card" href="{Q}/content/online-resources"><h3>Online resources</h3><p>Videos, games and other instructional material.</p></a>
<a class="card" href="{Q}/archive/ona"><h3>E-Archive</h3><p>Back issues of Orienteering North America.</p></a>
</div>'''),
])
sheet_page('get-better.html', 'Get better', 'Orienteering technique from QOC: beginner basics, the five key skills, moving up a course, permanent courses and resources.',
           gb_hero, [('beginners', 'Beginner basics'), ('five', 'Five key skills'), ('moving-up', 'Moving up'), ('permanent', 'Permanent courses'), ('resources', 'Resources')], gb_secs)

# ------------------------------------------------------------------ Get involved
ROLES = [('Registration', 'Greet and check in participants.'), ('Parking', 'Guide participants to the parking area.'), ('Event photographer', 'Photograph participants.'),
         ('Beginner instruction', 'Intermediate orienteers teach the basics to first-timers.'), ("Kids' String-O", 'Set up or oversee a String-O course for the youngest.'),
         ('Control pickup', 'Intermediate and advanced orienteers collect the controls.'), ('Event director', 'Organize an event, after shadowing an experienced director.'),
         ('Course designer', 'Design and set courses, learning from experienced designers.'), ('Your professional skills', 'We can help find a role that uses them.'), ('The board', 'Serve as an officer or director.')]
gi_hero = hero('Get involved', 'Run by volunteers, open to everyone',
    'Every QOC event runs on volunteer help, from course setting and check-in to picking up the controls. <strong>Members save on every map</strong>, and volunteers make the season happen.',
    side=f'<figure class="hero-photo" style="margin:0"><img src="{PHOTO("Community%202.jpg.avif")}" alt="QOC orienteers together at an event" width="1920" height="1194"></figure>',
    actions=f'<div class="hero-actions"><a class="btn btn-green" href="https://member.qocweb.org/">Join or renew {ARROW}</a><a class="btn btn-ghost" href="#volunteer">Volunteer</a></div>')
gi_secs = ''.join([
 sec('membership', 1, 'Membership', f'''<p class="lead">Membership is optional, but members pay $10 a map instead of $20 and are eligible for travel grants from the QOC Aid Fund.</p>
<div class="prices">
<div><b class="tabnum">$25</b><span>a year for an individual, from the day you join</span></div>
<div><b class="tabnum">$35</b><span>a year for a family: up to two adults and their dependent children in one household</span></div>
</div>
<p>Membership isn't sold at events. Join or renew online through the <a href="https://member.qocweb.org/">Member Portal</a>. Members are strongly encouraged to volunteer at an event at least once a season.</p>
<p class="muted">QOC may text members and event participants about memberships and events. Except in emergencies, only people who opt in receive texts, and QOC doesn't share contact data with unaffiliated third parties.</p>'''),
 sec('volunteer', 2, 'Volunteer at an event', f'''<p class="lead">It's a great way to meet other orienteers, build your skills and become part of the club. Volunteer at two or more events in a season and you're invited to the end-of-season Volunteer Appreciation event.</p>
<ul class="roles">{''.join(f'<li><b>{r}</b><span>{d}</span></li>' for r, d in ROLES)}</ul>
<h3>How to sign up</h3>
<ul class="timeline">
<li><b>Click the Volunteer button</b><span>On the event page, where it's offered, and choose your role and time in SignupGenius.</span></li>
<li><b>Contact the event director</b><span>Each event page has a contact form for its director.</span></li>
<li><b>When an event director asks</b><span>Say yes!</span></li>
</ul>'''),
 sec('community', 3, 'Stay in touch', f'''<div class="cards">
<a class="card" href="https://qoc.groups.io/g/main"><h3>QOC Groups forum</h3><p>The club's email discussion list.</p></a>
<a class="card" href="https://www.facebook.com/QuanticoOrienteeringClub/"><h3>Facebook</h3><p>Event news and photos.</p></a>
<a class="card" href="https://instagram.com/quanticoorienteeringclub"><h3>Instagram</h3><p>Pictures from the woods.</p></a>
<a class="card" href="{Q}/content/field-checking"><h3>Field checking</h3><p>Help keep QOC's maps up to date.</p></a>
</div>'''),
])
sheet_page('get-involved.html', 'Get involved', 'Join QOC for $25 a year, volunteer at an event, and stay in touch with the club.',
           gi_hero, [('membership', 'Membership'), ('volunteer', 'Volunteer'), ('community', 'Stay in touch')], gi_secs)

# ------------------------------------------------------------------ About the club
BOARD = [('Dennis Doherty', 'President'), ('David & Reiko Rager', 'Vice President, MD/DC, Events'), ('Michael Newman', 'Vice President, MD/DC, Permits'),
         ('Aaron Linville', 'Vice President, VA, Events'), ('Matthew Knight', 'Vice President, VA, Permits'), ('Beàtri Bennett', 'Secretary'), ('David Levine', 'Treasurer')]
PRES = [('1970–71', 'Ray Velasquez'), ('1971–72', 'Bob Thompson'), ('1972–74', 'Norm Smith'), ('1974–77', 'Robert Turbyfill'), ('1977–78', 'Phil Menagh'), ('1978–79', 'Howard Whitfield'),
        ('1979–80', 'John Knepley'), ('1980–81', 'Kristin Beecroft [Harrison]'), ('1981–83', 'Don Davis'), ('1983–84', 'Marit Beecroft [Davis]'), ('1984–85', 'Bob McKinless'),
        ('1985–87', 'Hilary Cane'), ('1987–90', 'Sidney Sachs'), ('1990–93', 'Alan Petit'), ('1993–95', 'Julie Weeks'), ('1995–97', 'Kristin Harrison'), ('1997–98', 'Kathy Weber'),
        ('1998–2000', 'Diana Todd'), ('2000–02', 'Fred Ayres'), ('2002–04', 'Tom Strat'), ('2004–10', 'Greg and Kathleen Lennon'), ('2010–14', 'Jon Torrance'), ('2014–20', 'Jody Landers'),
        ('2020–26', 'Don Fish'), ('2026–', 'Dennis Doherty')]
ac_hero = hero('The club', 'Quantico Orienteering Club',
    'A volunteer-run, 501(c)(3) nonprofit club that maps and runs orienteering in the parks of Virginia, Maryland and D.C. <strong>It began with the Marines at Quantico in 1967.</strong>',
    side=f'<figure class="hero-photo" style="margin:0"><img src="{PHOTO("Marvel%20at%20the%20Horizon%202.jpg.avif")}" alt="An orienteer looking out over the horizon" width="1920" height="1194"></figure>')
ac_secs = ''.join([
 sec('history', 1, 'History', '''<ul class="timeline">
<li><b>1967</b><span>Orienteering joins the curriculum of the Marine Corps Physical Fitness Academy at Quantico, Virginia. Marines from outside the Academy soon take it up to form teams for inter-service and international military competitions.</span></li>
<li><b>1970</b><span>The Quantico orienteers organize into a club and include interested people from outside the base.</span></li>
<li><b>Since then</b><span>The club gradually becomes a community organization, ends its official ties to Marine Corps Base Quantico, and becomes a 501(c)(3) nonprofit. It keeps the Quantico name for its tradition as a leader in founding the United States Orienteering Federation.</span></li>
</ul>'''),
 sec('leadership', 2, 'Leadership', '''<p>The Maryland vice presidents look after events north of the Potomac, and the Virginia vice presidents those south of it. Contact either VP or the President with suggestions or concerns for the Board of Directors.</p>
<ul class="board">''' + ''.join(f'<li><b>{n}</b><span>{r}</span></li>' for n, r in BOARD) + '''</ul>
<div class="faq"><details><summary>Club presidents since 1970</summary><div><div class="scroll"><table class="tbl"><tbody>''' + ''.join(f'<tr><td class="tabnum">{y}</td><td><b>{html.escape(n)}</b></td></tr>' for y, n in PRES) + '''</tbody></table></div></div></details></div>'''),
 sec('maps', 3, 'Our venues and maps', f'''<p class="lead">QOC maintains orienteering maps for 75 venues across Virginia, Maryland, Delaware and Pennsylvania, from regional parks to university campuses.</p>
<div class="cols-2">
<figure class="fig" style="margin:0"><div class="frame" style="aspect-ratio:1"><img src="{MAPS['pwf']}" alt="Orienteering map excerpt of Prince William Forest Park" loading="lazy"></div><figcaption>Prince William Forest Park, Turkey Run Ridge.</figcaption></figure>
<div><h3>Licensing our maps</h3><p class="muted">Directors of non-QOC events, such as JROTC events or adventure races, can license QOC maps: $3 a copy for one-time non-profit use, $5 a copy for commercial use. Allow time for customization, printing and delivery. Maps aren't licensed for individual use.</p>
<p><a href="{Q}/content/our-venues-and-maps">Browse all 75 venues</a></p></div>
</div>'''),
 sec('policies', 4, 'Policies and club information', f'''<div class="cards">
<a class="card" href="{Q}/content/qoc-code-conduct"><h3>Code of conduct</h3><p>How we treat each other at events and online.</p></a>
<a class="card" href="{Q}/content/environmental-principles"><h3>Environmental principles</h3><p>How we look after the parks we use.</p></a>
<a class="card" href="{Q}/content/sportident-epunch-info"><h3>E&#8209;punch information</h3><p>SportIdent cards, and where to buy one.</p></a>
<a class="card" href="{Q}/content/qoc-clothing-more"><h3>Clothing and more</h3><p>QOC orienteering tops and gear.</p></a>
<a class="card" href="{Q}/content/event-crew-documents-forms"><h3>Event crew documents</h3><p>Forms and guides for event volunteers.</p></a>
<a class="card" href="{Q}/content/qoc-board-director-meeting-minutes"><h3>Board minutes</h3><p>Records of board meetings.</p></a>
</div>'''),
])
sheet_page('about-club.html', 'About the club', "QOC's history since 1967, its board, its 75 mapped venues and club policies.",
           ac_hero, [('history', 'History'), ('leadership', 'Leadership'), ('maps', 'Venues and maps'), ('policies', 'Policies')], ac_secs)

# ------------------------------------------------------------------ Contact
ct_hero = hero('Contact', 'Contact the club',
    'Questions about an event, groups, membership or map licensing. QOC is run by volunteers, so allow a little time for a reply.')
ct_body = ct_hero + f'''
<div class="wrap" style="padding-top:clamp(40px,5vw,64px);padding-bottom:clamp(48px,6vw,96px)">
  <div class="cols-2" style="grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);align-items:start">
    <section aria-labelledby="form-t">
      <h2 id="form-t">Send a message</h2>
      <form class="form" id="contact-form" novalidate>
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" autocomplete="name" required><span class="msg">Please enter your name.</span></div>
        <div class="field"><label for="f-email">Your email</label><input id="f-email" name="email" type="email" autocomplete="email" required><span class="msg">Please enter an email address we can reply to.</span></div>
        <div class="field"><label for="f-cat">What it's about</label><select id="f-cat" name="category" required><option value="">Choose one</option><option>Information request</option><option>An upcoming event</option><option>Groups and Scouts</option><option>Membership</option><option>Map licensing</option><option>Website feedback</option><option>Other</option></select><span class="msg">Please choose a topic.</span></div>
        <div class="field"><label for="f-subject">Subject</label><input id="f-subject" name="subject"></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required></textarea><span class="msg">Please write a message.</span></div>
        <div><button class="btn btn-navy" type="submit">Send message {ARROW}</button></div>
      </form>
      <div class="form-done" id="form-done" role="status" tabindex="-1"><b>This is a design prototype.</b> In the finished site, this form will send your message to QOC's volunteers. Nothing has been sent.</div>
    </section>
    <aside>
      <div class="callout" style="margin-top:0"><b>About a specific event?</b> Each event page has a contact form for its event director, who knows that event best.</div>
      <h3>Who looks after what</h3>
      <ul class="board" style="grid-template-columns:1fr">
        <li><b>Dennis Doherty</b><span>President</span></li>
        <li><b>David &amp; Reiko Rager</b><span>Events in Maryland and D.C.</span></li>
        <li><b>Aaron Linville</b><span>Events in Virginia</span></li>
      </ul>
      <p class="muted">Group leaders: contact the event director in advance for large groups. Map licensing: $3 a copy non-profit, $5 commercial.</p>
    </aside>
  </div>
</div>'''
page('contact.html', 'Contact', 'Contact the Quantico Orienteering Club about events, groups, membership or map licensing.', ct_body)
