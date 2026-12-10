# ABA Miku Macro

Auto-taps the note circles of Miku's songs.
You cast the move yourself like normal (1 or 3); the macro spots the first blue
note circle on screen and taps the rest on time.

- Runs quietly in the background with a small label in Roblox and a tray icon to close it
- Windows only

## Which file?

| Your screen | Start with |
|---|---|
| 2560 x 1440 | `START miku.bat` (runs `miku.pyw`) |
| 1920 x 1080 | `START miku 1080p.bat` (runs `miku_1080p.pyw`) |

Roblox should be **fullscreen**. In a window, open the `.pyw` in a text editor and set
`SCREEN_SCALE` (1080p file) to the game area's height / 1440.

## Reqs

1. Install [Python](https://www.python.org/downloads/) and tick **"Add python.exe to PATH"**
   in the installer.
2. Double-click the `START` file for your screen. The first time it installs
   `numpy` and `dxcam` (see `requirements.txt`), runs a quick self-check, then starts the macro.

Nothing pops up when it starts - go into Roblox and a small label shows up there.

## Keys (only while Roblox is the active window)

| Key | What it does |
|---|---|
| F1-F4 | Pick a song: Magical Cure / Senbonzakura / Rolling Girl / Monitoring |
| F6 | Auto-notes on / off |
| F7 | Tap logger (tap a song yourself, copies a timing line) |
| F8 | Show what the hotbar reads |
| **Ctrl+F8**, **then 0-7** | **Teach a move name (see below) IMPORTANT** |
| Ctrl+Alt+F8 | Forget taught names |
| F9 | Reload (after editing *gs) |
| Click | Stops notes that are playing |
| / | Pause while typing in chat (Enter, Esc or a click resumes) |
| Ctrl+End | Exit (or right-click the teal tray icon -> Exit) |

## Move name not recognised?

Press **F8**. If a move shows the wrong name or none, show that move on your hotbar,
press **Ctrl+F8**, then its number. You only do this once per move; it is saved in
`MikuSongs.ini` / `MikuSongs_1080p.ini`.

| Key | Move | Key | Move |
|---|---|---|---|
| 0 | Leek Spin | 4 | Monitoring |
| 1 | Magical Cure | 5 | Virtual Idol |
| 2 | Senbonzakura | 6 | Sound Star (awakened) |
| 3 | Rolling Girl | 7 | Musical Score (awakened) |

## Tuning the timing

Open the `.pyw` in any text editor (VS Code, Notepad...). Near the top is
`SONG_TIMES`. Each line reads left to right: wait, TAP, wait, TAP ... in milliseconds,
counted from when the song's first circle shows up.

- A tap too **early**? make its number bigger.
- A tap too **late**? make its number smaller.
- Changing a number moves every tap after it, so tune from the left.

Songs in `FOLLOW_SONGS` (Rolling Girl) tap every circle a fixed time after it appears
instead. Save, then press **F9** in game.

`miku_taps.log` records circle and tap times for each run, handy for tuning.

## Files it creates

`miku_taps*.log`, `miku_errors*.log`, `MikuSongs*.ini` and `miku.pid` are made next
to the script while it runs. They are personal to your PC and ignored by git.
