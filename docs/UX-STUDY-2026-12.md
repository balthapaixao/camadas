# UX study — 2026-12-03

> Asked by Balthazar (2026-12-03): check the current state, look for UX improvements, study reference apps and sites, think about next steps, and document it. **Only what is clearly worth it**; no small polish. Extra focus he asked for: interactivity, and design that catches the eye the way Apple does it: simple, comfortable, very useful. **Study only: no change to `index.html` in this branch.** Nothing here is decided; every item is a proposal for Balthazar.
>
> Tags as in the rest of the repo: **[Measured]** observed here · **[Fact]** external, with a link · **[Hypothesis]** to validate.
> Mock-ups: [`docs/ux/ux-study-2026-12.svg`](ux/ux-study-2026-12.svg) (rough sketches of proposals 5, 7 and 8, not a spec).

## 0. In one screen

The app works and the v3 look is calm and legible. What hurts most is not how it looks; it is **what happens in the ear and in the pocket**:

1. **Barcelona's participant route still speaks in the old quiz style** (0 of 92 nearby stories rewritten), while Lisbon's is fully rewritten. The two cities would be tested with different texts. Fix before the participant sessions. (§2.1)
2. **In the Gòtic the guide almost never stops talking** (~65 % of the walk in a simulation vs ~19 % in Lisbon), and the icons-first queue drops layer-3 stories first. That works against the very hypothesis under test (H3). (§2.2)
3. **The app stops when the screen locks** ([Measured] 11.5 of 20 pilot minutes lost). Every competitor with GPS audio runs with the phone in the pocket. This is the biggest product gap, and it needs a native shell. (§2.3, §4.1)
4. **"Conta mais" needs eyes on the screen.** Standing still in front of something is a better, hands-free "tell me more". (§2.4)
5. **The layers are only visible, never audible**, although audio is the product. A short sound per layer would make the one idea of Camadas felt without looking. (§3.1)

The rest (welcome screen, a calmer map, "A seguir", a walk summary, the lock screen) follows from those. Section 5 orders everything.

## 1. Method

- **Repo:** `main` at `ea6732b` (v3.8, 2026-12-03): STATUS, the two latest checkpoints, DECISIONS D19–D33, BACKLOG, UX-REVIEW, the pilot CSV, `index.html`, the memory files.
- **Live app** on GitHub Pages in the Claude desktop built-in browser, 375 × 812, light: first screen, "Simular Barcelona", a running story, "Histórias perdidas", Ajustes. DOM measured with JavaScript.
- **Content measured with Python** on `memoria/places/*.json` and `*.hooks.json`: stories within 60 m of each simulated route (the participant routes of D29), style 2 (D33) and closing questions.
- **Queue simulation** (Python, my own model of `check()`/`next()`, not the app code): walk each simulated route at 1.4 m/s, trigger radius 35 m (icons 70 m), drop at 87.5 m (icons 140 m), icons first then nearest, story length = (title + hook) ÷ 14.5 characters/s + 1 s, 0.8 s gap, no "Conta mais". It is a model; it is there to compare the two cities, not to predict exact numbers.
- **References:** app-store pages, product sites and press for VoiceMap, Detour, Autio, Audiala, Wexplo, Waytale, Guidude, Matzu, aiGuide; Apple Fitness+ Time to Walk, Apple Watch Maps, Live Activities (HIG), Liquid Glass, AirPods; Microsoft Soundscape; WebKit/Safari release notes for the web limits.
- Not done: no real iPhone (I had no device), no audio listening, no participant.

## 2. Findings that matter now (they touch the field test)

### 2.1 The two cities would be tested with different texts

