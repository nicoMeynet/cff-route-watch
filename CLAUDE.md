# CFF Route Watch — notes for Claude

Personal train dashboard and installable web app (PWA) for one daily commute:
**Aigle ↔ Lancy-Pont-Rouge (RE33)**. Home = Aigle, work = Lancy-Pont-Rouge.
Live at https://nicomeynet.github.io/cff-route-watch/ (GitHub Pages, `main` branch, GitHub account
`nicoMeynet`). The owner uses it as an installed app in Edge (Windows) and on an iPhone, and asks
for changes in French. `README.md` is the user documentation (keep it in English).

## How to work on it

- **Commit and push only when the owner says so** (usually "Yes, push it"). Show what changed and
  how it was tested first.
- **Bump `APP_VERSION`** in `cff_dashboard.html` on every push: the date (`2026.12.09`), then
  `.2`, `.3`… for more pushes the same day. Settings shows it with the server's last-modified date.
- **Every new text in 6 languages** (en, fr, de, it, es, ja) in `I18N` (and `QUIPS` for the fun
  lines). Then run `python tools/phcheck.py`: it must print `ok` for every language.
- **Update `README.md`** in the same change when a feature or setting changes.
- **Test before proposing a push**: preview with `.claude/launch.json` ("cff-dashboard", port 8765),
  at phone width (393 px) and on a big desktop (1440 px), light and dark. Use simulated data
  (mock `navigator.geolocation`, fake delays, override `Date`) for cases that cannot be waited for.
  The service worker can serve a cached copy when the local server is down: check `APP_VERSION`.
- **Never write the owner's SBB (OJP) key** in files, commits, the settings link or replies. It
  lives only in the browser (`localStorage["cff.ojpKey"]`). Tests use dummy values.
- GitHub Pages takes up to ~10 min to serve a push.

## Files

- `cff_dashboard.html` — the whole app (HTML + CSS + JS, no build step, no dependencies).
- `index.html` — redirects to the dashboard, keeping the query string.
- `manifest.webmanifest`, `sw.js` (network-first, same-origin only), `icons/` — PWA.
- `tools/phcheck.py` — translation check. `.claude/launch.json` — local preview server.

## Data

- **transport.opendata.ch** (`BASE`): connections, stationboard, locations. Two requests per refresh
  (from 2 h back, then continuing after the last train); more pages only when "Next trains" asks.
  No cancellation flag: cancellations are inferred (train vanished, usual train missing, checked on
  the departure board).
- **OJP 2.0** (opentransportdata.swiss) with the owner's own **free** key: official delays at every
  stop, cancellations, skipped stops, SBB messages. Without a key an amber banner says that delays
  and cancellations may be missing or wrong.
- Settings in `localStorage`: `cff.cfg` (version 3: stations, switch time, min delay, max changes,
  refresh in minutes, long wait/walk/trip limits), and `cff.alerts`, `cff.alertKinds`,
  `cff.alertKindsKnown`, `cff.geoDir`, `cff.geoLast`, `cff.trainDetect`, `cff.detectNo`,
  `cff.pinned`, `cff.dirOverride`, `cff.coords`, `cff.notified`, `cff.seen|<route>`,
  `cff.usual|<route>` (regular trains + daily history for reliability).

## Design decisions (keep unless the owner changes them)

- **Direction.** Morning = home → work, afternoon = work → home, switch time in Settings (12:00).
  With "Direction from my location" on: location first, time of day when unsure —
  pinned train on its way keeps its direction; within 8 km of home or work (position < 10 min old)
  the location decides; far from both, the last location near a station is kept 2 h; after that,
  or with no location, the time of day decides. ⇄ Swap = manual until the next switch time (or,
  with location on, until you are near the other station; at the latest midnight).
- **Train detection** (with location): compares your position with each train's estimated position
  (interpolated between stop coordinates) and offers to pin it; the owner confirms.
- **List.** By default only trains that have not left yet (plus the pinned train), 4 at a time,
  "Next trains ▾" adds 4. All departed trains are folded under "🚆 Already left: n" (Show/Hide);
  the header turns amber/red when one has a problem. Direct only = "Changes" setting in Settings.
- **Top card** = pinned train or next train: big times, trip line (dots at boarding, changes and
  arrival, wait ⏱ / walk 🚶 labels, long ones in amber), time left when on board, next stops,
  better alternative, Share my arrival, 30-day reliability (from 3 days seen).
- **Alerts** (on by default): kinds in Settings; critical and on by default: cancelled/skips my
  stop, change missed, very late, no live data, platform change. Late and change at risk: off.
  Notifications only while the app runs (no push server). Taskbar badge = trains needing attention
  in the current direction (pinned train, or trains leaving in the next 2 h). No sound.
- **Settings** in a side panel (gear icon, full screen on phone): Language first; "✕ Close" at the
  top and "Close settings" at the bottom; phone back button closes it; number fields without spin
  arrows; fields marked so password managers ignore them. About + version at the bottom.
- **Quantum quips**: ⓘ next to each status shows a quantum-themed joke.
- The owner kept the name "CFF Route Watch" after name suggestions: don't propose new names.

## Known limits / not verified on real hardware

- Real GPS on a real train, real share sheet on a phone, a real Windows taskbar badge, 1Password
  ignoring the fields, and the reliability history filling over real days.
- iPhone: the home-screen icon must be added with "Open as Web App" on; the app there has its own
  storage (key and settings entered again). No background alerts on iPhone.

## Ideas not done yet

Quiet days/hours for alerts, "leave now" reminder from walking time, first-run setup wizard,
second route, web push with the app closed (would need a small server, e.g. Cloudflare Worker).
