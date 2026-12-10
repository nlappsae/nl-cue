<p align="center"><img src="icon.svg" width="96" alt="NL Cue icon"></p>

# NL Cue

A free, open-source audio cue player for live events that runs in your browser. Load your audio files into a numbered cue list and fire them with a big GO button or hotkeys, with clear timing for the operator. It covers the basic audio cues of QLab, with no install and no account.

**Version 0.1**

## Features

- **Cue list with GO:** Space plays the standby cue and moves standby to the next one.
- **Any format the browser can decode:** MP3, WAV, AAC/M4A, OGG, Opus, FLAC, and audio from MP4/WebM video.
- **Timing:** a large remaining-time clock that turns amber at 10 s and red at 5 s, plus elapsed time, duration and loop count.
- **Waveform and level meter:** see the playing cue's waveform, jump within it, and watch a stereo dBFS meter with peak hold.
- **Loops, fades and crossfades** for each cue.
- **Trim** start and end points by dragging markers on the waveform.
- **Auto-continue** into the next cue, with an optional wait or an overlapping crossfade.
- **Play over others:** sound effects and stings can play on top of a bed. By default, a new cue stops the others.
- **Hotkeys:** letters, numbers or F-keys fire cues instantly.
- **Colours and notes** for each cue. The standby cue's note shows under GO.
- **Show mode:** locks editing during the show while GO, Stop and hotkeys keep working.
- **Multi-select, remove and undo.**
- **Projects:** save shows in the browser, or export a whole show with its audio as one `.zip` file to move to another computer.
- **Output device selection** in Chrome and Edge.
- **Built-in help:** press `?`.

## Using it

1. Download `index.html` (or the whole repository) and open it in Chrome or Edge.
2. Drop audio files onto the page, or click **Add audio**.
3. Press **Help** in the app for full instructions.

Everything runs locally. Your audio and projects stay in your browser on your computer. Nothing is uploaded, and there is no tracking.

## Keyboard shortcuts

| Key | Action |
| --- | --- |
| Space | Play standby cue |
| Esc | Stop all (press twice to cut) |
| P | Pause / resume |
| ↑ ↓ | Move standby |
| L | Toggle loop on standby |
| Delete | Remove selected cues |
| Ctrl/⌘ + Z | Undo remove |
| Ctrl/⌘ + A | Select all |
| Ctrl/⌘ + S | Save project |
| ? | Help |

## Browser support

Works best in current Chrome or Edge on Windows or macOS. Safari and Firefox play cues too, but choosing an output device only works in Chrome and Edge. AIFF and CAF files play only in Safari.

## Credits

Built with the browser's own Web Audio and IndexedDB features, with no third-party code libraries. Type is set in IBM Plex Sans Condensed and IBM Plex Mono (SIL Open Font License).

QLab is a trademark of Figure 53, LLC. NL Cue is an independent project and is not affiliated with or endorsed by Figure 53.

## License

[MIT](LICENSE) © 2026 Neville Lobo, NL Productions LLC. Provided as is, without warranty. Always test your show on the computer you'll use before doors open.