- **[Measured]** Lisbon simulated route (= participant route): 16 stories with text within 60 m, **16 in style 2**, 0 end with a question.
- **[Measured]** Barcelona simulated route (Pl. Catalunya → Born, the participant route of D29): 92 stories with text within 60 m, **0 in style 2, 89 end with a question** ("Quem projetou a estrutura de concreto armado?", "Quando a igreja neste local é citada pela primeira vez em obras?"). Seen live in the app on 2026-12-03.
- Barcelona as a whole: 139 of 1,199 places in style 2; the rewrite plan has followed Balthazar's own walk (Poble Sec → Balmes), not the session route.
- Why it matters: D33 says texts talk, they do not quiz. The field-test plan (§1, C2) asks whether being questioned irritates people. If Barcelona quizzes and Lisbon does not, the city comparison mixes "city" with "text style". STATUS already forbids running the cities on different app versions; the text is part of the version.
- Backlog numbers for the proposals: P2 = 18, P3 = 19, P5 = 20, P9 = 21, P4 + P8 = 22, P6 = 23, P7 = 24, P10 = 25; P1 is part of backlog 16.
- **Proposal P1.** Before any Barcelona participant session: `memory.py rewrite-plan bcn` ordered by the **session route** (~92 places, about 6 batches of 16), merge, then `tts.py bcn --style 2`. Cheap, and it is the work the pipeline already does.

### 2.2 Pacing: in the Gòtic the guide talks almost non-stop, and layer 3 loses

