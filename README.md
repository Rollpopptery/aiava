# aiava

Stand-alone talking avatar. Runs locally in the browser, on WebGPU.

[![aiava](expressions.jpg)](https://rollpopptery.github.io/aiava/)

Text in; speech, lip sync, facial expression and head movement out, generated in real time by neural networks on the client. No backend, works offline.

[Live demo](https://rollpopptery.github.io/aiava/) (70 MB initial load) · [Download](https://github.com/Rollpopptery/aiava/archive/refs/heads/main.zip) (70 MB)

## Usage

Unpack and open `index.html`; `file://` is fine.

Text accepts inline markup for mood, gaze and stress:

```
[Warm] Hello. [recall] I *almost* forgot. [Amused] You again?
```

## API

JSON messages over a local WebSocket, `postMessage`, or `avatar.send()` in the page. Streaming text input, interruption, and events for speech and user input. Connect any program or LLM.

```
index.html?driver=ws://localhost:8422
{"do": "say", "text": "[Warm] Hello."}
```

Docs and a dependency-free Python client: [`for developers/`](for%20developers/DRIVE.md)

## Raspberry Pi 5

[![aiava on a Raspberry Pi 5](pi5.jpg)](https://github.com/Rollpopptery/aiava/releases/download/pi5-1.0.0/aiava-pi5.tar.xz)

Runs natively in a borderless window. Browser controls, text socket for programs. No installation, works offline.

[Download](https://github.com/Rollpopptery/aiava/releases/download/pi5-1.0.0/aiava-pi5.tar.xz) (73 MB)

```
tar xf aiava-pi5.tar.xz
cd aiava
./start
./controls
```

## Requirements

WebGPU; falls back to WASM at a reduced frame rate. On Linux, Chromium may need `#enable-unsafe-webgpu` and `#enable-vulkan` in `chrome://flags`.

## Stack

Custom networks for speech (6.8M parameters, distilled from Kokoro-82M), face rendering, lips and head motion; ONNX Runtime Web.

## License

[CC BY-NC 4.0](LICENSE). Third-party components: [`licences.txt`](licences.txt).
