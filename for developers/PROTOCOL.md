# Driving aiava: protocol, version 1

The one way to drive it. The **driver** is whoever decides what is said: an LLM, a program, or a person with sliders. **aiava** is the page with everything behind it.

Messages are JSON. How they travel is a separate matter (last section).

## Rules

1. **Meaning, not muscles.** A driver says what is meant. The networks decide how lips, head and shoulders do it.
2. **Everything is optional except the words.** `{"do": "say", "text": "Hello."}` is complete.
3. **Every value has a neutral.** Leave it out and aiava behaves by itself.
4. **Levers run from 0 to 1, or -1 to 1.** 1 is as far as it was taught; more is cut off. Directions are as seen on the screen: plus is right and up.
5. **aiava always reports what really happened,** not what was asked.
6. **No intelligence needed.** A script that sends plain sentences gets a complete performance. How clever or how fast a driver is, is the user's choice; aiava does not mind.
7. **What aiava does not know, it refuses by name.** Nothing is ignored in silence.

## To aiava

| Message | What it does |
|---|---|
| `say` | speaks a line, with mood, eyes and stress |
| `stop` | ends the line: `"at": "word"` (default) or `"now"`; waiting lines are dropped |
| `mood` | changes its mood without words: `"mood": "Concerned"`, or `null` for none |
| `look` | moves its eyes without words, and the head a little with them: `"at": "aside"` or `"at": [0.5, 0.2]`, `"for"`: seconds. `"at": "thinking"` holds the eyes up until the eyes are sent elsewhere, by a mark such as `[you]` or by `look`, the end of the line being said, or 20 s; send it before the words, or put `[thinking]` in the text |
| `face` | holds levers by hand |
| `voice` | sets how it speaks from now on: `{"do": "voice", "rate": 0.9}`; without values, back to neutral |
| `presence` | what the driver is doing: `"state"`: `heard`, `working`, `asking`, `done` or `idle` |
| `describe` | asks what it can do; the answer lists everything below |

The answer to every message is `{"ok": true}`, or `{"refused": "why"}`.

### say

    {"do": "say", "id": "a1", "text": "[Warm] [you] Hello. That was a *long* night.",
     "voice": {"rate": 0.9}, "when": "next"}

- `plain`: true means the text is only words; brackets and stars in it are not marks.
- `text`: words with marks, listed in `DRIVE.md`. `[Mood]` with a capital, `[look]` in small letters, `*stress*`.
- `voice`: for this line only.
- `when`: `next` waits its turn (default), `now` ends the present line at the end of its word.
- `id`: chosen by the driver, returned in every report about the line. Without one, aiava makes one.
- `text` may be long: aiava cuts it into sentences and starts with the first. A mood lasts until the next one.
- `more`: true means the text is not finished; the next `say` with the same `id` goes on with it, and one without `more` ends it. It starts on the first complete sentence. For text that an LLM is still writing.
- `expires`: seconds the line may wait before it is dropped and reported. Without it, it waits as long as it takes.

### face

    {"do": "face", "set": {"smile": 0.6, "tilt": -0.3}, "for": 4}

`for` is in seconds; without it, the levers are held until `{"do": "face", "release": ["smile"]}` or `"release": "all"`.

| Lever | Range | Plus is |
|---|---|---|
| `smile` | -1 to 1 | smile; minus is serious |
| `mouth_open` | 0 to 1 | open, without speech |
| `eyes_open` | 0 to 1 | 1 is normal, 0 closed |
| `eyes_narrow` | 0 to 1 | narrowed |
| `look_x`, `look_y` | -1 to 1 | right, up |
| `brows_up`, `brows_worried`, `brows_pinched` | 0 to 1 | more |
| `turn`, `nod`, `tilt` | -1 to 1 | right, up, clockwise |

There are no levers for single lip movements. Speech needs the lips, and nobody can place them by hand in time.

### voice

| Value | Neutral | Useful range | Meaning |
|---|---|---|---|
| `rate` | 1 | 0.8 to 1.2 | speed |
| `pause` | 1 | 0.5 to 2 | length of pauses |
| `pitch` | 0 | -3 to 3 | semitones higher or lower |
| `range` | 1 | 0.5 to 2 | size of the melody |
| `loud` | 0 | -0.5 to 0.5 | loudness |
| `manner` | 0 | 0 to 1 | how much of a livelier way of speaking |

These come on top of what the mood does to its voice.

## From aiava

| Report | When | Holds |
|---|---|---|
| `ready` | a page has opened | version; `sound`: false if the browser waits for a click |
| `started` | the first sound of a line is heard | `id` |
| `finished` | the line was said to its end | `id` |
| `stopped` | the line was cut off | `id`, `said`: the words that were heard |
| `dropped` | the line was never said | `id`, `why` |
| `refused` | a message made no sense | `id`, `why`, for example `no such mark: [happy]` |
| `typing` | the person is typing on the page | nothing else |
| `heard` | the person sent something | `text` |

`heard` makes a conversation: the page passes on what the person typed, and the driver answers with `say`.

## Who wins

1. Lips that must close for a sound.
2. Speech.
3. Levers held by hand.
4. Eye marks and `look`.
5. Mood.
6. What it does by itself: blinks, breath, glances, head.

## How messages travel

| Way | How |
|---|---|
| A program on the same PC | it listens on a WebSocket, and the page connects to it: `?driver=ws://localhost:8422` |
| In the page | `avatar.send()` and `avatar.listen()` |
| A page around aiava | `postMessage`, with `?driver=parent` |

Instructions for an agent, with a link and a driver that work: `DRIVE.md`.

The page only ever links to the PC it is open on. What the person types goes to the driver and nowhere else.

## Decided

- **Speed and choice of driver belong to the user,** not to aiava. A slow driver works; the user can put a faster one in its place at any time.
- **Several drivers may send.** Lines wait in turn; `stop` works for all.
- **What is typed on the page** goes to every driver. Without one there is no box to type in; it is a reader.
- **Version** 1. New things may be added within a version, never changed.

## Later

- A driver's own moods: a mood is a few numbers.
