# aiava

**A stand-alone talking avatar that runs on your own computer.**

[![Six expressions of aiava](expressions.jpg)](https://rollpopptery.github.io/aiava/)

Give aiava a text and it speaks it, with a natural voice, matching lips, expression and movement. Everything is generated live on your machine: no server, no account, no cloud, nothing to install.

## Run it

1. **[Download aiava](https://github.com/Rollpopptery/aiava/archive/refs/heads/main.zip)** (about 400 MB) and unpack it.
2. Open `index.html`. It runs in your browser, also without a network.
3. Type or open a text, and press **Say**.

Or **[try it online](https://rollpopptery.github.io/aiava/)** first.

## What it does

- **Reads** any English text, from a line to a whole story.
- **Acts:** six moods, glances and stressed words, written into the text: `[Warm] Hello. [Amused] You again?`
- **Takes direction:** your own program or LLM can drive it live, and hears back what was said and what the person typed.

## Requirements

- A browser with WebGPU. Without it, aiava runs on the processor, with fewer pictures a second.
- On Linux, Chromium browsers may need "Unsafe WebGPU Support" and "Vulkan" turned on in `chrome://flags`.

## Developers

aiava is driven with short JSON messages over a WebSocket on the same computer. Start with [`for developers/DRIVE.md`](for%20developers/DRIVE.md).

## Terms

Free for non-commercial use: [CC BY-NC 4.0](LICENSE). The parts made by others keep their own licences: [`licences.txt`](licences.txt).
