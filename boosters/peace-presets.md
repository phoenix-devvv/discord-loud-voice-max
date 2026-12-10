# Peace Equalizer Presets Guide — GUI control for Equalizer APO presets

Peace (Peter's Equalizer APO Configuration Extension) is a free GUI for Equalizer APO, by Peter Verbeek, GPLv2. It adds sliders, a live graph, presets, hotkeys, and per-device profiles on top of Equalizer APO's text configs. Use it if you like sliders and one-click preset switching, instead of editing `config.txt` by hand.

Download Peace only from its official SourceForge project page (sourceforge.net/projects/peace-equalizer-apo-extension). The project page warns about a scam site using the Peace name — do not download Peace from any other site.

## Install order (do this once)

1. **Equalizer APO must be installed first.** If you already have it, do **not** reinstall it — Peace installs on top of it. Check: Start menu > Configurator exists, and your mic is ticked under Capture devices.
2. Run `PeaceSetup.exe` (as administrator). It will ask which Equalizer APO config to use — accept the default.
3. Restart the PC if prompted. Peace writes its own configuration for Equalizer APO (`peace.txt` in the Equalizer APO config folder) — every slider change is audible as soon as you let go or tab out of a field.
4. Open Peace from the Start menu or system tray. Pick your device in the **Devices** drop-down on the right. For a mic preset, pick your **microphone** — choosing a single device keeps your microphone EQ out of your headphones. Picking the wrong device is the most common Peace mistake.

## Built-in presets — what ships with Peace

Peace ships with presets in the list at the bottom-left. A click switches instantly. The built-in set includes, among others:

| Built-in preset | What it does | Use it for |
|---|---|---|
| Dance | Bass + treble lift, scooped mids | Music, not voice — do not use for a mic |
| Rock | Bass + presence lift | Music, not voice |
| Classic | Gentle, flat-ish with a slight lift | Music, starting point for tuning |
| Bass Boost | Low shelf boost | Music / headphones, not a mic — it will make your voice boomy and muddy |

None of the built-in music presets are voice presets. Do not use Dance / Rock / Bass Boost on your microphone — they are for headphones/speakers. For a mic, use the voice presets below (our v3/v4/v5 EQ saved as Peace presets), or the community presets in `community/`.

## How to import a preset (two ways)

### Way 1 — Open an Equalizer APO config in Peace (easiest for our presets)

1. In Peace, Devices drop-down: select your **microphone**.
2. File > Open, or drag the preset's `config.txt` into Peace. Example: `v3/config-v3-CLEAR-PEAK.txt` or `ultimate/presets/01-clear-peak/config.txt`.
3. Peace reads the Preamp and Filter lines and shows them as sliders + graph. Check the graph: you should see the HP filters at 80 Hz, the cut at 300 Hz, and the peak at 2.5 kHz.
4. Click **Save** (see "Save our presets" below) so it appears in your preset list next time.

Note: Peace reads the EQ / Preamp lines, but it does **not** read VST Plugin lines the same way the Configuration Editor does. Your VST chain (ReaComp, OTT, LoudMax, etc.) stays in the Equalizer APO Configuration Editor — Peace controls the EQ part, the Editor controls the VST part. Do not delete the VST lines from `config.txt` in Peace; save the Peace preset as a separate file, not by overwriting the original `config.txt`.

### Way 2 — Import an AutoEq headphone preset (for headphones, not mic)

Peace has a built-in **AutoEq interface**: pick your headphone model, and Peace pulls the correction curve for it (from AutoEq, MIT, jaakkopasanen/AutoEq — 5,000+ models, see `community/SOURCES.md`). This is for **headphones only** — it corrects how you hear others, not how others hear you. Do not apply an AutoEq headphone curve to your microphone.

## Save our v3 / v4 / v5 EQ as a Peace preset

Do this once per preset, then you can switch by hotkey (see below).

### v3 Clear Peak (daily, ~+25 dB)

1. Devices: your microphone.
2. Set these values in Peace (sliders or type the gain values in the Gain Values row):
   - Pre Amplifying: **+12 dB** total — Peace has one Pre Amplifying field; set it to 12 dB, and do not add a second preamp in the filter list.
   - Filter 1: High-pass, 80 Hz
   - Filter 2: High-pass, 80 Hz (second HP, for a steeper rumble cut)
   - Filter 3: Peak, 120 Hz, +3 dB, Q 0.7 — adjust to your voice; this is the v3 low-end from `ultimate/presets/01-clear-peak/config.txt`
   - Filter 4: Peak, 300 Hz, -3 dB, Q 1.0
   - Filter 5: Peak, 1000 Hz, +4 dB, Q 1.0
   - Filter 6: Peak, 2500 Hz, +4 dB, Q 1.2
   - Filter 7: Peak, 4000 Hz, +3 dB, Q 1.2
   - Filter 8: Peak, 6500 Hz, +4 dB, Q 1.0 (de-esser region — keep it, do not boost it further)
   - Filter 9: High shelf, 10000 Hz, -3 dB, Q 0.7
   - Check the exact values in `v3/config-v3-CLEAR-PEAK.txt` / `ultimate/presets/01-clear-peak/config.txt` — if they differ from the list above, the file is correct and this guide is out of date. Trust the file.
3. Tick **Prevent clipping** (next to the peak meter). This is Peace's safety net — it lowers the preamp automatically if your boosts would clip.
4. Click **Save**, name it **`v3-clear-peak`**. Keep it in Peace's config folder, or it will not show up in the list next time.

### v4 Ultra Loud Clear (~+48 dB)

Same steps as v3, with these changes:

- Pre Amplifying: **+18 dB** total (+12 dB + +6 dB in the config — Peace has one field, so set 18 dB).
- Peak at 2500 Hz: **+7 dB** (was +4 dB in v3).
- Peak at 4000 Hz: **+6 dB** (was +3 dB in v3).
- All other filters as in v3, plus the v4 VST chain in the Editor (OTT 40%, LoudMax -21 dB / -0.5 dB). Peace does not set OTT / LoudMax — set those in the Configuration Editor from `v4/VST-CHAIN-V4-SETTINGS.txt`.
- Save as **`v4-ultra-loud-clear`**.

### v5 Maximum Loudness (~+58 dB)

Same steps as v3, with these changes:

- Pre Amplifying: **+24 dB** total (+12 dB + +12 dB in the config).
- Peak at 2500 Hz: **+8 dB**, 4000 Hz: **+7 dB**, 6500 Hz: **+5 dB**, 8000 Hz: **+4 dB** (exciter).
- Tick **Prevent clipping** — this matters most in v5, because +24 dB preamp + +8 dB EQ will clip without headroom management. If Prevent clipping keeps pulling the preamp down, that is Peace telling you v5 is too hot for your mic — switch to v4 in Peace and set the VST chain to v4 values in the Editor.
- Save as **`v5-maximum-loudness`**.
- VST chain in the Editor from `v5/VST-CHAIN-V5-SETTINGS.txt` (OTT 50%, LoudMax -24 dB / -0.3 dB). Peace does not set these.

### Community presets in Peace (01–06)

- **01 Clean Voice:** Pre Amplifying **-2 dB**, HP 90 Hz x2, Peak 300 Hz -2 dB, Peak 3500 Hz +2 dB. Save as `community-01-clean-voice`.
- **02 Dialogue Clarity:** Pre Amplifying **-3 dB**, HP 80 Hz, Peak 250 Hz -2 dB, Peak 3000 Hz +3 dB, High shelf 10000 Hz -1 dB. Save as `community-02-dialogue-clarity`.
- **03 Mic Boost +16 dB:** Pre Amplifying **+16 dB**, no filters. Save as `community-03-mic-boost-16db`. Warning: no limiter in this preset — if you use it in Peace, also set LoudMax in the Editor, or shouts will clip.

## Hotkeys to switch presets

Peace can switch presets by hotkey, from the system tray, a desktop shortcut, or automatically when a program starts or a device is selected.

1. In Peace, select a preset in the list, then **Settings > Hotkeys** (or right-click the preset > Set hotkey — the exact menu name depends on your Peace version; if you cannot find it, check Peace's Help > Hotkeys).
2. Assign:
   - `v3-clear-peak`: **Ctrl + Alt + 1**
   - `v4-ultra-loud-clear`: **Ctrl + Alt + 2**
   - `v5-maximum-loudness`: **Ctrl + Alt + 3**
   - `community-01-clean-voice`: **Ctrl + Alt + 4**
3. Test: press the hotkey, speak in Discord Mic Test, confirm the voice changes. If nothing changes, check that Peace is running in the tray and that the correct device (your mic) is selected in Peace's Devices drop-down — a hotkey switches the preset for the **selected device only**.
4. **Do not assign a hotkey that conflicts with Discord / OBS** (e.g. Ctrl+Alt+Delete, or your push-to-talk key). If Discord push-to-talk stops working after you set a Peace hotkey, change the Peace hotkey.

Alternative to hotkeys: use `SWITCH-PRESET.bat` (run as administrator, pick 4 / 11 / 12). It switches the Equalizer APO config directly, including the VST chain reference, in 10 seconds. Peace hotkeys switch the EQ part only; `SWITCH-PRESET.bat` switches the whole config. Use whichever you remember — do not use both at the same time for the same switch, or you will not know which one is active.

## Peace + VST chain — what Peace does and does not do

| | Peace | Configuration Editor |
|---|---|---|
| Preamp / EQ filters | Yes — sliders, graph, presets, hotkeys | Yes — text config |
| VST plugins (ReaComp, OTT, LoudMax, etc.) | No — do not try to set VSTs in Peace | Yes — Plugins > VST Plugin, Open panel |
| Device selection | Yes — Devices drop-down | Yes — Device line at top |
| Prevent clipping | Yes — tick it, always | No equivalent — set Preamp with headroom manually |
| AutoEq headphones | Yes — built-in AutoEq interface | No |

Rule: **EQ in Peace, VSTs in the Editor.** If you edit the same `config.txt` in both apps, the last app to save wins and will overwrite the other app's changes. Save Peace presets under their own names (`v3-clear-peak`, `v4-ultra-loud-clear`, `v5-maximum-loudness`), not by overwriting `v3/config-v3-CLEAR-PEAK.txt`.

## Troubleshooting (Peace-specific)

- **Peace changes nothing:** wrong device selected in Peace's Devices drop-down, or Equalizer APO is not ticked on that device in Configurator (Capture devices). Fix the device first, then Peace.
- **Peace preset disappears after restart:** you saved it outside Peace's config folder. Save it again, and check the save location is Peace's config folder (Peace > Settings > Configuration folder).
- **Voice is quiet in Peace but loud in the Editor:** Peace's Pre Amplifying is set lower than the config's Preamp total (e.g. Peace 0 dB, config +24 dB). Peace overwrote the config on save. Re-open the original `config.txt`, set Peace Pre Amplifying to the correct total (+12 / +18 / +24 dB), save under the preset name.
- **Clipping after saving in Peace:** you boosted EQ without lowering Preamp, and Prevent clipping was off. Tick Prevent clipping, and lower Preamp by the same amount as your biggest boost (rule from the Equalizer APO config reference: use a negative preamp at least as large as your biggest boost so filters cannot clip — in our presets the limiter handles this, but Peace's Prevent clipping is the safety net while you tune).
- **Peace says "Equalizer APO not found":** Equalizer APO was uninstalled, or Peace was installed before Equalizer APO. Reinstall Equalizer APO once (only if it is actually missing — if it is already installed, do not reinstall it; reinstall Peace instead), then restart.
