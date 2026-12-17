"""
All the words and pictures on the site live here.

Edit this file, then run `python3 build.py` to rebuild the pages.
- Images go in /images. List them in "images"; the first one is the cover.
- "videos" maps an image to a looping video that plays in its place.
- Empty fields ("") are simply left off the page.
"""

NAME = "Adam Smajstrla"
CREDENTIAL = "MBA"          # shown after the name everywhere: "Adam Smajstrla, MBA"
TITLE = "Creative Director & Product Designer"
LOCATION = "Central Florida"
LINKEDIN = "https://www.linkedin.com/in/adam-smajstrla/"
DRIBBBLE = "https://dribbble.com/smaj"
EMAIL = "adamsmajstrla@gmail.com"      # add an email to show it on the site
RESUME = ""     # e.g. "files/adam-smajstrla-resume.pdf"
PORTRAIT = "images/adam-smajstrla.webp"

# Color palette trial. "vista" loads assets/palette-vista.css ("burgundy" the older trial);
# set to "" for the original black-and-white colors.
PALETTE = "vista"

INTRO = "A visual problem solver for brands, products and the spaces in between."

ABOUT = [
    "I'm a visual problem solver: a creative director and product designer located in Central Florida, currently working at The Walt Disney Company as a senior product designer.",
    "For over 15 years, I've designed across theme parks, hospitality, higher education, insurance and tech, from Disney's design systems to an award-winning restaurant brand at Hawkers.",
    "I pair intuition with research and data, and I give teams the structure to ship great work without losing a brand's personality.",
]
HIGHLIGHTS = [
    "Built the Hawkers website in house, saving about $50K in agency fees, and grew its traffic 500% over three years",
    "Produced the Hawkers 40-page brand guidelines, menus, packaging, interiors and murals",
    "Created new design systems for Asbestos.com that lifted many key search terms to the first or second Google result",
    "Designed and launched Red 6's website from concept to launch",
]
# (company, role, years, shown before "Show more")
EXPERIENCE = [
    ("The Walt Disney Company", "Senior Product Designer (contract)", "2026–now", True),
    ("The Palm Medspa + Wellness", "Director of Brand & Operations (consultant)", "2025–2026", True),
    ("The Walt Disney Company", "Product Designer, design systems", "2024–2025", True),
    ("Launch That (Asbestos.com)", "Senior Product Designer", "2023–2024", True),
    ("Red 6", "Senior Graphic and Web Designer", "2023", True),
    ("Hawkers Asian Street Food", "Creative Director", "2018–2022", True),
    ("University of Central Florida", "Graphic Designer", "2015–2018", True),
    ("American Integrity Insurance", "Graphic Design and Marketing", "2013–2015", False),
    ("Tower Hill Insurance Group", "Graphic Designer", "2012–2013", False),
    ("Reynolds and Reynolds", "Graphic Designer", "2011–2012", False),
]
# (award, project, year) — American Advertising Federation unless noted
AWARDS = [
    ("Central Florida Art Director of the Year", "American Advertising Federation", "2022"),
    ("Gold ADDY", "Gan Bei takeout bag", "2022"),
    ("Silver ADDY", "Hawkers brunch menu", "2022"),
    ("Silver ADDY", "Dumplings and Dragons mural", "2022"),
    ("Silver ADDY", "Hawkers 10th birthday campaign", "2022"),
    ("Best of Show, Out of Home", "Gan Bei mural", "2021"),
    ("Best Breadth of Work", "Hawkers Asian Street Food", "2021"),
    ("Gold ADDY", "Gan Bei mural", "2021"),
    ("Gold ADDY", "Hawkers noodle tiger shirt", "2021"),
    ("District Silver ADDY", "Gan Bei takeout bag", "2021"),
    ("Gold Circle of Excellence", "CASE", "2018"),
    ("5 Awards of Excellence", "UCDA", ""),
    ("40+ ADDY awards in total", "Hawkers, UCF and more", "2015–2022"),
]
AWARDS_NOTE = "ADDY: American Advertising Federation. CASE: Council for Advancement and Support of Education. UCDA: University and College Designers Association."
# (what, where, years)
EDUCATION = [
    ("MBA", "University of Central Florida", "2020"),
    ("BFA, Graphic Design", "University of Central Florida", "2011"),
    ("AIGA Mentor", "University of Central Florida", "2019–2023"),
]
MENTORSHIP = [
    "Led and developed an in-house team of designers, photographers and videographers at Hawkers, supporting 13 restaurants",
    "Hired and trained the team at The Palm Medspa + Wellness while building its brand and operations",
    "Contributed to Disney's shared design system, writing the patterns and guidelines other designers build from",
    "Directed campus photoshoots and collaborated with a 20-person creative team at UCF",
]

# Prompts shown on a case study until its section is written.
CASE_STUDY_PROMPTS = {
    "The problem": "What was broken or missing, for whom, and why it mattered to the business.",
    "Research": "What you learned and how: interviews, analytics, audits, competitive review.",
    "Process": "Key flows, wireframes and iterations. Show one decision you changed your mind on.",
    "The solution": "The final design and the reasoning behind its most important choices.",
    "Outcome": "Results with numbers where you have them, and what you'd do next.",
}

