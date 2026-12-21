"""Content for the work section.

The section is a timeline: five lanes of work running in parallel from 2023 to
now, with a playhead you drag through time. So everything here is dated, and
dates carry a ``precision`` because the CV is honest about what it knows --
some things are pinned to a month, most to a year, and a few are genuinely
approximate. The UI draws approximate spans dotted rather than pretending.

Each entry carries a few plain ``tags`` -- what the work was, not what it was
built with. The site deliberately doesn't list a tech stack.
"""

from datetime import date

AXIS_START = 2023.0


def _t(year, month=1):
    """A year-and-month as a float, so the axis is simple arithmetic."""
    return year + (month - 1) / 12


def now_t():
    """Today on the same scale, so 'ongoing' never goes stale."""
    today = date.today()
    return _t(today.year, today.month)


def axis_end():
    """A little room past today, so 'now' isn't jammed against the edge."""
    return now_t() + 2 / 12


# ── Lanes ──
# Top to bottom. The order is the point: the eye runs down one vertical slice
# and finds several lanes busy at the same moment.
LANES = [
    ('building', 'building'),
    ('shipping', "other things i've made"),
    ('stage', 'stage'),
    ('community', 'community'),
]

# ── Milestones ──
# Only beats the CV pins to an actual month. Three marks punctuate the axis;
# a dozen would be noise.
MILESTONES = [
    {'at': _t(2023, 3), 'label': 'KidsHustle begins'},
    {'at': _t(2026, 4), 'label': 'KidsHustle ships'},
    {'at': _t(2026, 8), 'label': 'Tech.eu feature'},
    {'at': _t(2026, 10), 'label': 'Android launch'},
]

# ── Work ──
# `end: None` means still running. `precision` is one of:
#   'month'  -- the CV pins it to a month
#   'year'   -- the CV gives a year
#   'approx' -- no date on record; a best guess, drawn dotted
WORK = [
    {
        'slug': 'kidshustle',
        'title': 'KidsHustle',
        'role': 'Founder · Urban Mechanics Ltd',
        'period': 'Mar 2023 — now',
        'lane': 'building',
        'start': _t(2023, 3),
        'end': None,
        'precision': 'month',
        'summary': "The UK's first marketplace connecting adults who need jobs "
                   'done with 13 to 17 year-olds who want to earn, from car '
                   'washes and dog walking to babysitting and garden help.',
        'bullets': [
            'Took it from an idea to launch on the App Store in April 2026 '
            'and Google Play in October 2026.',
            'Grew to more than 2,000 sign-ups across teens and adults.',
            'Leading the pre-seed raise, including the financial model, the '
            'deck and investor conversations.',
            'Run growth end to end: paid search and social, a creator '
            'referral programme, and press outreach that landed Tech.eu.',
            'Built the trust and safety side: ICO registration, ID-verified '
            'adults, parental approval and AI screening of every job posted.',
        ],
        'tags': ['Founder', 'Engineering', 'Fundraising', 'Growth', 'Product',
                 'Safeguarding'],
        'links': [
            ('kidshustle.app', 'https://kidshustle.app'),
            ('read the Tech.eu piece',
             'https://tech.eu/2026/08/21/at-14-sasha-bagrov-is-building-a-safer-marketplace-for-teenage-odd-jobs/'),
        ],
    },
    {
        'slug': 'dsmprompt',
        'title': 'DSMPrompt',
        'role': 'App Store',
        'period': '2025 — now',
        'lane': 'shipping',
        'start': _t(2025),
        'end': None,
        'precision': 'year',
        'summary': 'An iPad app for theatre deputy stage managers, with its own '
                   'custom Bluetooth clicker, on the App Store.',
        'bullets': [],
        'tags': [],
        'links': [],
    },
    {
        'slug': 'afisha-scanner',
        'title': 'Afisha Ticket Scanner',
        'role': 'iOS + macOS',
        'period': '2024',
        'lane': 'shipping',
        'start': _t(2024, 3),
        'end': _t(2024, 12),
        'precision': 'approx',
        'summary': "Ticketing and live sales alerts for Afisha London's events.",
        'bullets': [],
        'tags': [],
        'links': [
            ('afishalondontickets.com', 'https://www.afishalondontickets.com/'),
        ],
    },
    {
        'slug': 'anime-atlas',
        'title': 'Anime Atlas',
        'role': 'App Store',
        'period': '2024',
        'lane': 'shipping',
        'start': _t(2024),
        'end': _t(2024, 12),
        'precision': 'year',
        'summary': 'An iOS anime tracker with subscriptions, on the App Store.',
        'bullets': [],
        'tags': [],
        'links': [
            ('App Store',
             'https://apps.apple.com/gb/app/animeatlas/id6739979715'),
        ],
    },
    {
        'slug': 'theatre-tech',
        'title': 'Theatre Tech',
        'role': 'Hampton School club',
        'period': '2023 — now',
        'lane': 'stage',
        'start': _t(2023, 9),
        'end': None,
        'precision': 'year',
        'summary': 'Daily help in the theatre and production management '
                   'outside school hours, plus weekly assembly video and '
                   'audio mixing.',
        'bullets': [
            'Deputy Stage Manager on productions including Treasure Island '
            'and The Hound of the Baskervilles.',
            'Lighting design, audio design, audio mixing, patching and video '
            'mixing across many productions and events.',
            'Set tech on Les Misérables at The Hammond Theatre.',
        ],
        'tags': [],
        'links': [],
    },
    {
        'slug': 'all-saints',
        'title': 'All Saints',
        'role': 'School History documentary',
        'period': '2026',
        'lane': 'stage',
        'start': _t(2026),
        'end': _t(2026, 7),
        'precision': 'year',
        'summary': 'A documentary on Black British civil rights after 1945 — '
                   'written, directed, filmed and edited solo.',
        'bullets': [],
        'tags': [],
        'links': [],
    },
    {
        'slug': 'photography-club',
        'title': 'Photography Club',
        'role': 'Hampton School club · co-founder',
        'period': '2025 — now',
        'lane': 'community',
        'start': _t(2025, 9),
        'end': None,
        'precision': 'year',
        'summary': 'A weekly session a friend and I started and run, teaching '
                   'a different photography idea each week.',
        'bullets': [
            'Partnered with the school media team for equipment access.',
            'Occasionally takes on videography for school events.',
        ],
        'tags': [],
        'links': [],
    },
    {
        'slug': 'yfl',
        'title': 'Young Founders of London',
        'role': 'Member',
        'period': 'Sep 2026 — now',
        'lane': 'community',
        'start': _t(2026, 9),
        'end': None,
        'precision': 'month',
        'summary': "A curated community of London's most ambitious student "
                   'entrepreneurs.',
        'bullets': [],
        'tags': [],
        'links': [('yfl.lovable.app', 'https://yfl.lovable.app/')],
    },
    {
        'slug': 'foundhaus',
        'title': 'Foundhaus',
        'role': 'Founding Member',
        'period': 'Oct 2026 — now',
        'lane': 'community',
        'start': _t(2026, 10),
        'end': None,
        'precision': 'month',
        'summary': 'A private, invite-only network of founders, engineers, '
                   'designers, operators and investors building in London.',
        'bullets': [
            'One of the hand-picked founding 500, the only cohort admitted '
            'by application — after it, entry is by member vouch or invite.',
        ],
        'tags': [],
        'links': [('foundhaus.app', 'https://foundhaus.app/')],
    },
    {
        'slug': 'perse',
        'title': 'Perse Coding Team Challenge',
        'role': 'Competition',
        'period': '2025',
        'lane': 'community',
        'start': _t(2025, 2),
        'end': _t(2025, 5),
        'precision': 'approx',
        'summary': 'Competed in Python in Round 1 and qualified for Round 2.',
        'bullets': [],
        'tags': [],
        'links': [],
    },
]

