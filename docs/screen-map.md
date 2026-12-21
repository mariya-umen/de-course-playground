# Nahadayka screen map

Approved on 2026-12-17. 28 wireframe screens, from the first launch to the evening reflection, with their copy.
The wireframes themselves are on the [Nahadayka screen map canvas](https://claude.ai/artifact/7biQpWEsueLPiUyyV5tAhH) (private to its owner).
Reference: [Stoic, journal & habit tracker](https://apps.apple.com/ua/app/journal-habit-tracker-stoic/id1312926037).

**Bottom navigation:** Today · Calendar · [mic] · Reflection · Profile

**A mom's day in the app**

| When | Screens | What happens |
|---|---|---|
| 08:00 | 20, 11 | Morning summary: what's on today and what to prepare. |
| During the day | 13–16 | Adds events by voice, quickly changes times and reminders. |
| In advance | 19 | A reminder a day or two weeks ahead: book, buy, pack. |
| 21:00 | 22–25 | Reflection: mood, what got done, what to move. |
| Sunday | 21 | Week ahead: all the family's events in one list. |

**What we took from Stoic:** one question per onboarding screen with progress; morning preparation and evening reflection; a mood check-in; a streak; the "My journey" history; personalization can be changed in the profile.

**What stays Nahadayka's own:** voice instead of forms, the AI event card, categories and children, advance hints on what to do before an event, sync with Google Calendar.

Sample data on the screens: Maria, her children Teo (5) and Mia (2); the mascot is Kvitunya.

## A · Start and sign-up

**1. Welcome** → "Get started" → 2 · "I already have an account" → 2 (log in)
- Picture: Kvitunya waves a leaf
- Title: You take care of everyone. I'll take care of the reminders.
- Text: Tell me what to remember, and I'll put it in your calendar and remind you on time.
- Button: Get started · Link: I already have an account
- Note: one screen, one action; the product's promise in one sentence.

**2. Sign-up** → Apple, Google → 4 · Email → 3
- Title: Create an account
- Text: Your events and reminders stay safe, even if you change phones.
- Buttons: Continue with Apple · Continue with Google · Continue with email
- Small print: By continuing, you agree to the Terms of Use and Privacy Policy.
- Note: no passwords; signing in with Google also gives access to the calendar, so step 8 gets shorter.

**3. Sign in with a link** → new user → 4 · returning user → 11
- Title: Your email
- Text: I'll send you a sign-in link. No password needed.
- Field: email · Button: Send link
- Second state: **Check your email.** The email is on its way to maria@example.com. Open it on this phone and I'll let you in. · Link: Send again

## B · Short onboarding (one question per screen, 6 steps)

**4. What's your name** → "Next" → 5
- Title: Hi! What's your name?
- Text: That's what I'll call you in reminders.
- Field: Maria · Button: Next
- Note: like Stoic, one question, progress at the top, no long forms.

**5. Your family** → "Next" → 6
- Title: Who are the reminders for?
- Text: Add your children: I'll match reminders to their age and give each one a color.
- Rows: Teo · 5 years (purple) · Mia · 2 years (pink) · Link: + Add a child · Button: Next
- Note: name and date of birth; vaccinations and checkups by age are worked out from them.

**6. What to keep on top of** → "Next" → 7
- Title: What do you want to keep on top of?
- Text: Pick everything that fits your family.
- Chips: Doctors and vaccinations · Classes and activities · Kindergarten and school · Birthdays · Shopping · Vitamins and medicines · Documents
- Note: the choice sets the event categories and the "what to prepare" hints.

**7. Daily rhythm** → "Next" → 8 · time → system wheel
- Title: When suits you best?
- Text: In the morning I'll send a short plan for the day, in the evening I'll invite you to look back on it.
- Rows: Morning plan 08:00 · Evening reflection 21:00 · Week ahead Sun, 19:00
- Hint: You can change this any time in your profile.

**8. Google Calendar** → "Connect" → Google sign-in → 9 · "Later" → 9
- Title: Connect Google Calendar
- Text: Events you create here show up in your calendar, and what matters from your calendar shows up here.
- Button: Connect Google Calendar · Link: Later
- Note: after a Google sign-in it already says "Connected: maria@example.com" with a "Next" button.

**9. Microphone and notifications** → "Allow" → system prompts → 10
- Title: Two more permissions
- Text: So everything works as it should.
- Microphone: So you can simply say what to remember.
- Notifications: So I can remind you early, not at the last minute.
- Button: Allow · Link: Not now

**10. Your plan is ready** → "Let's start" → 11
- Title: All set, Maria! Here's how we'll work together
- 08:00 · Plan for the day and what to prepare
- During the day · Tell me what to remember
- In advance · I'll remind you to book or buy
- 21:00 · A moment for yourself
- Button: Let's start

## C · Today, calendar, event and quick edit

**11. Today (home)** → event → 15 · hold → 16 · mic → 13
- Date: Tuesday, December 17 · Title: Good morning, Maria
- Summary card: **3 events today.** Don't forget: sports kit for football.
- Events: 08:30 Kindergarten · Mia · 16:00 Speech therapist · Teo · 17:00 Football · Teo (To prepare: kit, water)
- Card: Tonight at 21:00 I'll invite you to look back on the day.
- Note: the dot color shows the child.

**12. Calendar** → event → 15 · hold → 16
- Title: March 2027 · Chips: Month, Week · All, Teo, Mia
- Month grid with dots on days with events
- Day: Monday, March 15 · 10:00 Pediatrician · Teo (Annual checkup) · 17:00 Football · Teo (From Google Calendar)

**13. New event: listening** → Stop or 2.5 s of silence → 14 · "Type instead" → 14
- Title: I'm listening
- Text: Tell me what to remember. For example: "Teo has football every Monday at five."
- Live transcript: Mia has a vaccination on January twentieth at ten
- Hint: Tap when you're done · Button: Stop · Link: Type instead
- Note: if something is missing, the AI asks one short question.

**14. Check the card** → "Save" → 11 with a message · a line → 16
- Title: Check the card · Text: Tap a line to change it.
- Card: Created by AI · Vaccination · Health · Mia
- When: January 20, 10:00 · Remind: 2 weeks and 1 day before · Repeat: Does not repeat · Calendar: Google
- What to prepare: Medical record · vaccination certificate
- Button: Save · Message after saving: Added to your calendar. I'll remind you 2 weeks ahead so you have time to book.

**15. Event** → "Edit" → 16 · "‹ Calendar" → 12
- Title: Football · Development · Teo
- When: Every Monday, 17:00 · Where: Yunist stadium · Remind: 1 hour before · Calendar: Google, synced
- What to prepare: Sports kit · Water bottle
- Note: Pick up at 18:00, coach Andriy.
- Button: Edit · Link: Delete event

**16. Quick edit** (sheet over 11 or 12)
- Title: Football · today
- Time: 16:00 · 17:00 · 18:00 · Other
- Remind: 30 min · 1 hour · 1 day
- Repeat: Weekly · Every 2 weeks · Other
- Buttons: Tomorrow · Done · Link: Delete
- Note: opens when you hold a card; swipe left marks it done, with Undo.

## D · Google Calendar

**17. Sync** (from the profile or step 8)
- Title: Google Calendar
- Connected: maria@example.com · Last synced 2 min ago
- Calendars to show: Family · Work (off) · Holidays in Ukraine
- Save new events to: Family · Two-way sync: Changes here and in Google stay in step
- Button: Sync now · Link: Disconnect Google Calendar

**18. New events from Google** → push "3 new events" or a banner on 11 · "Done" → 12
- Title: New events from Google
- Text: I found 3 events that look like the kids' plans. Who are they for?
- Wed, December 18 · 15:00 · Swimming · chips: Teo · Mia · Not for the kids
- Fri, December 20 · 10:00 · New Year party at kindergarten
- Overlap on Wednesday: Swimming at 15:00 and speech therapist at 15:30. Move one of them?
- Button: Done

## E · Advance reminders and summaries

**19. Advance reminder** (push on the lock screen) → tap → 15 · hold → actions
- **Mia's vaccination in 2 weeks.** Time to book the pediatrician. I've already added her medical record to the list.
- Actions: Book now · Remind me tomorrow · Already booked
- **Sofia's birthday is tomorrow.** Got the present yet?
- Note: what to do before an event: 2 weeks ahead, book; a day ahead, buy or pack; an hour ahead, time to leave.

**20. Morning summary** → push at 08:00 → this screen · "Got it" → 11
- Push: **Good morning, Maria!** 3 events today, and Teo's football kit to pack.
- Title: Your day · the day's events
- To prepare today: Kit and water for Teo
- Coming up: Mia's vaccination on January 20: not booked yet.
- Button: Got it

**21. Week ahead** → push on Sunday at 19:00 → this screen · a day → 12
- Title: Week ahead · December 16–22 · 9 events
- Mon Football · Teo · Tue Speech therapist · Teo · Wed Swimming and speech therapist · Teo (Overlap at 15:00–15:30) · Fri Kindergarten party · Mia (Snowflake costume needed) · Sat Sofia's birthday (Present)
- Most important: Mia's costume by Friday and a present by Saturday.
- Button: Add to lists

## F · Daily reflection (three short steps in the evening)

**22. How are you today** → push at 21:00 or the Reflection tab → 23
- Title: How was your day, Maria?
- Mood scale 1–5 (five Kvitunyas, from Hard to Great)
- What affected it most? Kids · Work · Sleep · Health · Me time
- Button: Next

**23. What got done** → "Next" → 24
- Title: What got done today · Text: Mark what's done. I'll move the rest.
- ✓ Kindergarten · Mia · ✓ Speech therapist · Teo · Buy a present for Sofia [Tomorrow]
- Card: You did 2 of 3. I'll move the present to tomorrow and remind you at 10:00.

**24. Thought of the day** → "Save" or "Skip" → 25
- Title: What was good today?
- Text: One sentence, by voice or text. You can skip it.
- Example: Teo packed his football bag by himself for the first time.
- Button: Say it · Save · Link: Skip
- Rotating questions: What are you grateful to yourself for? · What could be easier tomorrow?

**25. Thanks for the evening** → "Good night" → 11
- Title: Thanks for taking a moment for yourself
- Text: Tomorrow at 08:00 I'll send your plan for the day.
- **5 evenings in a row.** A small habit that keeps the week in order.
- Tomorrow: Football · Teo, 17:00 · Buy a present for Sofia, 10:00
- Note: the streak is gentle; a missed day doesn't reset it or make you feel bad.

**26. My journey** (Reflection tab)
- Mood this week, Mon–Sun
- This week: 14 tasks done · 5 evenings with a reflection
- Mon, December 15 · 4 of 5 · "Teo packed his bag by himself"
- Sun, December 14 · 3 of 5 · "Long queue at the clinic, but we made it"

## G · Profile

**27. Profile** → Family → 28 · Google → 17
- Maria · maria@example.com
- Family: Teo, Mia · Daily rhythm: 08:00 · 21:00 · Sun · Remind me ahead: 1 hour · What to keep on top of: 5 topics
- Google Calendar: Connected · Notifications and microphone · Language: English · Privacy and data (holds account deletion)
- Link: Log out

**28. Child** → "All of Teo's events" → 12, filtered
- Teo · 5 years old · Date of birth: May 12, 2021 · Calendar color: Purple · Kindergarten or school: Sunshine kindergarten
- Coming up: Speech therapist · Tuesday, 16:00 · Football · every Monday, 17:00
- By age: Routine checkup at 6. I'll remind you a month ahead, so you have time to book.
- Button: All of Teo's events · Link: Delete child profile
