# Driving aiava: instructions for an agent

aiava is a web page that speaks, with a face. You are the driver: a program on the same PC that decides what it says. It needs no LLM of its own, and works with any that you use.

## Connect

1. Your program listens on a WebSocket. `web_link.py` does it in plain Python, with nothing to install; any WebSocket server will do.
2. Open the page with the address of your program: `file:///.../index.html?driver=ws://localhost:8422`. Paste it into the browser; some launchers drop the part after the `?`. The person clicks once on the page, so the browser allows sound; until then `sound` in `ready` is false or null.
3. aiava connects, sends `ready`, and shows a box for talking with it. It keeps trying while you restart. Only addresses on the same PC are accepted.

`web_driver.py` is a complete conversation. Put your LLM into its `answer()`.

**An agent that works in separate commands,** such as one in a terminal, cannot hold a connection open. Start `python3 web_hold.py` in the background. Then add a line to `to_aiava.jsonl` to send a message, and read `from_aiava.jsonl` for the reports:

    echo '{"do": "say", "id": "r1", "text": "[Warm] [you] Hello."}' >> to_aiava.jsonl

To hold a conversation, send your answer and wait in the same command until the next `heard` appears.

Your own page or browser automation can also call it directly, without a connection:

    avatar.send({do: 'say', text: 'Hello.'})        // the answer
    const off = avatar.listen(report => ...)        // everything that really happens
    // wait for avatar.ready, or the window event 'avatar'

Embedded in another page: open aiava as `index.html?driver=parent` in an iframe, send with `postMessage`, and receive the same reports.

## Be quick

- **Send text while your LLM writes it:** `{"do": "say", "id": "a1", "text": "...", "more": true}`, again and again with the same `id`, and once without `more` to finish; that last text may be empty. Pieces may be cut anywhere. It starts on the first complete sentence.
- **Make the first sentence short,** but not a single word. Three to six words is good.
- A message takes under a millisecond. Making a sentence takes one to two seconds, so that is what to plan for.

## Messages to aiava

    {"do": "say", "id": "a1", "text": "[Warm] [you] Hello. That was a *long* night."}
    {"do": "say", "text": "Stop, this is urgent.", "when": "now"}
    {"do": "stop"}                                   ends at the end of the word; "at": "now" at once
    {"do": "mood", "mood": "Concerned"}              without words; null for none
    {"do": "look", "at": "aside", "for": 2}          or "at": [0.5, 0.2], right and up
    {"do": "look", "at": "thinking"}                 before the words, while you work it out; [you] in the text ends it
    {"do": "face", "set": {"smile": 0.6, "tilt": -0.3}, "for": 4}
    {"do": "voice", "rate": 0.9}                     from now on; without values, back to neutral
    {"do": "presence", "state": "working"}           heard, working, asking, done or idle
    {"do": "describe"}                               everything it knows, with ranges

Every message gets `{"answer": "say", "ok": true, "id": "a1"}` or `{"answer": "say", "refused": "why"}`.

## Reports from aiava

`ready`, `started`, `finished`, `stopped` (with `said`: the words that were heard), `dropped` (with `why`), `refused`, `typing`, and `heard` (with `text`: what the person typed). When the person sends something while it speaks, it stops by itself at the end of the word: `heard` comes first, then `stopped`. Answer at once; your line waits its turn.

## Marks in the text

**Moods**, with a capital, at the start or where they change: [Warm] [Attentive] [Amused] [Doubtful] [Concerned] [Laugh]. A mood stays until the next one.

**Eyes**, in small letters, just before the word: [you] at the person, [recall] remembering, [think] working it out, [thinking] eyes up across sentences until [you] or another direction, or the end of the line, [aside] in passing, [far] into the distance, [down], [wide] surprised, [lift] making a point, [pinch] a difficulty, [narrow] sly, [soft], [worry].

**Stress:** a star on each side of a *word*.

One mood and one or two eye marks a sentence are enough. Plain text without marks works too; with `"plain": true`, brackets and stars are only text.

## For the LLM's instructions

This is spoken conversation: one to three short sentences, no lists, no code, no emoji. Give it the marks above and ask it to use them sparingly.

`PROTOCOL.md` has every detail.
