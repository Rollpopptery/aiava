# aiava

**Reads aloud, with a face.**

[![Six expressions of aiava](expressions.jpg)](https://rollpopptery.github.io/aiava/)

*A computer-made face: six moments from the app.*

A web page with a photo-real face that reads any text you give it. Voice, face and movement are made in your own browser. Nothing is installed, and nothing leaves your computer.

## Two ways to use it

**[Open it in your browser](https://rollpopptery.github.io/aiava/)** to try it. The first visit loads about 400 MB.

**[Download it](https://github.com/Rollpopptery/aiava/archive/refs/heads/main.zip)** to keep it (about 400 MB). Unpack the ZIP, open the folder, and double-click `index.html`. From then on it needs no network.

Then type a text, or open one, and press **Say**.

## Requirements

- A browser with WebGPU. Without it, aiava runs on the processor, with fewer pictures a second.
- On Linux, Chromium browsers may need "Unsafe WebGPU Support" and "Vulkan" turned on in `chrome://flags`.

Tested with Chromium 149 on Linux, on an Intel i7-13620H with its built-in graphics: 26 pictures a second while speaking.

## Developers

Your own program or LLM can drive it: words, moods, eyes and interruptions, over a WebSocket on the same computer. See [`for developers/DRIVE.md`](for%20developers/DRIVE.md).

## Terms

Free for non-commercial use: [CC BY-NC 4.0](LICENSE). The parts made by others keep their own licences: [`licences.txt`](licences.txt). The face is computer-made.