UX = [{'slug': 'vista-parks-visual-design',
  'title': 'Parks Visual Design Strategy',
  'type': 'Visual design and color strategy',
  'client': 'The Walt Disney Company',
  'year': '2026',
  'date': '2026',
  'role': 'Senior Product Designer',
  'result_label': 'Framework',
  'result': 'Every color has a role',
  'summary': "A color and visual hierarchy refresh for Disney's parks app, and a dark mode that adapts to "
             'the park around each guest.',
  'box_cover': 'images/vista/vista-box.webp',
  'encrypt_images': True,
  'images': ['images/vista/vs-home-before-after.webp',
             'images/vista/vs-nav-before.webp',
             'images/vista/vs-nav-after.webp',
             'images/vista/vs-lineup.webp',
             'images/vista/vs-roles-cards.webp',
             'images/vista/vs-structure.webp',
             'images/vista/vs-emphasis.webp',
             'images/vista/vs-expression.webp',
             'images/vista/vs-hierarchy.webp',
             'images/vista/vs-trips-after.webp',
             'images/vista/vs-haunted.webp',
             'images/vista/vs-appearance.webp',
             'images/vista/vs-after-dark.webp',
             'images/vista/vs-dark-lineup.webp',
             'images/vista/vs-wayfinding.webp'],
  'videos': {},
  'notes': {'images/vista/vs-home-before-after.webp': ['Home, before and after',
                                                     'The current home screen (left) and the new one (right): '
                                                     'brighter castle art, a bolder welcome and firmer cards.'],
            'images/vista/vs-lineup.webp': ['The refreshed app',
                                            'Trip home, My Trips, Day View, Explore and More in the new visual '
                                            'direction: a deeper canvas, firmer cards, bolder color and Liquid Glass '
                                            'navigation.'],
            'images/vista/vs-nav-before.webp': ['Where we started',
                                                'The app today. Clean, but flat: pale surfaces, soft card edges and '
                                                'color that rarely signals what matters.'],
            'images/vista/vs-nav-after.webp': ['The same screens, refreshed',
                                               'Richer art, bolder type and clearer cards. Layouts stay the same, so '
                                               'guests still know their way around.'],
            'images/vista/vs-roles-cards.webp': ['Every color has a role',
                                           'Three roles decide where color goes. Structure brings clarity to every '
                                           'screen, emphasis flags what matters now, and expression saves bold color '
                                           'for featured moments. Vista stays simple and modern; the parks layer adds '
                                           'whimsy and vibrance.'],
            'images/vista/vs-structure.webp': ['Structure: clarity on every screen',
                                               'A deeper base canvas, 1px tinted card borders and stronger elevation '
                                               'help cards stand apart, even in bright sun.'],
            'images/vista/vs-emphasis.webp': ['Emphasis: what matters now',
                                              'One deep, high-contrast indigo surface marks timely moments: tasks '
                                              'still waiting before a trip, and the next thing to do in the park, like '
                                              'a Lightning Lane or a mobile order ready for pickup.'],
            'images/vista/vs-expression.webp': ['Expression: vibrant and brand-forward',
                                                'Bold gradients are saved for things with a real tie to the park, '
                                                'like featured content, tickets and parking vouchers, along with more '
                                                'vivid illustration.'],
            'images/vista/vs-hierarchy.webp': ['Scale and hierarchy',
                                               'Trip Overview, before and after. Bolder date tabs make the calendar '
                                               'easy to scan, the checklist shows progress, tiles lead with the value, '
                                               'and park hours get larger art and text.'],
            'images/vista/vs-trips-after.webp': ['Trips, refreshed',
                                                 'My Trips, the trip checklist, park admission and parking vouchers '
                                                 'in the new style.'],
            'images/vista/vs-haunted.webp': ['Dark at noon',
                                             'Our guest scenario. A guest checks lunch plans outside Haunted Mansion '
                                             'in daylight, then steps inside. A park beacon could tell the app '
                                             'they\'re indoors, so My Plans opens in deep navy instead of a bright '
                                             'flash.'],
            'images/vista/vs-appearance.webp': ['Follow the device, opt in at the park',
                                                'The app matches the device by default, with always light and always '
                                                'dark as options. Guests can turn on Adapt to Park Lighting in '
                                                'settings, or say yes when prompted at sunset or at a dimly lit '
                                                'attraction.'],
            'images/vista/vs-after-dark.webp': ['A parks palette after dark',
                                                'Deep navy behind lighter blue cards keeps trip details easy to scan, '
                                                'and the selected tab stays easy to find. The daytime castle gives way '
                                                'to lit spires, so it feels like the same trip in either theme.'],
            'images/vista/vs-dark-lineup.webp': ['The whole app at night',
                                                 'Home, the map, Day View, Explore and More in dark mode. On the map, '
                                                 'guests can find their way by the same lit landmarks they see around '
                                                 'them.'],
            'images/vista/vs-wayfinding.webp': ['Finding the way home',
                                                'A concept for after the fireworks: the map lights up familiar '
                                                'landmarks and a walking route to the park exit, linking what\'s on '
                                                'screen to the world around the guest.']},
  'story': [('The challenge',
             'Screens felt flat and were hard to scan in bright sun, and color carried little meaning. The app '
             'also needed a dark mode that fits a day at the parks.'),
            ('Goals',
             '- Easy to read and scan at a glance, in any light\n'
             '- Unmistakably Disney: whimsical, playful, vibrant and immersive'),
            ('What changed',
             '- Structure: deeper background, firmer card edges, stronger elevation\n'
             '- Emphasis: one deep indigo surface for timely moments\n'
             '- Expression: bold gradients for featured content, tickets and vouchers\n'
             '- Hierarchy: clearer grouping, deliberate scale and themed type'),
            ('Adaptive dark mode',
             '- Follow the device by default, with always light or always dark\n'
             '- Let guests opt in to Adapt to Park Lighting, at sunset or in dim queues\n'
             '- Pilot park beacons in one queue to test the switch\n'
             '- Explore ambient light sensing with Apple'),
            ('Team',
             'Designed as Senior Product Designer, alongside Matt Wells, Lead Product Designer.')]},
 {'slug': 'disney-dark-mode',
  'title': 'Parks Dark Mode',
  'type': 'Product design and design systems',
  'client': 'The Walt Disney Company',
  'year': '2026',
  'date': '2026',
  'role': 'Senior Product Designer',
  'result_label': 'Components themed',
  'result': '60+',
  'summary': "A dark theme for Disney's parks app, built into the Vista design system.",
  'box_cover': 'images/disney/dark-mode-box-v2.webp',
  'images': ['images/disney/dark-mode-phones-v2.webp',
             'images/disney/dark-mode-light-dark.webp',
             'images/disney/dark-mode-outline-vs-none.webp',
             'images/disney/dark-mode-components.webp',
             'images/disney/dark-mode-collection.webp',
             'images/disney/dark-mode-backgrounds.webp',
             'images/disney/dark-mode-checklist.webp',
             'images/disney/dark-mode-alerts.webp'],
  'story': [('The problem', 'Guests use the app all day, often in the dark. It had no dark theme.'),
 ('Why dark mode',
  '- Saves battery\n- Easier viewing at night\n- Less glare in dark rides and indoor queues'),
 ('The approach',
  '- Built dark mode into Vista, so every component switches with tokens\n'
  '- Reviewed every component side by side in light and dark\n'
  '- Tested the theme on real parks app screens'),
 ('Roadblocks',
  '- Split an overloaded "inverse" token so text on brand colors stays white\n'
  '- Capped how light brand colors can go, so white text keeps its contrast\n'
  '- Tuned toasts, disabled states, map pins and menus for contrast\n'
  '- Flagged illustrations, like the home screen castle, that need redrawing for dark backgrounds')],
  'notes': {'images/disney/dark-mode-light-dark.webp': ['The new design, in light and dark',
                                               'Home and Explore in the new design direction, with Liquid Glass '
                                               'navigation, a clearer visual hierarchy and bolder color. Dark mode '
                                               'carries the same look, not a flipped copy of light.'],
 'images/disney/dark-mode-outline-vs-none.webp': ['Depth without shadows',
                                                  'Shadows disappear on dark backgrounds, so we needed another way '
                                                  'to make cards stand out. We tested the Trip Day View with outlines '
                                                  '(left) and without (right) to see how lighter surfaces, borders and '
                                                  'color could show hierarchy on their own.'],
 'images/disney/dark-mode-alerts.webp': ['Alert components',
                                        'Status colors become deep tinted fills, so success, warning, error '
                                        'and info stay distinct without glowing.'],
 'images/disney/dark-mode-backgrounds.webp': ['Finding the right background',
                                              'Plain dark felt flat. Soft blue and purple gradients brought '
                                              'back the Disney magic while staying easy on the eyes.'],
 'images/disney/dark-mode-checklist.webp': ['Trip checklist',
                                           'On dark, cards separate with lighter surfaces instead of '
                                           'shadows.'],
 'images/disney/dark-mode-collection.webp': ['Real components, light and dark',
                                                   'Cards, search, guest lists and buttons with real content, in both themes.'],
            'images/disney/dark-mode-components.webp': ['Every component, in both themes',
                                             'Each component checked in light and dark, so a selected date '
                                             'or active toggle is just as clear at night.'],
 'images/disney/dark-mode-phones-v2.webp': ['Light and dark, side by side',
                                            'The same screen in both themes, scrolling together.']},
  'videos': {},
  'phones': {'src': 'images/disney/dark-mode-phones-v2.webp',
             'light': 'images/disney/screen-light.webp',
             'dark': 'images/disney/screen-dark.webp',
             'tabs_light': 'images/disney/tabs-light.webp',
             'tabs_dark': 'images/disney/tabs-dark.webp',
             'status_light': 'images/disney/status-dark-text.webp',
             'status_dark': 'images/disney/status-light-text.webp'}},
 {'slug': 'liquid-glass-duo',
 'title': 'iOS Liquid Glass Implementation',
 'type': 'Product strategy and navigation design',
 'client': 'The Walt Disney Company',
 'year': '2026',
 'date': '2026',
 'role': 'Senior Product Designer',
 'result_label': 'Recommendation',
 'result': 'Native glass, scored 9/10',
 'summary': "How Disney's parks app should adopt Apple's Liquid Glass, with as little change for guests as "
            'possible.',
 'box_cover': 'images/lg/lg-box-v2.webp',
 'images': ['images/lg/lg-before-after.webp',
             'images/lg/lg-tabs-home.webp',
            'images/lg/lg-scores.webp',
            'images/lg/lg-directions.webp',
            'images/lg/lg-who-controls.webp',
            'images/lg/lg-customization.webp',
            'images/lg/lg-guest-settings.webp',
            'images/lg/lg-options.webp',
            'images/lg/lg-duo-native.webp',
            'images/lg/lg-duo-split.webp',
             'images/lg/lg-phase-next.webp'],
 'videos': {},
 'notes': {'images/lg/lg-tabs-home.webp': ['Current, Liquid Glass and Duo',
                                            'Every tab was redesigned three ways: as it is today, with native '
                                            'Liquid Glass and on the foldable Duo. On Home, the content stays the '
                                            'same and only the navigation changes.'],
            'images/lg/lg-phase-next.webp': ['Phase one, then what comes next',
                                             'Phase one changes only the tab bar. The header controls, date tabs, '
                                             'search bar and drawers move to Liquid Glass in later releases.'],
            'images/lg/lg-before-after.webp': ['Before and after',
                                         "The Trip screen today, and with Liquid Glass. Same tabs, same icons, same layout. The tab bar and header buttons become glass."],
           'images/lg/lg-scores.webp': ['Three directions, scored',
                                       'Native with minimal change scored highest. A custom glass look '
                                       'scored lowest.'],
           'images/lg/lg-directions.webp': ['The three directions',
                                           'Left to right: native with minimal change, native plus a '
                                           'navigation cleanup, and a custom glass look.'],
           'images/lg/lg-who-controls.webp': ['Who controls what',
                                              'What we design, what Apple controls and what each guest can '
                                              'change.'],
           'images/lg/lg-customization.webp': ['How custom can it get?',
                                               'From fully native to changes that break the glass. Our '
                                               'ceiling: our icons, our brand color and one tinted button.'],
           'images/lg/lg-guest-settings.webp': ['Every guest setting',
                                                'Native bars adapt to all six settings automatically. A '
                                                'custom bar adapts to none.'],
           'images/lg/lg-options.webp': ['Every Liquid Glass option',
                                         'Each feature Apple offers, rated for our first release. A sample '
                                         'from the tab bar.'],
           'images/lg/lg-duo-native.webp': ['Ready for the iPhone Duo',
                                           "Native tabs move into the Duo's side strip by the camera on their own, on both the outer and inner displays. One more reason to go native."],
           'images/lg/lg-duo-split.webp': ['A future phase for the Duo',
                                          'On the open Duo, a split view could show a list beside its details, and the map beside a side panel. Parked until the Duo is a priority.']},
 'story': [('The problem',
             'Apps built with the new iOS SDK get Liquid Glass automatically, and Apple will require it starting '
             'April 2027. Our bottom navigation was already native, but the top navigation mixed native and '
             'Flutter screens.'),
            ('The goal',
             'Adopt native Liquid Glass navigation in the Walt Disney World and Disneyland apps, so they look '
             "current, stay accessible, work on the Duo and are ready for Apple's deadline."),
            ('My approach',
            '- Learned from a Disney team that had already shipped Liquid Glass\n'
            '- Mapped what we control, what Apple controls and what guests can change\n'
            '- Cataloged every Liquid Glass option and rated it for our app\n'
            '- Designed and scored three directions'),
           ('The decision',
            '- Ship native Liquid Glass with minimal change: same tabs, same icons\n'
            '- Move Search into the round button beside the tab bar\n'
            '- Follow with a navigation cleanup in a later release\n'
            '- Avoid a custom glass look'),
           ('The iPhone Duo',
           '- The work started with the foldable iPhone Duo and its new layouts\n'
           '- Native tabs move into the Duo\'s side strip automatically, which made native the clear choice\n'
           '- A custom side rail would have repeated what the system already does (3/10)\n'
           '- A split view for the open Duo has the biggest payoff, so it\'s saved for a later phase'),
          ('Why native',
            '- Our tab bar is already native, so the lift is low\n'
            '- Follows every accessibility setting and dark mode\n'
            '- Keeps icons readable over busy images\n'
            '- Updates with each iOS release for free\n'
             '- Custom navigation is costly to maintain and riskier for accessibility'),
            ('Next steps',
             '- Add the Liquid Glass navigation to the UI kit\n'
             '- Audit which screens still use Flutter headers\n'
             '- Bring header controls, search and drawers to Liquid Glass\n'
             '- Extend the work to the Disney Cruise Line and Aulani apps'),
            ('Team',
             'Designed with Matt Wells, Miah Boncha and Sarah Goldberg.')]},
 {'slug': 'parks-map-pins',
  'title': 'Parks Map Pins',
  'type': 'Component redesign for light and dark',
  'client': 'The Walt Disney Company',
  'year': '2026',
  'date': '2026',
  'role': 'Senior Product Designer',
  'result_label': 'Outcome',
  'result': 'One pin system for light and dark',
  'summary': "A redesign of the map pins in Disney's parks app. It started as a dark mode fix and became a "
             'rethink of how every pin reads, stands out and responds to touch.',
  'box_cover': 'images/mp/mp-box-v2.webp',
  'images': ['images/mp/mp-hero.webp',
             'images/mp/mp-old.webp',
             'images/mp/mp-compare-v2.webp',
             'images/mp/mp-pills.webp',
             'images/mp/mp-new.webp'],
  'videos': {},
  'notes': {'images/mp/mp-hero.webp': ['One pin system, light and dark',
                                        'The new pins on the Magic Kingdom map. The same components work on the '
                                        'daytime map and the dark map, with no one-off fixes.'],
            'images/mp/mp-old.webp': ['Where it started',
                                       "Today's pins in light (left) and translated straight to dark (right), "
                                       'unselected on top and selected below. In dark, the default pin nearly '
                                       'disappears, and selected pins flip between dark and light from one state '
                                       'to the next.'],
            'images/mp/mp-labels.webp': ['Labels that read like a map',
                                          "Today's labels use white text with a dark outline, the reverse of the "
                                          'dark text on a light halo that people know from other maps. The new '
                                          'labels flip it, and the pins get a lighter, outlined shape that sits '
                                          'cleanly on busy map art.'],
            'images/mp/mp-compare-v2.webp': ['Before and after',
                                           'The time pin and the warning pill, old and new. Higher contrast and '
                                           'outlined shapes make each pin easier to read and to tell apart, and '
                                           'every state changes by a consistent, gentler step. Beyond '
                                           'accessibility, the refresh brings the pins closer to the Disney Japan '
                                           'parks maps and lifts the visual design across the app and site.'],
            'images/mp/mp-pills.webp': ['Pill hover and pressed study',
                                         'Pills carry wait times and alerts, so we tested six ways their hover and '
                                         'pressed states could behave in dark, against the current pill on the left. '
                                         'Round one tried matching the pins, stepping darker and a softer color ramp. '
                                         'Round two refined what worked, and the strongest ideas moved into '
                                         'prototypes.'],
            'images/mp/mp-new.webp': ['The final states',
                                       'Default, hover and pressed for every pin type, in light and dark. Hover '
                                       'is a gentle tint on every pin, and pressed is a clear, filled state, so no '
                                       'pin jumps more than another.']},
  'story': [('The problem',
             "Dark mode exposed it. The pins couldn't simply be inverted for a dark map, and looking at them in "
             'both themes revealed deeper issues.'),
            ('What we found',
             '- Labels were inverted: white text with a dark outline, the opposite of other maps\n'
             '- Pins blended into busy map art\n'
             '- Weak text hierarchy and color contrast\n'
             '- Hover changed some pins drastically and others barely at all'),
            ('The approach',
             '- Audited every pin type and state in light and dark\n'
             '- Studied pill hover and pressed states across six options\n'
             '- Prototyped the strongest options on a real map\n'
             '- Combined the best of each: hover from one, pressed from another, selected from a third'),
            ('The result',
             '- Dark labels on a light halo, like other maps\n'
             '- Outlined pins that stand out on light and dark maps\n'
             '- Subtle, consistent hover and a clear pressed state\n'
             '- One component set with light and dark variants')]},
 {'slug': 'asbestos-com',
  'title': 'Asbestos.com homepage',
  'type': 'UX and web design',
  'client': 'Asbestos.com',
  'client_url': 'https://www.asbestos.com/',
  'year': '2024',
  'date': 'February 2024',
  'role': 'UX and web design',
  'result': 'Creating frictionless conversions',
  'summary': 'A homepage redesign that builds trust and gets visitors to the right content faster.',
  'story': [('The problem',
  'A huge medical resource for an audience mostly 65 and older. The amount of information made it hard to '
  'find what they needed.'),
 ('The solution',
  '- Trust signals near the top\n'
  "- A bigger call to action for the free guide, the site's top converter\n"
  '- Entry points for patients, caregivers and medical professionals\n'
  '- Better search')],
  'images': ['images/site/hero3-bright.webp',
             'images/site/Before-and-After.webp',
             'images/site/on-screen-asbestos.webp',
             'images/site/homepage-3.webp',
             'images/site/nav-comp.webp',
             'images/site/homepage-2.webp',
             'images/site/homepage-6.webp',
             'images/site/video-5.webp',
             'images/site/full-homepage.webp'],
  'videos': {'images/site/homepage-3.webp': 'images/site/homepage-3.mp4',
             'images/site/nav-comp.webp': 'images/site/nav-comp.mp4',
             'images/site/video-5.webp': 'images/site/video-5.mp4'},
  'notes': {'images/site/Before-and-After.webp': ['Before and after',
                                       'Old on the left, new on the right. Blue is now saved for calls to '
                                       'action, and custom video replaces stock photos.'],
 'images/site/full-homepage.webp': ['Full page', 'The complete redesigned homepage.'],
 'images/site/homepage-2.webp': ['New comparison component',
                                 "Shows the benefits of working with the site's patient advocates, which led "
                                 'to more case signings.'],
 'images/site/homepage-6.webp': ['Mobile mockups', 'The redesigned homepage on mobile.'],
 'images/site/nav-comp.webp': ['New navigation component',
                               'Puts search first and groups the most-visited pages by audience.'],
 'images/site/video-5.webp': ['Mobile functionality',
                              'Added motion to a mobile experience that used to be static.']}},
 {'slug': 'asbestos-com-back-page',
  'title': 'Asbestos.com back pages',
  'box_cover': 'images/site/asbestos-back-pages-box-v2.webp',
  'type': 'UX and web design',
  'client': 'Asbestos.com',
  'client_url': 'https://www.asbestos.com/',
  'year': '2024',
  'date': 'July 2024',
  'role': 'UX and web design',
  'result': 'Conversions up 17%, Google ranking up 2 points on average',
  'summary': 'A new article template that moves the most important content above the fold.',
  'story': [('The problem',
  '- Key content sat too low on the page\n'
  '- Large videos got little engagement\n'
  '- The main call to action was easy to miss'),
 ('The solution',
  '- A smaller video, with trust signals and authorship moved up\n'
  '- A sticky sidebar that keeps the call to action in view\n'
  '- Clearer type and a higher-contrast table of contents')],
  'images': ['images/site/template-featured.webp',
             'images/site/before-after-ux-test.webp',
             'images/site/Full-template.webp',
             'images/site/before-and-after-1.webp',
             'images/site/Typography-Update-New-remix-1.webp',
             'images/site/mobile.webp',
             'images/site/pull-quote.webp'],
  'videos': {'images/site/Full-template.webp': 'images/site/Full-template.mp4',
             'images/site/Typography-Update-New-remix-1.webp': 'images/site/Typography-Update-New-remix-1.mp4'},
  'notes': {'images/site/Full-template.webp': ['Sidebar',
                                    'A sticky sidebar fits more above the fold and keeps the call to action '
                                    'visible while reading.'],
 'images/site/Typography-Update-New-remix-1.webp': ['Sticky navigation',
                                                    'The navigation reappears as you scroll up, so readers '
                                                    'never have to go back to the top.'],
 'images/site/before-after-ux-test.webp': ['Before and after',
                                           'Old on the left, new on the right: a smaller video, a stronger '
                                           'call to action and related articles moved to the sidebar.'],
 'images/site/before-and-after-1.webp': ['Profile pages',
                                         'More white space and collapsible sections cut the clutter.'],
 'images/site/mobile.webp': ['Mobile mockups', 'The new template on mobile.'],
 'images/site/pull-quote.webp': ['New pull quote style', 'A bolder pull quote for key statements.']}},
 {'slug': 'red-6-ar',
  'title': 'Red 6 AR website',
  'type': 'Web design',
  'client': 'Red 6',
  'client_url': 'https://www.red6ar.com/',
  'year': '2023',
  'date': 'January 2023',
  'role': 'Web design and development',
  'result': '',
  'summary': 'A minimal, modern website for an AR company that trains fighter pilots.',
  'story': [('The problem', 'Red 6 needed a sleek site that shows off its technology without getting in the way.'),
 ('The solution',
  '- A dark, cinematic look with bold imagery and video\n'
  '- Simple navigation and clear calls to action\n'
  '- Complex AR products told as a clear, visual story')],
  'images': ['images/site/Untitled-1.webp',
             'images/site/original-ae1aba409bcef10cc8902e2d34af971f.webp',
             'images/site/original-a848813faa7e65c0ed97d736165d2ad2.webp',
             'images/site/ATARS-Red-6.webp'],
  'videos': {'images/site/original-a848813faa7e65c0ed97d736165d2ad2.webp': 'images/site/original-a848813faa7e65c0ed97d736165d2ad2.mp4'},
  'notes': {'images/site/ATARS-Red-6.webp': ['Full product page', 'The full ATARS product page.'],
 'images/site/original-a848813faa7e65c0ed97d736165d2ad2.webp': ['Homepage',
                                                                'Video front and center in the hero.'],
 'images/site/original-ae1aba409bcef10cc8902e2d34af971f.webp': ['Layout',
                                                                'Dark colors, bold imagery and clear calls '
                                                                'to action, from homepage to product pages.']}}]