LANGUAGES = [
    ('English', 'fluent'),
    ('Russian', 'fluent'),
    ('German', 'studying'),
]

EDUCATION = {'name': 'Hampton School', 'place': 'London', 'period': '2023 — now'}


def lanes():
    """Lanes with their entries, in render order, skipping any empty lane."""
    out = []
    for slug, label in LANES:
        items = [e for e in WORK if e['lane'] == slug]
        if items:
            out.append({'slug': slug, 'label': label, 'entries': items})
    return out


def _validate():
    lane_slugs = {slug for slug, _ in LANES}
    precisions = {'month', 'year', 'approx'}

    for entry in WORK:
        if entry['lane'] not in lane_slugs:
            raise ValueError(
                f"work entry {entry['slug']!r} has unknown lane "
                f"{entry['lane']!r}"
            )
        if entry['precision'] not in precisions:
            raise ValueError(
                f"work entry {entry['slug']!r} has unknown precision "
                f"{entry['precision']!r}"
            )
        if entry['start'] < AXIS_START:
            raise ValueError(
                f"work entry {entry['slug']!r} starts before the axis does"
            )
        if entry['end'] is not None and entry['end'] < entry['start']:
            raise ValueError(
                f"work entry {entry['slug']!r} ends before it starts"
            )


_validate()


# Two milestone labels closer than this (as a percentage of the axis) would
# overlap, so the second one is lifted onto its own line.
_MILESTONE_GAP_PCT = 16

# Inside this much of either end, a centred label would overflow the figure.
_MILESTONE_EDGE_PCT = 14