- **[Measured, simulation §1]** Barcelona route, 16 min of walking: **58 stories, guide speaking ~65 % of the time**, about one story every 17 s; 5 stories dropped, **all of layer 3**. Lisbon route, 14 min: 15 stories, ~19 % of the time, none dropped.
- **[Measured]** In the app, "Simular Barcelona" showed "529 histórias por perto" and one missed story within ~15 s of starting.
- Why layer 3 loses: `check()` sorts the queue by layer first (`a.p.layer-b.p.layer||a.d-b.d`), so when stories pile up, icons and known places go first and neighbourhood stories fall behind and are dropped. In the city where layer 3 is richest, the queue itself under-plays it. That biases H3 ("do people want to go deeper?") and makes `missed` mostly a layer-3 event.
- **[Fact]** Professional GPS audio is paced on purpose: Detour scripts tell the listener when to walk, plan the time to the next stop and pause for street crossings ([Skift](https://skift.com/?p=152117), [MIT Technology Review](https://www.technologyreview.com/2015/03/06/168961/first-groupon-founder-now-tour-guide/)); an hour-long Detour had about fifty sync points ([Detour engineering](https://medium.com/detour-dot-com/engineering-at-detour-c3e42aceaad5)), roughly one every 70 s.
- **[Hypothesis]** Non-stop speech tires people and makes them skip or pocket the phone; silence between stories is part of a good walk.
- **Proposal P2 (before the sessions, same in both cities).** A pacing rule: after a story ends, wait for a minimum quiet time **and** distance (to calibrate on the walk; start around 20 s and 40 m), then play the **best** waiting story, choosing in the active layers by a fixed rotation or at random among layers, not icons first. Log nothing new except a `gap_s` field if needed. Must be calibrated once and frozen before the sessions, like the thresholds.

### 2.3 With the screen locked, the walk goes silent

- **[Measured]** Pilot (D31): no events from 07:28:38 to 07:40:11, **11.5 of the 20 minutes**, browser in the background. v3.8 now logs `hidden`/`visible`.
- **[Fact]** WebKit does not keep websites running in the background with the screen off on iOS ([WebKit bug 193946](https://bugs.webkit.org/show_bug.cgi?id=193946)). The Screen Wake Lock works in Safari since 16.4 and in Home Screen web apps only since iOS 18.4 ([Safari 18.4 release notes](https://developer.apple.com/documentation/safari-release-notes/safari-18_4-release-notes)).
- **[Fact]** Competitors are built for the pocket: VoiceMap runs GPS in the background and sells "focus on your surroundings, not the screen" ([App Store](https://apps.apple.com/us/app/voicemap-audio-tours-guides/id852027939)); Audiala advertises a lock-screen player and a guide that waits while you stop for a coffee ([audiala.com/download](https://audiala.com/download/)); aiGuide narrates with the screen locked and skips from the lock screen or AirPods ([App Store](https://apps.apple.com/app/id6763531734)).
- For the field test: the session script already says "tela sempre ligada" (`field-test-plan.pt.md` §4) and the Lisbon guide says the same. Keep it; the `hidden` events measure what is lost.
- For the product: see §4.1 (native shell).

### 2.4 "Conta mais" depends on looking at the phone

- **[Measured]** Pilot: the first three stories (phone in hand) got 5 "Conta mais" taps; the three after coming back from the background got 0. Six stories, one person: a hint, not a result.
- **[Fact]** Audiala's answer to the same problem: the guide waits when you stop and picks up when you walk on ([audiala.com/download](https://audiala.com/download/)).
- **[Hypothesis]** Stopping in front of a place is the most natural, eyes-free "tell me more". It is also a stronger interest signal than a tap.
- **Proposal P3 (cheapest test first).** Now: only **log dwell**: when speed stays under ~0.5 m/s for ≥ 8 s within 30 m of the story just heard, log a `dwell` event (no behaviour change, so the test is not affected). After the test: if dwell after a hook is common, make it act: standing still at the end of a hook plays the next part (logged as `deeper` with `trigger=dwell`); walking on moves to the next story. GPS speed is noisy at walking pace; calibrate on the walk.

## 3. Proposals for the product (after the test, unless noted)

### 3.1 Make the layers audible: a sound per layer (P4)

- The product idea is depth, and today the walker only sees it (gauge, colour). With earphones in, nothing tells them whether this is an icon or a neighbourhood secret.
- **[Fact]** Apple uses two-tone cues to carry meaning without a screen: on Apple Watch, a low tone followed by a high tone means turn right, high then low means turn left ([Apple Watch User Guide](https://support.apple.com/en-am/guide/watch/apdea7480950)).
- Proposal: a short earcon (≤ 0.6 s) before each story, **pitch going down with depth** (sun → water: layer 0 bright and high, layer 3 low and soft). Four small files in `audio/ui/`, played through the same `<audio>` element. It makes "you just went one layer deeper" felt, it turns the strata idea into the brand, and it costs four sounds. Same sounds on the lock screen, see P8.
- [Hypothesis] People learn four tones in one walk; test it by asking in the interview "what did the sound before the story mean?".

### 3.2 Welcome screen and the first tap (P5) — before the Lisbon tester if possible

- **[Measured]** First screen today: a map full of standard OSM icons (shops, churches, theatres), four chips that say "0 histórias", one button. Nothing says what Camadas is, what the colours mean, or that earphones and screen-on matter. The Lisbon tester needs a separate document (`docs/guia-lisboa.pt.md`) to use the app.
- Proposal, Apple onboarding style: **one** screen, three lines with a small drawing each, one button.
  - "Ponha o fone. As histórias tocam sozinhas quando você passa perto."
  - "Quatro camadas, do ícone ao segredo do bairro. Ligue só as que quiser."
  - "Pare na frente de algo, ou toque em Conta mais, para ouvir o resto."
  - Button "Começar" = asks location **and** unlocks audio in the same tap (today's `start()`), then never shows again. During the test, add the line "Deixe a tela ligada" (removed when the app is native).
- Why: unsupervised testers (Lisbon) and every future user; it is the cheapest way to cut the guide document to a link.

### 3.3 Player: "A seguir", progress, "Repetir" (P6)

- **[Measured]** While a story plays the player shows gauge, title, text, source and four buttons. There is no sense of how long the story is, of what comes next, or a way to hear the last sentence again (street noise).
- Proposal:
  - **Progress ring** around the gauge (time left of the current part). Answers "is this long?" at a glance.
  - **"A seguir"**: one row with the next two stories (layer colour, title, distance). Tap = play now; that replaces "Ver 1 perdida" with something forward-looking and gives the walker agency without menus. Missed stories stay at the end of the same list.
  - **"Repetir 10 s"** as a small secondary control; it also maps to the lock screen (`seekbackward`, see P8).
- Keep the 2 × 2 grid during the test (UX-REVIEW F6); after, "Conta mais" and "Pular" stay primary, like/dislike become small (for example a long press on the title, as in the sketch).

### 3.4 A calmer map that tells you where the stories are (P7)

- **[Measured]** Base map = standard OSM tiles in greyscale: every shop, church and theatre has its own icon, at the same visual weight as the story dots. Near Plaça de Catalunya: 529 stories nearby, all dots the same size; the one playing is not singled out on the map.
- Proposal: a basemap without POI icons (for example a "light, no labels" vector or raster style; check the provider's terms and free tier first), story dots in the four pastel layers, **the playing story larger with its title**, the next two numbered 1 and 2 (matching "A seguir"), heard ones faded (already). During a story, dim the map a little so the player is the focus.
- **[Fact]** Apple's current design language treats controls as a functional layer floating above the content and giving way to it ([Apple Newsroom, Liquid Glass](https://www.apple.com/gr/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design/)); Wexplo already moved to it on iOS 26 ([App Store](https://apps.apple.com/us/app/id6758920965)). For a web app the lesson is the hierarchy, not the glass effect: map as quiet content, the player and two actions floating above it.

### 3.5 The lock screen as the main screen (P8) — partly possible on the web today

- **[Fact]** Safari supports the Media Session API since 15 ([web.dev](https://web.dev/articles/media-session)); lock-screen artwork on iOS works since Safari 16.4 ([D. Bushell](https://dbushell.com/2023/03/20/ios-pwa-media-session-api/)).
- **[Measured]** `index.html` sets title, artist "Camadas" and album = layer name; no artwork; handlers for play, pause and next track only; and it works only when the natural voice (`<audio>`) plays, not the device voice.
- Proposal (web, cheap): artwork = the layer gauge as a square image per layer (four PNGs); artist = "Do bairro, a 20 m"; add `seekbackward` (Repetir) and, if tested comfortable, `previoustrack` = "Conta mais". Natural-voice coverage on the routes becomes a UX requirement, not only a sound-quality one.
- Proposal (native, §4.1): a **Live Activity** with the layer gauge, the title and one button ("Conta mais"). **[Fact]** Apple's guidance: buttons in a Live Activity only for an essential part of the activity ([WWDC23 "Design dynamic Live Activities"](https://developer.apple.com/wwdc23/10194)); presentations on the Lock Screen and in the Dynamic Island ([HIG Live Activities](https://developer.apple.com/design/human-interface-guidelines/live-activities)).

### 3.6 After the walk: "Seu passeio" (P9) — useful already in the sessions

- Nothing today closes the walk; the CSV is the only record.
- Proposal: when the walk stops, one card: the route line on the map, how many stories per layer, the deepest one heard, missed ones to listen at home, sources. Share as an image.
- Why now: in the sessions it is a recall aid the interviewer can use **after** the free-recall question (C3), and it shows the participant the layers they actually heard. As a product it is the "summary" moment Apple Fitness has after a workout, and the hook to come back.
- **[Fact]** Apple's walking audio (Time to Walk) pairs the story with photos timed to the moment they are mentioned ([Apple Newsroom](https://www.apple.com/newsroom/2021/06/apple-fitness-releases-new-episodes-of-time-to-walk-starting-june-28/)). The summary could do the same with the place photo (Wikimedia Commons, licence permitting).

### 3.7 Hands-free "what is that?" (P10)

- **[Fact]** Microsoft Soundscape, built for walking with the phone away, had three buttons: My Location, Around Me (four places in a 360° sweep) and Ahead of Me (five places in front) ([Microsoft Research](https://www.microsoft.com/en-us/research/product/soundscape/features/)); a history of callouts to repeat or expand ([Microsoft Accessibility Blog](https://blogs.microsoft.com/accessibility/microsoft-soundscape-lighting-up-the-world-with-sound/)); and media-button control with the screen locked ([Soundscape community docs](https://scottish-tech-army.github.io/Soundscape-Android/developers/voice-and-audio-control.html)). The code is open source ([github.com/microsoft/soundscape](https://github.com/microsoft/soundscape)).
- Proposal: **"O que é isso à frente?"**: one big button (and later a media-button gesture) that names the next one to three stories ahead in the direction of walking, one line each, and plays the one you pick. It turns the guide from a radio into something you can ask, without free-form AI and without hallucination risk. Direction of travel comes from the last GPS fixes.

## 4. Strategy and next steps

### 4.1 Native shell: when, and how small

- **[Fact]** Free Capacitor plugins give background location and native geofencing on iOS and Android while keeping a web app as the UI ([Cap-go/capacitor-background-geolocation](https://github.com/Cap-go/capacitor-background-geolocation)).
- **[Fact, caution]** Even native, iOS background location can be suspended; a developer reports deliveries stopping after 2–5 min with the screen locked on iOS 27 ([Apple Developer Forums 844579](https://developer.apple.com/forums/thread/844579)). Geofences around the next stories are the usual robust pattern.
- Proposal: if the test says continue (field-test plan §6), the next build is **`index.html` inside a Capacitor shell**, adding only: background location, geofences for the next N stories, Media Session/Now Playing, and a Live Activity. Same CSV contract. That keeps "single file, no build step" for the content and design work, and fixes the one thing the web cannot do.

### 4.2 Conversation is not the moat; grounded conversation might be

- **[Fact]** Voice Q&A while walking is already common: Wexplo "Ask Anything: Voice Q&A" ([App Store](https://apps.apple.com/app/id6758920965)), Guidude follow-up questions by voice ([App Store](https://apps.apple.com/app/id6778813799)), Matzu "the guide that talks back" ([App Store](https://apps.apple.com/app/id6777523260)), Audiala "Ask Anything", online only ([FAQ](https://audiala.com/faq/)). Narrator choice is common too (Waytale, 7 narrator styles: [Product Hunt](https://www.producthunt.com/posts/1009985)).
- So the UX should show what the others do not have: **every answer says where it comes from**, and "não sei, não está na memória da cidade" is a valid answer (memory note of 2026-12; D26). The layer of each answer is visible and audible (P4).

### 4.3 For people who live there (H4): new layers on known streets

- [Hypothesis] Residents will not re-listen to icons; they might come back for the next layer of a street they walk daily (Balthazar's own walk is the test case).
- Proposal (after the test): remember what was heard per street; on a known street play the deepest unheard story first and say so once ("Esta rua você já conhece. Hoje, do bairro."). Light progress per neighbourhood, no badges or nagging (backlog 10 rules).

## 5. Priority

| # | Proposal | When | Cost | Why this order |
|---|---|---|---|---|
| P1 | Rewrite the Barcelona **session route** in style 2 + audio | Before Barcelona sessions | ~6 batches, pipeline exists | Otherwise the two cities are not comparable |
| P2 | Pacing rule (quiet time + distance, no icons-first) | Before sessions, calibrate once | Small change in `check()`/`next()` | Talk-time 65 % vs 19 % and layer 3 dropped first bias H3 |
| P5 | Welcome screen (incl. "tela ligada" during the test) | Before the Lisbon tester | Small | Unsupervised testers |
| P3 | Log `dwell` (no behaviour change) | Before sessions | Small | Cheapest test of hands-free depth |
| P9 | "Seu passeio" summary | Before sessions if time; else after | Medium | Recall aid in interviews; product loop |
| P4 | Layer earcons | After the test | Four sounds | Makes the differentiator felt |
| P8 | Lock screen artwork + seek back (web) | After the test | Small | Most-seen screen in a pocket product |
| P6 | Progress ring, "A seguir", "Repetir" | After the test | Medium | Agency without reading |
| P7 | Quieter basemap, focus on the playing story | After the test | Small–medium | Hierarchy |
| P10 | "O que é isso à frente?" | After the test | Medium | Interactivity without AI risk |
| — | Native shell + Live Activity (§4.1) | If the test says continue | Large | The one thing the web cannot do |

Small fix noticed (not a proposal): **[Measured]** at 375 px the Ajustes dialog is 22 px wider than its box (`scrollWidth` 357 vs `clientWidth` 335); the voice preview ▶ and the inputs are cut on the right. Also consider moving the layer thresholds and the live switch into a "Pesquisa" section, so testers do not touch them.

## 6. Open questions for Balthazar

1. P1 and P2 change what the Barcelona sessions hear. Do them before the sessions (recommended), or keep the sessions as they are and note the difference?
2. P2 pacing: is a guide that stays quiet ~20 s between stories what you want, or do you prefer a dense guide in the Gòtic?
3. Native shell: build it only if the test says continue (recommended), or earlier because your own daily walk needs the phone in the pocket?
4. Which of P3/P5/P9 would you want before the Lisbon tester walks?