# ---------------------------------------------------------------------------
# Brand section. Client pages group pieces (by slug from PIECES) under
# headings; selected work is everything shown as its own page.
# ---------------------------------------------------------------------------
BRAND_PROMPTS = {
    "The brief": "What the client needed and the problem the brand had to solve.",
    "My role": "What you owned: creative direction, illustration, design, production partners.",
    "The system": "How the pieces work together: mascot, type, color, voice, and where it shows up.",
}

CLIENTS = [
 {'slug': 'environmental-design',
  'title': 'Environmental design',
  'type': 'Murals, neon, wall wraps and signage',
  'client': 'Hawkers Asian Street Food and UCF',
  'year': '2015–2022',
  'date': '2015–2022',
  'role': 'Environmental design and art direction',
  'result': 'Best of Show, Out of Home ADDY',
  'description': 'Spaces people walk into: hand-painted murals and custom neon for Hawkers restaurants, and '
                 'large-format wall wraps, vehicle wraps and billboards for UCF.',
  'cover': 'images/site/hawkers-neon-interior.webp',
  'box_cover': 'images/site/hawkers-neon-interior.webp',
  'crop': '37.9% center',
  'gallery': ['images/site/hawkers-interior-masks.webp',
              'images/site/gan-bei-neon-wall.webp',
              'images/site/gan-bei-garden-mural-photo.webp'],
  'notes': {'images/site/hawkers-interior-masks.webp': ['Restaurant interior',
                                                        'A Hawkers dining room: hand-painted mask mural, '
                                                        "custom neon and the brand's colors carried through "
                                                        'the space.'],
            'images/site/gan-bei-neon-wall.webp': ['Gan Bei neon wall',
                                                   'The bar at Gan Bei, layered with poster collage and '
                                                   'custom neon signs, including the Gan Bei bicycle mark.'],
            'images/site/gan-bei-garden-mural-photo.webp': ['Gan Bei Garden mural',
                                                            'The finished Gan Bei Garden mural, painted on '
                                                            'site, a busy street scene of diners, shops and '
                                                            'lanterns.'],
            'images/site/hawkers-neon-interior.webp': ['Hawkers neon interior',
                                                       'Neon, signage and poster collage layered through a '
                                                       'Hawkers dining room.']},
  'story': [('The brief',
             'At both Hawkers and UCF, a big part of the job was turning walls into part of the brand. At '
             'Hawkers, every restaurant needed to feel like stepping onto a street in Asia. At UCF, campus '
             'spaces and public places across Orlando needed to carry the university brand at a large scale.'),
            ('My role',
             'I designed most of these pieces myself and drew them by hand before they went up on the walls. '
             'At Hawkers I also painted multiple murals on location by hand. At UCF I designed wall wraps, '
             'wayfinding and out-of-home campaigns.'),
            ('The system',
             '- Layered street posters at Hawkers, hand-installed on the walls to recreate the way ads stack on '
             'top of each other on the streets of Asia\n'
             '- Custom neon signs for Hawkers restaurants\n'
             '- Hand-painted murals, done on location\n'
             '- Wall wraps at the UCF Downtown campus and Millican Hall\n'
             '- Wayfinding for UCF\n'
             '- Wall wraps at Orlando International Airport (MCO)\n'
             '- Bus wraps and billboards')],
  'groups': [('Hawkers murals', ['gan-bei-garden-mural', 'dumplings-and-dragons-mural', 'custom-neons']),
             ('Hawkers neon signs',
              ['spicy-smile-neon-sign',
               'nice-buns-neon',
               'neon-cocktails',
               'drink-like-a-fish-neon-sign',
               'asian-neon-masks',
               'nom-neon',
               'lucky-cat-stamp-neon',
               'the-great-wave-neon']),
             ('UCF wall wraps and outdoor',
              ['ucf-mba-downtown-wall-wrap',
               'ucf-champions-wall-wrap',
               'ucf-wall-wrap',
               'ucf-wall-wrap-mural',
               'big-dreams-orlando-airport-wallwrap',
               'orlando-downtown-wall-wrap',
               'ucf-marketing-wall-wrap',
               'bus-wrap',
               'ucf-vs-auburn-chick-fil-a-peach-bowl-billboard'])]},
 {'slug': 'ucf',
  'title': 'UCF branding',
  'type': 'Editorial, admissions and print design',
  'client': 'University of Central Florida',
  'year': '2015–2018',
  'description': 'Three years of environmental graphics, admissions publications, Pegasus magazine editorial '
                 'and campus spirit work for the University of Central Florida.',
  'role': 'Graphic designer',
  'result': 'Multiple ADDY and CASE Awards',
  'story': [('The brief',
             "UCF is one of the largest universities in the country, and its main marketing department sets the "
             "look for everything from the alumni magazine to student IDs. The work had to feel like one brand "
             "across print, web, campus spaces and video."),
            ('My role',
             'As a graphic designer in the central marketing department, I helped build and carry the UCF brand. '
             'I focused mostly on layout and editorial design, created custom illustrations, and art directed '
             'other designers, illustrators and video shoots.'),
            ('The system',
             '- Pegasus, the quarterly alumni magazine, made with a team of 10 designers and project managers\n'
             '- Admissions materials for future students\n'
             '- Wall wraps and murals across campus\n'
             '- Websites, including the UCF homepage\n'
             '- Art direction for video shoots\n'
             '- Custom illustration, stickers, student IDs and spirit pieces')],
  'groups': [('Admissions',
              ['ucf-viewbook',
               'ucf-viewbook-full-magazine',
               'ucf-big-is-editorial-spread',
               'ucf-book-cover-idea',
               'ucf-downtown-campus-spread',
               'be-a-part-of-something-big',
               'this-is-big-ucf-landing-page',
               'ucf-campaign-website-impact']),
             ('Pegasus magazine',
              ['all-the-buzz-honey-bee-editorial',
               'hand-drawn-flower-illustration',
               'drive-on-editorial-racing-story',
               'ucf-student-debt-infographic',
               'ucf-global-distribution-infographic',
               'pegasus-the-space-issue',
               'citronaut-spread-for-ucf-alumni-magazine',
               'space-shuttle-discovery',
               'international-space-station',
               'ucf-old-mascot-the-citronaut']),
             ('Spirit and merch',
              ['ucf-knights-sticker',
               'pegasus-sticker',
               'ucf-knights-lapel-pin-concept',
               'knightro-poster-charge-on',
               'laser-cut-wood-press-poster',
               'ucf-student-id-concept'])],
  'cover': 'images/work/ucf-cover.webp',
  'box_cover': 'images/site/ucf-pegasus-covers.webp',
  'crop': '52% center'},
 {'slug': 'hawkers-brunch',
  'title': 'Hawkers brunch',
  'type': 'Brand campaign, menu and art direction',
  'client': 'Hawkers Asian Street Food',
  'year': '2022',
  'description': 'An original brunch brand for Hawkers, built from scratch and launched in six weeks. It reached over 6 million people and returned five times what it cost.',
  'cover': 'images/work/hawkers-brunch-cover.webp',
  'box_cover': 'images/work/hawkers-brunch-box.webp',
  'story': [('The idea',
             'Hawkers wanted more people through the door on weekend mornings. Instead of just adding a brunch menu, '
             'we gave brunch its own name, look and personality: a small brand that lives inside the bigger one.'),
            ('My role',
             'I came up with the concept and led it from first sketch to launch: the name and look, the menu, '
             'the photoshoot and everything people saw online.'),
            ('What we made',
             '- Printed brunch menus\n'
             '- Brunch pages on the Hawkers website\n'
             '- Augmented reality filters for Instagram\n'
             '- An interactive quiz to find your brunch order\n'
             '- Spotify playlists to set the mood\n'
             '- Email campaigns to bring guests in'),
            ('The results',
             'In just six weeks, the launch reached millions and paid for itself many times over.\n'
             '\n'
             '= 3.1M | Media impressions\n'
             '= 2.9M | Social impressions\n'
             '= 500% | Return on investment\n'
             '= 6 | Weeks from launch')],
  'groups': [],
  'gallery': ['images/site/brunch-social-grid.webp',
              'images/site/brunch-photo-hibiscus.webp',
              'images/site/brunch-menu.webp',
              'images/site/brunch-photo-butterfly.webp',
              'images/site/brunch-poster-basic.webp',
              'images/site/brunch-photo-pancakes.webp',
              'images/site/brunch-poster-rbf.webp',
              'images/site/brunch-photo-biscuits.webp',
              'images/site/brunch-poster-level-up.webp',
              'images/site/brunch-photo-mimosas.webp',
              'images/site/brunch-poster-dtb.webp',
              'images/site/brunch-photo-margarita.webp',
              'images/site/brunch-emails.webp'],
  'notes': {'images/site/brunch-social-grid.webp': ['Social campaign',
                                                    'A grid of social posts for the Brunch Better launch: '
                                                    'duotone halftone photography, oversized condensed type '
                                                    'and a tight palette of navy, yellow, lavender, green '
                                                    'and orange.'],
            'images/site/brunch-menu.webp': ['Brunch menu',
                                             'The brunch menu, front and back. Each dish gets its own color '
                                             'block and photo, with the Brunch Better cover carrying the '
                                             "campaign's halftone hands and outlined type."],
            'images/site/brunch-poster-basic.webp': ['No More Basic Brunches',
                                                     'A neighborhood poster from the campaign. Posters drove '
                                                     "sign-ups for email updates ahead of each city's "
                                                     'launch.'],
            'images/site/brunch-poster-rbf.webp': ['No More RBF',
                                                   'Resting brunch face, duh. A poster for bottomless '
                                                   'mimosas.'],
            'images/site/brunch-poster-level-up.webp': ['Level up. Squad up. Brunch up.',
                                                        'A campaign poster built around the halftone '
                                                        'hand-and-chopsticks motif.'],
            'images/site/brunch-poster-dtb.webp': ['DTB? Us too.',
                                                   'Down to brunch. A campaign poster pointing to '
                                                   'BrunchBetter.com.'],
            'images/site/brunch-emails.webp': ['Launch emails',
                                               'Emails announcing brunch by city, offering a free brunch to '
                                               'poster sign-ups, and sharing the launch date breakdown.'],
            'images/site/brunch-photo-hibiscus.webp': ['Hibiscus cooler',
                                                       'From the brunch photoshoot: each drink and dish shot '
                                                       'on a single bright color, styled with one playful '
                                                       'prop.'],
            'images/site/brunch-photo-butterfly.webp': ['Butterfly pea cocktail',
                                                        'From the brunch photoshoot.'],
            'images/site/brunch-photo-pancakes.webp': ['Pandan pancakes', 'From the brunch photoshoot.'],
            'images/site/brunch-photo-biscuits.webp': ['Korean fried chicken biscuits',
                                                       'From the brunch photoshoot.'],
            'images/site/brunch-photo-mimosas.webp': ['Bottomless mimosas', 'From the brunch photoshoot.'],
            'images/site/brunch-photo-margarita.webp': ['Brunch margarita', 'From the brunch photoshoot.']},
  'date': '2022',
  'result': '500% ROI in 6 weeks'},
 {'slug': 'hawkers-apparel',
  'title': 'Hawkers apparel',
  'type': 'Apparel and merch design',
  'client': 'Hawkers Asian Street Food',
  'year': '2021',
  'date': '2018–2022',
  'role': 'Creative director',
  'result': '8+ ADDY Awards',
  'description': 'Shirts, masks, uniforms and merch designed for Hawkers Asian Street Food, from Lunar New '
                 'Year drops to charity collaborations.',
  'cover': 'images/site/Hawkers-Apparel.webp',
  'box_cover': 'images/site/hawkers-spice-shirt-photo.webp',
  'crop': '34% center',
  'gallery': ['images/site/Other-Illos.webp',
              'images/site/hawkers_14456072.webp',
              'images/site/Certified-Trainer-Shirt-Mockup-scaled.webp',
              'images/site/certified-trainer-artwork.webp',
              'images/site/certified-trainer-process.webp',
              'images/site/Dribbble-Mockup-2.webp',
              'images/site/Hawkers-Apparel.webp',
              'images/site/02-Mask-Mockup-Perspective-View2.webp',
              'images/site/Commissary-Uniform-Grid-Mock-up-01.webp',
              'images/site/b34ffe5b35e4c396d4f7445bf05cc38c.webp',
              'images/site/hawkers_80851540.webp',
              'images/site/Geisha.webp'],
  'story': [('The brief',
             'Hawkers needed apparel that worked as hard as the brand. Most pieces were made for the team: '
             'shirts for servers to wear on shift, hats for the back of house, and special designs that marked '
             'milestones, like becoming a Certified Trainer or earning an award. The best pieces went on sale in '
             'the Hawkers merch store, so guests could take the brand home too.'),
            ('My role',
             'As creative director I led the apparel program and did most of the illustration and design myself. '
             'I also brought in outside illustrators from time to time to give back to the art community, which '
             'was a big part of what Hawkers stood for.'),
            ('The system',
             '- Shirts for servers to wear on their shifts\n'
             '- Back-of-house hats, redesigned every few months\n'
             '- Certified Trainer shirts and pieces given as awards\n'
             '- Merch store releases for guests\n'
             '- Custom face masks during COVID\n'
             '- A shirt we hand-dyed ourselves in turmeric\n'
             '- Guest artist collaborations with local illustrators')],
  'groups': [('More apparel', ['hawkers-tiger-trucker-cap', 'i-wanna-wok-hat-design'])],
  'notes': {'images/site/Other-Illos.webp': ['Year of the Tiger',
                                             'A Lunar New Year 2022 shirt. All proceeds went to Asian '
                                             'Americans Advancing Justice (AAJC).'],
            'images/site/Certified-Trainer-Shirt-Mockup-scaled.webp': ['Certified trainer shirt',
                                                                       'A shirt for Hawkers certified '
                                                                       'trainers.'],
            'images/site/Dribbble-Mockup-2.webp': ['Certified trainer shirt',
                                                   'The character artwork for the certified trainer shirt.'],
            'images/site/Hawkers-Apparel.webp': ['Certified trainer shirt',
                                                 'The shirt in use at a Hawkers restaurant.'],
            'images/site/02-Mask-Mockup-Perspective-View2.webp': ['Panda COVID mask',
                                                                  'A branded face mask for staff and '
                                                                  'guests.'],
            'images/site/Commissary-Uniform-Grid-Mock-up-01.webp': ["Feelin' saucy",
                                                                    'Merch and uniforms built around the '
                                                                    'Hawkers voice.'],
            'images/site/b34ffe5b35e4c396d4f7445bf05cc38c.webp': ['Noodle tiger',
                                                                  'Made for the Orlando Merch Store to raise '
                                                                  'money for charity and local businesses.'],
            'images/site/hawkers_80851540.webp': ['Spice shirt',
                                                  'Part of the Hawkers spice campaign, hand-dyed in '
                                                  'turmeric.'],
            'images/site/hawkers_14456072.webp': ['Seasoned perfectly',
                                                  'Another piece from the spice campaign.'],
            'images/site/Geisha.webp': ['Hawkers + DoorDash',
                                        'A T-shirt designed in partnership with DoorDash.'],
            'images/site/certified-trainer-artwork.webp': ['Certified trainer artwork',
                                                           'The full illustration for the Hawkers certified '
                                                           'trainer shirt: a masked trainer carrying a bowl '
                                                           'of dumplings, with one narrowly escaping the '
                                                           'chopsticks.'],
            'images/site/certified-trainer-process.webp': ['Certified trainer, in progress',
                                                           'A screen recording of the illustration coming '
                                                           'together in Illustrator, from line art to the '
                                                           'finished color piece.']},
  'videos': {'images/site/certified-trainer-process.webp': 'images/site/certified-trainer-process.mp4'}},
 {'slug': 'hawkers',
  'title': 'Hawkers branding',
  'type': 'Brand identity and creative direction',
  'client': 'Hawkers Asian Street Food',
  'year': '2018–2022',
  'description': 'A brand system for a fast-growing Asian street food restaurant group, built to feel as '
                 'loud, warm and hand-made as the food.',
  'result': 'Grew from 4 to 15 locations',
  'sections': {'The brief': 'Hawkers started as a single Orlando restaurant serving the dishes its founders '
                            'grew up with at street stalls across Asia. As the group expanded, the brand had '
                            'to travel to new cities without losing the energy of the original: every '
                            'location needed to feel local and lived-in, not like a chain.\n'
                            '\n'
                            'The challenge was to build one system flexible enough for menus, packaging, '
                            'apparel, signage and full-wall murals, while giving each new restaurant its own '
                            'personality.',
               'My role': 'I joined as senior art director and later became creative director, leading an '
                          'in-house team of designers, photographers and videographers.\n'
                          '\n'
                          'I owned the brand end to end: the 40-page brand guidelines, the menu suite, '
                          'takeout packaging, uniforms and merch, neon signage and seasonal campaigns. I '
                          'also traveled to new locations to design and paint the murals myself.',
               'The system': 'Street culture is the anchor for everything we design. The brand borrows the energy of '
                             'night markets and hawker stalls: bold color, loud art and a lot of hand-drawn '
                             'illustration.\n'
                             '\n'
                             'Asian heritage runs through every piece, and the restaurants lean into Asian holidays '
                             'like Lunar New Year as reasons to celebrate with guests. The result is an art-forward '
                             'brand where the artwork does as much of the talking as the food. The work earned '
                             'Central Florida Art Director of the Year and a string of ADDY awards.'},
  'groups': [('Identity and mascot', ['japanese-hero-mask-lockup', 'lapel-pins']),
             ('Lunar New Year and anniversaries',
              ['happy-new-year-2020-year-of-the-rat', 'year-of-the-ox', 'luck-cat-anniversary-pin']),
             ('Menus and packaging',
              ['hawkers-takeout-bag',
               'hawkers-to-go-cup',
               'hawkers-beverage-coasters',
               'foo-dog-drink-coaster',
               'daruma-lucky-cat-drink-coaster']),
             ('Illustration',
              ['street-of-asia',
               'streets-of-asia',
               'asian-food-illustrations',
               'kabuki-mask',
               'fu-lion-playing-with-noodles',
               'happy-mother-s-day-nesting-dolls',
               'nom-com-movie-night',
               'cute-lucky-cat',
               'cocktails'])],
  'cover': 'images/site/hawkers-menu-suite.webp',
  'box_cover': 'images/site/hawkers-brandbook-box-v2.webp',
  'gallery': ['images/site/hawkers-menu-suite.webp',
              'images/site/year-of-the-pig-2019.webp',
              'images/site/hawkers-doordash-send-noods.webp',
              'images/site/hawkers-brand-book.webp',
              'images/site/hawkers-business-cards.webp'],
  'notes': {'images/site/year-of-the-pig-2019.webp': ['Year of the Pig',
                                                      'Lunar New Year 2019 artwork: a hand-drawn pig riding '
                                                      'swirling clouds, finished with halftone texture in '
                                                      'red and gold.'],
            'images/site/hawkers-doordash-send-noods.webp': ['Send Noods Plz.',
                                                             'A Hawkers + DoorDash delivery campaign, built '
                                                             'around an illustrated plate of noodles and a '
                                                             'cheeky headline.'],
            'images/site/hawkers-brand-book.webp': ['Brand book',
                                                    'The cover of the Hawkers brand book, second edition: '
                                                    "Food. Service. Vibe. The guide covers the brand's "
                                                    'voice, photography, type, color and how they come '
                                                    'together across every location.'],
            'images/site/hawkers-business-cards.webp': ['Business cards',
                                                        'Business cards with a collage back built from the '
                                                        "brand's poster style, mascots and street-food "
                                                        'photography.'],
            'images/site/hawkers-menu-suite.webp': ['Menu suite',
                                                    'The full menu system: small plates, noodles and rice '
                                                    "with a hand-drawn map of the dishes' origins, craft "
                                                    'cocktails and saké, and happy hour inserts. Each menu '
                                                    'uses the same bold red and green type, halftone '
                                                    'photography and playful callouts.']}},
 {'slug': 'other-works',
   'title': 'Other works',
   'type': 'Illustration and identity',
   'client': 'Clients and personal projects',
   'year': '2018–2022',
   'date': '2018–2022',
   'description': 'A variety of work for clients and personal projects outside of Hawkers and UCF.',
   'cover': 'images/work/project-hail-mary-patch.webp',
   'box_cover': 'images/work/other-works-box.webp',
   'story': [],
   'hide_result': True,
   'groups': [('Selected pieces',
              ['project-hail-mary-patch', 'ghost-chicken', 'main-street-bridge', 'hutch-studio-logo'])]}]

