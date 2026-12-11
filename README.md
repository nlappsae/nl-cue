<p align="center"><img src="icon.svg" width="96" alt="NL Cue icon"></p>

# NL Cue

A free, open-source audio cue player for live events that runs in your browser. Load your audio files into a numbered cue list and fire them with a big GO button or hotkeys, with clear timing for the operator. It covers the basic audio cues of QLab, with no install and no account.

**Version 0.3**

## Which version do I need?

There are two versions with the same features. Shows move between them with **Save file**.

| | **NL Cue** | **NL Cue for Tablets** |
| --- | --- | --- |
| For | Windows and Mac laptops and desktops | iPad and Android tablets |
| How you get it | Download a zip, unzip it, double-click `NL_Cue.html` | Open a web link, then add it to the Home Screen |
| Internet during the show | Not needed | Not needed once it's on the Home Screen |
| Controls | Mouse and keyboard (touchscreens work too) | Touch (a tablet keyboard works too) |
| Where your audio is kept | In the browser on that computer | On that tablet |

<p align="center">
  <a href="https://github.com/nlappsae/nl-cue/raw/main/NL-Cue.zip"><img src="https://img.shields.io/badge/Download_NL_Cue-Windows_%26_Mac-2F6BFF?style=for-the-badge" alt="Download NL Cue for Windows and Mac"></a>
  &nbsp;
  <a href="https://nlappsae.github.io/nl-cue/"><img src="https://img.shields.io/badge/Open_NL_Cue_for_Tablets-iPad_%26_Android-1FB866?style=for-the-badge" alt="Open NL Cue for Tablets"></a>
</p>

<p align="center"><b><a href="https://github.com/nlappsae/nl-cue/raw/main/NL-Cue.zip">Download NL Cue for laptops (.zip)</a></b> · <b><a href="https://nlappsae.github.io/nl-cue/">Open NL Cue for Tablets</a></b></p>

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
- **Bitfocus Companion / Stream Deck** (laptop version): fire GO, Stop, Pause or any cue from Companion buttons, and show the countdown and cue names on them.
- **Built-in help:** press `?`.

## NL Cue for laptops: download and run

NL Cue is a single file that runs on your own computer. Nothing to install, and no internet needed during a show.

1. **[Download NL Cue](https://github.com/nlappsae/nl-cue/raw/main/NL-Cue.zip)**. The file is called `NL-Cue.zip`.
2. Unzip it and keep the folder somewhere permanent, such as Documents.
3. Double-click `NL_Cue.html` to open it in Chrome or Edge. For quick access, bookmark it or pin the tab.
4. Drop audio files onto the page, or click **Add audio**. Press **Help** in the app for full instructions.

Your cues and saved projects are stored in the browser on that computer. Keep opening the same `NL_Cue.html` from the same place, because a copy in a different folder starts with an empty list. Use **Save file** to back up a show or move it to another computer.

## NL Cue for Tablets: install on iPad or Android

Tablets can't run a downloaded HTML file, so the tablet version opens from a web link and installs to the Home Screen like an app.

1. On the tablet, open **[nlappsae.github.io/nl-cue](https://nlappsae.github.io/nl-cue/)** in Safari (iPad) or Chrome (Android).
2. **iPad:** tap Share (the square with an arrow), then **Add to Home Screen**. **Android:** tap **Install** when it's offered, or open the ⋮ menu and choose **Install app**.
3. Open NL Cue from the Home Screen. It runs full screen and works without internet from then on.
4. Put your tracks in the Files app (iPad) or in a folder on the tablet (Android), then tap **Add audio**. Tracks in the Apple Music library can't be used.

Tap ▶ on a cue to play it directly, and press and hold a cue to select several. Cues play even when the iPad's silent switch is on. Use **Save file** now and then to keep a backup in Files or Drive.

Everything runs on your own device. Nothing is uploaded, and there is no tracking.

## Bitfocus Companion and Stream Deck (laptop version)

NL Cue can link to [Bitfocus Companion](https://bitfocus.io/companion) on the same computer or network.

1. In NL Cue, click **Companion** in the header, tick **Connect to Companion** and enter Companion's address (usually `127.0.0.1:8000`). Press **Test**.
2. In Companion, create these custom variables: `nlcue_cmd`, `nlcue_state`, `nlcue_cue`, `nlcue_remaining`, `nlcue_elapsed`, `nlcue_standby`, `nlcue_alert`.
3. **Commands:** give a button the action *Internal → Custom variable: Set raw value* on `nlcue_cmd`, with one of these values: `go`, `stop`, `cut`, `pause`, `restart`, `next`, `prev`, `play:3` or `standby:3`.
4. **Status:** use `$(custom:nlcue_remaining)`, `$(custom:nlcue_cue)` and the other variables in button text. `nlcue_alert` changes to `warn` at 10 seconds left and `crit` at 5 seconds, ready for button colour feedbacks.

The link is off until you switch it on, and it runs separately from playback, so a missing Companion never affects your cues. If Companion won't let the browser read commands back, NL Cue still sends its status, and you can control it with key presses from Companion's VICREO Listener module instead.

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

On a tablet without a keyboard, use the on-screen buttons. A keyboard attached to the tablet works with all of these shortcuts.

## Browser support

NL Cue works best in current Chrome or Edge on Windows or macOS. NL Cue for Tablets needs iPadOS 16.4 or later, or a current Chrome on Android. Safari and Firefox play cues too, but choosing an output device only works in Chrome and Edge. AIFF and CAF files play only in Safari.

## Credits

Built with the browser's own Web Audio and IndexedDB features, with no third-party code libraries. Type is set in IBM Plex Sans Condensed and IBM Plex Mono (SIL Open Font License).

QLab is a trademark of Figure 53, LLC. NL Cue is an independent project and is not affiliated with or endorsed by Figure 53.

## License

[MIT](LICENSE) © 2026 Neville Lobo, NL Productions LLC. Provided as is, without warranty. Always test your show on the computer you'll use before doors open.

## For developers

`NL_Cue.html` is the only source file. The tablet version in `docs/` (served by GitHub Pages) is built from it with `python3 tools/build_tablet.py`, which adds the Home Screen manifest and the offline cache. `tools/make_icons.py` renders the tablet icons from `icon.svg`.