def _stack_milestones(marks):
    """Work out how each milestone label has to be placed.

    ``stacked`` lifts a label onto a second line when it would collide with the
    one before it. ``anchor`` keeps labels near either end from being clipped:
    a centred label at 4% of the axis hangs off the left edge.
    """
    out = []
    last_flat = None
    for mark in sorted(marks, key=lambda m: m['left_pct']):
        stacked = last_flat is not None and \
            mark['left_pct'] - last_flat < _MILESTONE_GAP_PCT
        if mark['left_pct'] < _MILESTONE_EDGE_PCT:
            anchor = 'start'
        elif mark['left_pct'] > 100 - _MILESTONE_EDGE_PCT:
            anchor = 'end'
        else:
            anchor = 'mid'
        out.append({**mark, 'stacked': stacked, 'anchor': anchor})
        if not stacked:
            last_flat = mark['left_pct']
    return out


def timeline():
    """Everything the timeline needs, with positions precomputed as percentages.

    Geometry belongs here rather than in the template: the axis span depends on
    today's date, and doing the arithmetic in Jinja would scatter it across
    three files.
    """
    start, end = AXIS_START, axis_end()
    span = end - start
    now = now_t()

    def pct(t):
        return (t - start) / span * 100

    def positioned(entry):
        stop = entry['end'] if entry['end'] is not None else now
        return {
            **entry,
            'left_pct': round(pct(entry['start']), 4),
            'width_pct': round(max(pct(stop) - pct(entry['start']), 0.6), 4),
            'ongoing': entry['end'] is None,
        }

    return {
        'axis_start': start,
        'axis_end': end,
        'axis_span': span,
        'now': now,
        'now_pct': round(pct(now), 4),
        'years': [
            {'year': y, 'left_pct': round(pct(float(y)), 4)}
            for y in range(int(start), int(end) + 1)
            if start <= y <= end
        ],
        'milestones': _stack_milestones(
            [{**m, 'left_pct': round(pct(m['at']), 4)} for m in MILESTONES]
        ),
        'lanes': [
            {**lane, 'entries': [positioned(e) for e in lane['entries']]}
            for lane in lanes()
        ],
        'rows': sum(len(lane['entries']) for lane in lanes()),
    }


# ── The show ──
# The work section is called like a show: scrolling advances the playhead cue
# by cue, holding on each one. Any count an act claims in ``expect`` is checked
# against WORK by _validate_acts(), so the story can't drift from the data.
ACTS = [
    {
        'cue': 'standby',
        'at': _t(2023, 3),
        'when': 'march 2023',
        'lines': [
            'i start on a marketplace for teenage work.',
            "it'll be three years before anyone can use it.",
        ],
        'expect': {'running': 1},
    },
    {
        'cue': 'cue 1',
        'at': _t(2023, 9),
        'when': 'late 2023',
        'lines': [
            'school theatre starts.',
            'calling a show from the book teaches me to keep a lot of moving '
            'parts on time.',
        ],
        'expect': {'running': 2},
    },
    {
        'cue': 'cue 2',
        'at': _t(2024, 6),
        'when': '2024',
        'lines': [
            'side projects come and go, including a ticket scanner for my '
            "mum's events company and an app on the App Store.",
            'KidsHustle is still being built underneath all of it.',
        ],
    },
    {
        'cue': 'cue 3',
        'at': _t(2025, 6),
        'when': '2025',
        'lines': [
            'the company takes shape: legal, safeguarding, payments and '
            'identity,',
            'the parts nobody sees.',
        ],
    },
    {
        'cue': 'cue 4 — go',
        'at': _t(2026, 4),
        'when': 'april 2026',
        'climax': True,
        'lines': [
            'KidsHustle goes live on the App Store,',
            'and Android follows in october.',
        ],
    },
    {
        'cue': 'curtain',
        'at': None,  # resolved to "now" at render time
        'when': 'now',
        'lines': [
            '2,000+ sign-ups and a pre-seed round underway. tech.eu ran the '
            'story in august, when i was fourteen.',
            'standby for the next one.',
        ],
    },
]


def acts():
    """The cue sheet, with the closing cue resolved to today."""
    return [
        {**act, 'at': act['at'] if act['at'] is not None else now_t()}
        for act in ACTS
    ]


def _running_at(t):
    """The work entries running at one moment."""
    return [
        e for e in WORK
        if e['start'] <= t and (e['end'] is None or e['end'] >= t)
    ]


def _validate_acts():
    """Keep the prose honest: every number an act claims must hold."""
    for act in acts():
        running = _running_at(act['at'])
        actual = {
            'running': len(running),
            'lanes': len({e['lane'] for e in running}),
        }
        for key, claimed in act.get('expect', {}).items():
            if actual[key] != claimed:
                raise ValueError(
                    f"act {act['cue']!r} ({act['when']}) claims {key}="
                    f'{claimed}, but the data says {actual[key]}'
                )


_validate_acts()
