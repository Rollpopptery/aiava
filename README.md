# aiava

**Reads aloud, with a face.**

A web page with a photo-real face that reads any text you give it. Voice, face and movement are made in your own browser. Nothing is installed, and nothing leaves your computer.

## Two ways to use it

**[Open it in your browser](https://rollpopptery.github.io/aiava/)** to try it. The first visit loads about 550 MB.

**[Download it](https://github.com/Rollpopptery/aiava/archive/refs/heads/main.zip)** to keep it (about 400 MB). Unpack the ZIP, open the folder, and double-click `index.html`. From then on it needs no network.

Then type a text, or open one, and press **Say**.

aiava needs graphics access (WebGPU) to run well. Without it, it says so and runs slowly. Tried so far: Chromium on Linux, with "Unsafe WebGPU Support" and "Vulkan" turned on in `chrome://flags`.

## Developers

Your own program or LLM can drive it: words, moods, eyes and interruptions, over a WebSocket on the same computer. See [`for developers/DRIVE.md`](for%20developers/DRIVE.md).

## Terms

Free for non-commercial use: [CC BY-NC 4.0](LICENSE). The parts made by others keep their own licences: [`licences.txt`](licences.txt). The face is computer-made.
