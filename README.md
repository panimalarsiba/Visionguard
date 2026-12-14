# Visionguard

VisionGuard on Frigate: all 26 handbook modules run and tested on a live system.

Result: 23 PASS, 3 PARTIAL (03, 17, 19), 0 BLOCKED. Frigate 0.18.4.

## Contents

- `REPORT.md` — full result per module, with 8 defects found.
- `VisionGuard_All_26_Modules_Guide.docx` — plain-words guide: each module, how it works, the flow.
- `evidence/lab01` … `evidence/lab26` — test proof for each module (Module 26 = solo dry-run deal pack).
- `prototypes/` — verifier (`verifier_04_detection.py`), notification pipeline (`lab17_notify.py`), correlation (`lab19_correlate.py`).
- `build_word_doc.py` — script that builds the Word guide.
- `cast/Visionguard.cast` — terminal recording (asciinema).
- `handbook/` — `ARIVIEN_VISIONGUARD_Frigate_Engineering_Handbook_glm (5).pdf`.

## Run it

```bash
cd ~/frigate && docker compose up -d
```

Wait 30 seconds. Open http://localhost:8971 and log in as `admin`.

## Not in git

- `tool/` ffmpeg archives (247 MB) and the upstream Frigate `src/` checkout (75 MB): GitHub blocks files over 100 MB.
  Get Frigate from https://github.com/blakeblackshear/frigate at commit 5cbfe3b.
- Live config with passwords is never committed.

## Flow in one line

Camera → motion gate → AI detector → zones → event → MQTT → one alert (VisionGuard) → incident → guard confirms.
