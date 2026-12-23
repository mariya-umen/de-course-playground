# Kvitunya

The mascot of the white concept: a purple felt flower that sits on a meadow.
The old prototype still uses the orange flower in `assets/mascot/`.

| File | Pose | Where it goes |
|---|---|---|
| `kvitunya-meadow.jpg` | Sits on a meadow, with sky behind her | Welcome, covers, the design system page |
| `kvitunya-calm.png` | Sits and looks at you | The default pose |
| `kvitunya-front.png` | Stands and faces you, smiling | The source for the avatar |
| `kvitunya-avatar.jpg` | Front-facing face, cropped for circles | Avatars next to messages and in headers, "How was your day" |
| `kvitunya-waving.png` | Stands and waves hello | Greetings: sign-up, "Hi! What's your name?" |
| `kvitunya-listening.png` | Sits and listens, mouth a little open | The listening screen |
| `kvitunya-listening-circle.jpg` | Listening on the meadow, cropped for a circle | The circle on the listening screen |
| `kvitunya-thinking.png` | Petal at her cheek, thinking | While the AI makes the card or sorts events from Google |
| `kvitunya-surprised.png` | Both petals at her cheeks, a small "o" | Oops moments: "I didn't catch that", no internet, an overlap |
| `kvitunya-happy.png` | Both petals up, a big smile | Success: "All set", a task done |
| `kvitunya-stretching.png` | Both petals up, eyes closed | Good morning: the 08:00 plan for the day |
| `kvitunya-sleeping.png` | Sleeps curled up | Evening: "Good night", quiet hours |

## Mood scale

Five faces for "How was your day" (screen 22), from hard to great. Only the face changes. All are cut-outs, about 1260 px.

| File | Step |
|---|---|
| `kvitunya-mood-1-hard.png` | Hard: sad, eyes closed |
| `kvitunya-mood-2-not-great.png` | Not great: a small frown |
| `kvitunya-mood-3-okay.png` | Okay: a straight mouth |
| `kvitunya-mood-4-good.png` | Good: a smile |
| `kvitunya-mood-5-great.png` | Great: laughing, eyes closed |

## App icon

`nahadayka-app-icon-1024.png` is Kvitunya's face on lavender, 1024 × 1024 px. It is a full square with no rounded corners and no transparency, as iOS needs: the iPhone rounds the corners itself.

Every `.png` pose has no background, so it goes on any surface: white, lavender cards, the dark theme.
Only the meadow pose and the listening circle bring their own sky, so they fill the whole area or a circle.
Sizes: the cut-outs are 733–1536 px on the long side (waving and happy are the smallest, about 840 px tall). The meadow pose is 1254 × 1254 px, the two crops are 600 × 600 px.