# Pieces covered by a client page in another form, kept off Other work
HIDDEN = ['hawkers-noodle-tiger-shirt', 'hero-trainer-shirt']

# Every individual piece. Pieces used in a client page above don't get their own page.
PIECES = [{'slug': 'project-hail-mary-patch',
  'title': 'Project Hail Mary patch',
  'type': 'Patch',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/project-hail-mary-patch.webp']},
 {'slug': 'gan-bei-garden-mural',
  'title': 'Gan Bei garden mural',
  'type': 'Mural',
  'client': 'Gan Bei',
  'year': '',
  'description': '',
  'images': ['images/work/gan-bei-garden-mural.webp']},
 {'slug': 'japanese-hero-mask-lockup',
  'title': 'Japanese hero mask lockup',
  'type': 'Lettering',
  'client': '',
  'year': '',
  'description': 'A kabuki mask and kanji lettering, designed for the front of the Certified Trainer T-shirt.',
  'images': ['images/work/japanese-hero-mask-lockup.webp']},
 {'slug': 'hero-trainer-shirt',
  'title': 'Hero trainer shirt',
  'type': 'Apparel',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/hero-trainer-shirt.webp']},
 {'slug': 'dumplings-and-dragons-mural',
  'title': 'Dumplings and Dragons mural',
  'type': 'Mural',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/dumplings-and-dragons-mural.webp']},
 {'slug': 'year-of-the-ox',
  'title': 'Year of the Ox',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': 'A Happy Lunar New Year card for 2021, given to guests to keep or send as a postcard.',
  'images': ['images/work/year-of-the-ox.webp']},
 {'slug': 'kabuki-mask',
  'title': 'Kabuki mask',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/kabuki-mask.webp']},
 {'slug': 'happy-mother-s-day-nesting-dolls',
  'title': "Mother's Day nesting dolls",
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': "An illustration created for Hawkers' Mother's Day social media graphics.",
  'images': ['images/work/happy-mother-s-day-nesting-dolls.webp'],
  'videos': {'images/work/happy-mother-s-day-nesting-dolls.webp': 'images/work/happy-mother-s-day-nesting-dolls.mp4'}},
 {'slug': 'cute-lucky-cat',
  'title': 'Lucky cat',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/cute-lucky-cat.webp']},
 {'slug': 'hawkers-noodle-tiger-shirt',
  'title': 'Hawkers noodle tiger shirt',
  'type': 'Apparel',
  'client': 'Hawkers',
  'year': '',
  'description': '',
  'images': ['images/work/hawkers-noodle-tiger-shirt.webp']},
 {'slug': 'nom-com-movie-night',
  'title': 'Nom Com movie night',
  'type': 'Illustration',
  'client': 'Nom Com',
  'year': '',
  'description': 'An animated illustration for the social media graphics promoting a Hawkers movie night event.',
  'images': ['images/work/nom-com-movie-night.webp'],
  'videos': {'images/work/nom-com-movie-night.webp': 'images/work/nom-com-movie-night.mp4'}},
 {'slug': 'happy-new-year-2020-year-of-the-rat',
  'title': 'Year of the Rat',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': 'A custom money envelope, made for Lunar New Year 2020 and handed out to guests.',
  'images': ['images/work/happy-new-year-2020-year-of-the-rat.webp']},
 {'slug': 'streets-of-asia',
  'title': 'Streets of Asia',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': 'The original hand-drawn illustration created for the menus.',
  'images': ['images/work/streets-of-asia.webp']},
 {'slug': 'asian-food-illustrations',
  'title': 'Asian food illustrations',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': 'Hand-drawn illustrations of dishes from the menu, used in an early version of the dining menu.',
  'images': ['images/work/asian-food-illustrations.webp']},
 {'slug': 'street-of-asia',
  'title': 'Street of Asia',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': 'An unused illustration created for the menus.',
  'images': ['images/work/street-of-asia.webp']},
 {'slug': 'main-street-bridge',
  'title': 'Main Street Bridge',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/main-street-bridge.webp']},
 {'slug': 'fu-lion-playing-with-noodles',
  'title': 'Fu lion with noodles',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': 'A hand-drawn foo dog playing with a ball of yarn, planned as a mural for the corporate office.',
  'images': ['images/work/fu-lion-playing-with-noodles.webp']},
 {'slug': 'ucf-mba-downtown-wall-wrap',
  'title': 'UCF MBA downtown wall wrap',
  'type': 'Environmental graphics',
  'client': 'UCF',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-mba-downtown-wall-wrap.webp']},
 {'slug': 'hawkers-takeout-bag',
  'title': 'Hawkers takeout bag',
  'type': 'Packaging',
  'client': 'Hawkers',
  'year': '',
  'description': 'Hand-drawn illustrations for the Hawkers takeout bag, printed in three colors.',
  'images': ['images/work/hawkers-takeout-bag.webp']},
 {'slug': 'hawkers-beverage-coasters',
  'title': 'Hawkers beverage coasters',
  'type': 'Coaster',
  'client': 'Hawkers',
  'year': '',
  'description': "A series of four coasters, each representing a different part of Asia and tied to that region's heritage. Printed in three colors.",
  'images': ['images/work/hawkers-beverage-coasters.webp']},
 {'slug': 'spicy-smile-neon-sign',
  'title': 'Spicy Smile neon sign',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/spicy-smile-neon-sign.webp']},
 {'slug': 'foo-dog-drink-coaster',
  'title': 'Foo dog drink coaster',
  'type': 'Coaster',
  'client': '',
  'year': '',
  'description': '“What foes around comes around”: drink coaster art featuring two foo dogs in a halftone pattern.',
  'images': ['images/work/foo-dog-drink-coaster.webp']},
 {'slug': 'nice-buns-neon',
  'title': 'Nice Buns neon',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/nice-buns-neon.webp']},
 {'slug': 'daruma-lucky-cat-drink-coaster',
  'title': 'Daruma lucky cat coaster',
  'type': 'Coaster',
  'client': '',
  'year': '',
  'description': "“Who says wishes can't come true?” Drink coaster art designed as a working daruma doll: guests color in the eyes to make a wish.",
  'images': ['images/work/daruma-lucky-cat-drink-coaster.webp']},
 {'slug': 'asian-neon-masks',
  'title': 'Asian neon masks',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/asian-neon-masks.webp']},
 {'slug': 'hutch-studio-logo',
  'title': 'Hutch Studio logo',
  'type': 'Logo',
  'client': 'Hutch Studio',
  'year': '',
  'description': '',
  'images': ['images/work/hutch-studio-logo.webp']},
 {'slug': 'luck-cat-anniversary-pin',
  'title': 'Lucky cat anniversary pin',
  'type': 'Enamel pin',
  'client': '',
  'year': '',
  'description': 'One of a set of five anniversary pins for staff; this one marks eight years. Every pin shares the same lucky cat, with more embellishment added as the years go on.',
  'images': ['images/work/luck-cat-anniversary-pin.webp']},
 {'slug': 'ghost-chicken',
  'title': 'Ghost Chicken logo',
  'type': 'Logo',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/ghost-chicken.webp']},
 {'slug': 'i-wanna-wok-hat-design',
  'title': 'I Wanna Wok hat',
  'type': 'Apparel',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/i-wanna-wok-hat-design.webp']},
 {'slug': 'cocktails',
  'title': 'Cocktail icons',
  'type': 'Illustration',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/cocktails.webp']},
 {'slug': 'neon-cocktails',
  'title': 'Neon cocktails',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/neon-cocktails.webp']},
 {'slug': 'drink-like-a-fish-neon-sign',
  'title': 'Drink Like a Fish neon sign',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/drink-like-a-fish-neon-sign.webp']},
 {'slug': 'lapel-pins',
  'title': 'Lapel pins',
  'type': 'Enamel pin',
  'client': '',
  'year': '',
  'description': 'A set of enamel pins for the service staff. Each time someone completed training on a station in the restaurant, they earned a new pin.',
  'images': ['images/work/lapel-pins.webp']},
 {'slug': 'hawkers-to-go-cup',
  'title': 'Hawkers to-go cup',
  'type': 'Packaging',
  'client': 'Hawkers',
  'year': '',
  'description': 'A to-go cup designed to look like a street lamp post, bringing the Streets of Asia feel to every drink.',
  'images': ['images/work/hawkers-to-go-cup.webp']},
 {'slug': 'hawkers-tiger-trucker-cap',
  'title': 'Hawkers tiger trucker cap',
  'type': 'Apparel',
  'client': 'Hawkers',
  'year': '',
  'description': '',
  'images': ['images/work/hawkers-tiger-trucker-cap.webp']},
 {'slug': 'nom-neon',
  'title': 'Nom neon',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/nom-neon.webp']},
 {'slug': 'lucky-cat-stamp-neon',
  'title': 'Lucky cat stamp neon',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/lucky-cat-stamp-neon.webp']},
 {'slug': 'the-great-wave-neon',
  'title': 'The Great Wave neon',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/the-great-wave-neon.webp']},
 {'slug': 'custom-neons',
  'title': 'Custom neons',
  'type': 'Neon sign',
  'client': '',
  'year': '',
  'description': '',
  'images': ['images/work/custom-neons.webp']},
 {'slug': 'ucf-champions-wall-wrap',
  'title': 'UCF Champions wall wrap',
  'type': 'Environmental graphics',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-champions-wall-wrap.webp']},
 {'slug': 'ucf-wall-wrap',
  'title': 'Millican Hall wall wrap',
  'type': 'Environmental graphics',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-wall-wrap.webp']},
 {'slug': 'ucf-wall-wrap-mural',
  'title': 'Millican Hall wall wrap install',
  'type': 'Environmental graphics',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-wall-wrap-mural.webp']},
 {'slug': 'big-dreams-orlando-airport-wallwrap',
  'title': 'Big Dreams airport wall wrap',
  'type': 'Environmental graphics',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/big-dreams-orlando-airport-wallwrap.webp']},
 {'slug': 'orlando-downtown-wall-wrap',
  'title': 'Orlando downtown wall wrap',
  'type': 'Environmental graphics',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/orlando-downtown-wall-wrap.webp']},
 {'slug': 'ucf-marketing-wall-wrap',
  'title': 'UCF Marketing wall wrap',
  'type': 'Environmental graphics',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-marketing-wall-wrap.webp']},
 {'slug': 'bus-wrap',
  'title': 'UCF Cares bus wrap',
  'type': 'Vehicle wrap',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/bus-wrap.webp']},
 {'slug': 'ucf-vs-auburn-chick-fil-a-peach-bowl-billboard',
  'title': 'Peach Bowl billboard',
  'type': 'Outdoor advertising',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-vs-auburn-chick-fil-a-peach-bowl-billboard.webp']},
 {'slug': 'ucf-viewbook',
  'title': 'This Is Big viewbook',
  'type': 'Admissions publication',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-viewbook.webp']},
 {'slug': 'ucf-viewbook-full-magazine',
  'title': 'This Is Big viewbook spreads',
  'type': 'Admissions publication',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-viewbook-full-magazine.webp']},
 {'slug': 'ucf-big-is-editorial-spread',
  'title': 'Big Is spread',
  'type': 'Admissions publication',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-big-is-editorial-spread.webp']},
 {'slug': 'ucf-book-cover-idea',
  'title': 'Viewbook cover concept',
  'type': 'Admissions publication',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-book-cover-idea.webp']},
 {'slug': 'ucf-downtown-campus-spread',
  'title': 'Downtown campus spread',
  'type': 'Admissions publication',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-downtown-campus-spread.webp']},
 {'slug': 'be-a-part-of-something-big',
  'title': 'Be a part of something big mailer',
  'type': 'Admissions mailer',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/be-a-part-of-something-big.webp']},
 {'slug': 'this-is-big-ucf-landing-page',
  'title': 'This Is Big landing page',
  'type': 'Web design',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/this-is-big-ucf-landing-page.webp']},
 {'slug': 'ucf-campaign-website-impact',
  'title': 'Impact campaign website',
  'type': 'Web design',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-campaign-website-impact.webp']},
 {'slug': 'all-the-buzz-honey-bee-editorial',
  'title': 'All the Buzz',
  'type': 'Pegasus magazine editorial',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/all-the-buzz-honey-bee-editorial.webp']},
 {'slug': 'hand-drawn-flower-illustration',
  'title': 'All the Buzz flower illustration',
  'type': 'Illustration',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/hand-drawn-flower-illustration.webp']},
 {'slug': 'drive-on-editorial-racing-story',
  'title': 'Drive On',
  'type': 'Pegasus magazine editorial',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/drive-on-editorial-racing-story.webp']},
 {'slug': 'ucf-student-debt-infographic',
  'title': 'Breaking Down Debt',
  'type': 'Editorial infographic',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-student-debt-infographic.webp']},
 {'slug': 'ucf-global-distribution-infographic',
  'title': 'Global Distribution',
  'type': 'Editorial infographic',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-global-distribution-infographic.webp']},
 {'slug': 'pegasus-the-space-issue',
  'title': 'One Small Step: the space issue',
  'type': 'Pegasus magazine editorial',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/pegasus-the-space-issue.webp']},
 {'slug': 'citronaut-spread-for-ucf-alumni-magazine',
  'title': 'Citronaut spread',
  'type': 'Pegasus magazine editorial',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/citronaut-spread-for-ucf-alumni-magazine.webp']},
 {'slug': 'space-shuttle-discovery',
  'title': 'Space Shuttle Discovery',
  'type': 'Illustration',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/space-shuttle-discovery.webp']},
 {'slug': 'international-space-station',
  'title': 'International Space Station',
  'type': 'Illustration',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/international-space-station.webp']},
 {'slug': 'ucf-old-mascot-the-citronaut',
  'title': 'The Citronaut',
  'type': 'Character illustration',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-old-mascot-the-citronaut.webp']},
 {'slug': 'ucf-knights-sticker',
  'title': 'Charge On sticker',
  'type': 'Sticker',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-knights-sticker.webp']},
 {'slug': 'pegasus-sticker',
  'title': 'Pegasus sticker',
  'type': 'Sticker',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/pegasus-sticker.webp']},
 {'slug': 'ucf-knights-lapel-pin-concept',
  'title': 'Knights lapel pin',
  'type': 'Enamel pin concept',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-knights-lapel-pin-concept.webp']},
 {'slug': 'knightro-poster-charge-on',
  'title': 'Charge On poster',
  'type': 'Poster',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/knightro-poster-charge-on.webp']},
 {'slug': 'laser-cut-wood-press-poster',
  'title': 'Charge On letterpress',
  'type': 'Letterpress print',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/laser-cut-wood-press-poster.webp']},
 {'slug': 'ucf-student-id-concept',
  'title': 'Student ID concept',
  'type': 'Identity design',
  'client': 'University of Central Florida',
  'year': '',
  'description': '',
  'images': ['images/work/ucf-student-id-concept.webp']}]
