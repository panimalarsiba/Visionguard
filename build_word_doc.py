#!/usr/bin/env python3
"""Build the VisionGuard Word document from REPORT.md evidence.

Simple English. One idea per sentence. Active voice.
"""
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

OUT = "visionguard_lab_run/VisionGuard_All_26_Modules_Guide.docx"

doc = Document()
st = doc.styles["Normal"]
st.font.name = "Calibri"
st.font.size = Pt(11)

def h(text, level=1):
    p = doc.add_heading(text, level=level)
    return p

def para(text, bold_prefix=None):
    p = doc.add_paragraph()
    if bold_prefix:
        r = p.add_run(bold_prefix + " ")
        r.bold = True
    p.add_run(text)
    return p

def bullets(items):
    for it in items:
        doc.add_paragraph(it, style="List Bullet")

def numbered(items):
    for it in items:
        doc.add_paragraph(it, style="List Number")

def module(num, title, what, flow_steps, result, passed, failed):
    h(f"Module {num}: {title}", 2)
    para(what, "What it is:")
    para("Flow:", "How it works:")
    numbered(flow_steps)
    para(result, "Result in this project:")
    p = doc.add_paragraph()
    r = p.add_run("Good case: "); r.bold = True; p.add_run(passed)
    p = doc.add_paragraph()
    r = p.add_run("Bad case: "); r.bold = True; p.add_run(failed)

# ---------- Cover ----------
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run("VisionGuard Frigate Project")
r.bold = True; r.font.size = Pt(26)
t2 = doc.add_paragraph(); t2.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t2.add_run("All 26 Modules Explained Simply")
r.bold = True; r.font.size = Pt(18)
para("This document explains the whole project in simple words.")
para("It explains what each module does.")
para("It explains the flow of work in each module.")
para("It also tells the real test result for each module.")
para("We tested Frigate version 0.18.4 on a live computer system.")
para("Final result: 23 modules pass. 3 modules are partial. 0 modules are blocked.")

h("How to Use This Document", 1)
bullets([
    "Read Chapter 2 for the big flow of the whole system.",
    "Read Chapter 3 for one module at a time.",
    "Each module has five parts: what it is, how it works, result, good case, bad case.",
    "Chapter 4 lists the 8 real defects we found.",
    "Chapter 5 tells you how to run the system tomorrow.",
])

h("Chapter 1: What Is This Project?", 1)
para("Frigate is a camera program. It watches camera video. It finds people and objects. It saves important pictures and videos.")
para("VisionGuard is our layer on top of Frigate. Frigate finds things. VisionGuard decides what matters. VisionGuard sends one clear alert. VisionGuard saves proof for every alert.")
para("We ran all 26 handbook modules on a live system. We did not only read the book. We ran real tests with good cases and bad cases.")
para("The computer used Docker. Docker runs each program in its own box. Frigate ran in one box. The MQTT message broker ran in another box. MQTT is a simple way for programs to send small messages.")

h("Chapter 2: The Big Flow of the Whole System", 1)
para("All modules follow one main flow. Learn this flow first. Then each module will be easy.")
numbered([
    "A camera sends video to Frigate, all day and all night.",
    "FFmpeg reads the video. FFmpeg is the video tool inside Frigate.",
    "The motion check looks for change. If nothing moves, Frigate stops. This saves computer power.",
    "If something moves, the detector checks the frame. The detector is an AI model. It says: person, dog, car, or nothing.",
    "The tracker follows the object. It gives the object one ID number.",
    "Zones apply rules. A zone is a part of the picture. Example: the dock area. A person in the dock zone matters more.",
    "Frigate saves an event. An event is one record: who, where, when, and a photo.",
    "Frigate sends a message by MQTT. MQTT tells other programs: new event happened.",
    "VisionGuard checks the message. It filters noise. It waits 60 seconds. It does not send five alerts for one event.",
    "VisionGuard sends one alert to the guard. It also saves one audit row. An audit row is a proof record in a database.",
    "VisionGuard joins nearby cameras. Dock and fence together become one incident.",
    "The guard opens the picture. The guard confirms it is real. The guard closes the case.",
    "Every night, checks run again. Backup runs. Restore is tested. Load is measured.",
])
para("Power saving is central. The motion check is a gate. No motion means no AI work. No AI work means low cost. This idea appears in Modules 8, 9, and 24.", "Key idea:")

h("Chapter 3: All 26 Modules, One by One", 1)
para("Modules 1 to 6 teach the base. Modules 7 to 13 test detection and proof. Modules 14 to 19 test messages and alerts. Modules 20 to 25 test running, safety, load, and recovery. Module 26 sells the system to a client.")

module(1, "Video File Inspection",
    "This module checks video files before Frigate uses them. We must know the format, size, and speed of each file.",
    ["Run the ffprobe tool on the file.", "Read the codec. Codec means how the video is compressed.", "Read width, height, frames per second, and bitrate.", "Compare the result with what Frigate needs."],
    "PASS. We read three files correctly: 1280x720, 640x360, and HEVC format.",
    "A correct file gives full information.",
    "A missing file fails with error 1. A text file also fails. The tool rejects bad files clearly.")

module(2, "Capability Map",
    "This module finds what Frigate can do. We list all plugins and communication parts.",
    ["Search the Frigate source code.", "List detector plugins and communication modules.", "Check the license file.", "Write down every path and line number."],
    "PASS. We found 15 plugin entries and 14 detector backends. The license is MIT.",
    "Every claim has a file path that proves it.",
    "One handbook claim was wrong. The version number is not in pyproject.toml. It is in the Makefile. We recorded this defect.")

module(3, "Requirement Matrix",
    "This module turns client needs into a testable list. Each need gets a row. Each row needs proof in the code.",
    ["Write the client need.", "Search the code for proof.", "Mark the row: native, proposal, or missing.", "Keep the row only if proof exists."],
    "PARTIAL. Most rows are proven. One row, dock_loitering, has no code proof. We marked it as a proposal. This is correct behavior, but the module is not fully complete.",
    "Required zones and recording times exist in the code.",
    "The loitering row has zero proof. It stays a proposal until someone builds it.")

module(4, "Worker Map",
    "Frigate runs many small workers. Each worker does one job at startup. This module maps every worker.",
    ["Find all start functions in the code.", "List what each worker starts.", "Check shared memory, messages, and database jobs."],
    "PASS with one count difference. We found 14 workers. The handbook says 12. The handbook count is wrong.",
    "All 14 workers are listed with their jobs.",
    "The handbook number 12 fails against the real code.")

module(5, "Orientation Pass",
    "This module checks the main entry point and the web interface security headers.",
    ["Find the main program class.", "Read the web push files.", "Read the security headers on port 8971."],
    "PASS. The main class exists. Web push files exist. Security headers are present.",
    "The login page loads with correct security headers.",
    "No bad case. This module only reads and confirms.")

module(6, "Lifecycle Check with ps",
    "This module proves the system is really running. The ps command lists live processes.",
    ["Run ps inside the Frigate container.", "Find the main process, go2rtc, nginx, and camera workers.", "Match each process to a startup worker from Module 4."],
    "PASS. All processes are live and matched to workers.",
    "Every worker from Module 4 has a live process.",
    "If a process is missing, the mapping fails. In our test, nothing was missing.")

module(7, "Synthetic RTSP Ingest",
    "Real cameras speak RTSP. We had no real camera. So we made a fake camera stream with FFmpeg.",
    ["Create a fake stream source in go2rtc.", "Start FFmpeg as the producer.", "Check the stream list at the go2rtc API.", "Check frames per second in Frigate stats."],
    "PASS. The stream appears in the list. Detection runs at 15 to 30 frames per second.",
    "A fake camera becomes a real Frigate camera.",
    "First try failed: FFmpeg was not in the PATH, and the output mark was wrong. We fixed both and documented them.")

module(8, "Motion Matrix",
    "This module tests the motion gate. The gate decides when the AI detector runs. Tuning this gate saves power.",
    ["Set motion threshold 30. Run 60 seconds. Count events.", "Set threshold 3. Run again. Count events.", "Mask half the picture. Run again.", "Test lightning flashes and a hand wave."],
    "PASS on the second run. Threshold 3 gave 8 times more detector load. Lightning gave zero false person events. The wave clip gave zero false person events.",
    "Threshold 30: 8 events, low load. The correct setting is found by test.",
    "The mask setting must be a dictionary in version 0.18.4. The handbook shows a list. The list fails. We recorded this defect.")

module(9, "Detector Truth",
    "This module asks: does the detector tell the truth? A dog must not become a person. An empty room must stay empty.",
    ["Run a person clip. Check for person events.", "Run a dog clip on a clean background. Check the label and score.", "Run an empty clip. Check for zero person events.", "Raise detect fps from 5 to 10. Measure cost."],
    "PASS on the second run. The dog was detected as dog with score 0.695. Empty clip gave zero person events. Higher fps doubled the cost.",
    "Dog is dog. Person is person. Empty is empty.",
    "First run failed for all clips. Root cause: the motion detector was still calibrating. While calibrating, no detection runs. A big moving subject blocks calibration. Fix: static background, subject below 5 percent of the frame.")

module(10, "Event Lifecycle",
    "This module follows one event from birth to death. The API record and the database record must match exactly.",
    ["Create a person event.", "Read the event from the API.", "Read the same event from the SQLite database.", "Compare id, label, camera, times, zones, photo flags."],
    "PASS. API and database agree on every field.",
    "One event, one truth, in two places.",
    "We could not test a stationary person for 2 minutes or two people switching IDs. We had no actors. Those cases stay untested.")

module(11, "Zone Experiment",
    "Zones are areas in the picture. Only events inside a zone count. This saves guards from useless alerts.",
    ["Draw a 4-point zone named dock_person.", "Draw a second zone named fence_line.", "Run a person through both zones.", "Check which zones appear in the event."],
    "PASS. The dock zone created a snapshot. The fence zone created no snapshot.",
    "Zone in: snapshot saves. Zone out: nothing saves.",
    "A 2-point zone looks valid but never matches. A zone needs at least 4 points. The handbook example misleads here.")

module(12, "Evidence Assembly and Retention Delete",
    "This module proves evidence exists and old evidence is deleted on time.",
    ["Find recordings and clips on disk.", "Export one clip by API. Save its hash.", "Set retention to 0 days. Restart.", "Count files before and after."],
    "PASS on the second run. Files dropped from 52 to 42 in 45 seconds. Size dropped from 97 MB to 39 MB. We restored 2 days after the test.",
    "Expired recordings are deleted automatically.",
    "First run: cleanup did not finish inside 60 seconds. A longer, honest test proved deletion works.")

module(13, "Schema Drill",
    "This module checks the database design. Tables, fields, and counts must be correct.",
    ["List all tables.", "Count events per camera and per label.", "List the model classes in code."],
    "PASS. 13 tables exist. Group counts match the API. One handbook error: the database path is /config/frigate.db, not the handbook path.",
    "Database truth matches API truth.",
    "Anyone following the handbook path finds no database. The real path must be used.")

module(14, "API Verification",
    "This module tests the web doors of Frigate. Port 8971 is the public door with login. Port 5000 is the internal door.",
    ["Call port 8971 with no token. Expect rejection.", "Call with a bad token. Expect rejection.", "Log in. Call again. Expect success.", "Call port 5000 from inside only."],
    "PASS. No token: 401. Bad token: 401. Good login: 200 in 7.6 ms. Export returns 202.",
    "Only logged-in users enter the public door.",
    "A bad token is always rejected. Security holds.")

module(15, "MQTT Drill and Security Fix",
    "MQTT carries event messages between programs. This module captures messages, plans rules, then locks the broker.",
    ["Subscribe to frigate/events.", "Capture one full event message.", "Check the online message on frigate/available.", "Turn on password and ACL. Retest anonymous access."],
    "PASS on the second run. Password and ACL are on. Anonymous publish and subscribe are refused. Authorized publish works.",
    "Strangers are refused. Frigate itself works normally.",
    "First run: anyone could publish. That is a security hole. We fixed it and proved the fix.")

module(16, "Feature Trace",
    "This module traces one feature from screen to server. Example: the Review page.",
    ["Find the ReviewCard component in the web code.", "Follow its API call.", "Confirm the matching server route."],
    "PASS. Screen, API call, and server route all match.",
    "The full chain exists with real paths.",
    "The handbook path views/review.tsx does not exist. The real path is different. We recorded the defect.")

module(17, "Notification Pipeline",
    "This module turns events into alerts for humans. Rules filter noise. A 60-second cooldown stops repeats. Every alert writes an audit row.",
    ["Send 5 copies of one event.", "Apply camera, label, and night rules.", "Apply the 60-second cooldown.", "Count audit rows in the database.", "Add liveness: a dead camera must also alert."],
    "PARTIAL. Dedup works: 5 copies became 1 alert and 1 audit row. Liveness works: offline events and dead-camera stats alert correctly. Browser push to a real phone was not tested. No browser subscription exists in this lab.",
    "One event, one alert, one proof row. Dead cameras also alert.",
    "Bad input breaks the prototype. A text time value crashes it and locks the database. This defect is recorded. Fix is future work.")

module(18, "Extension Survey",
    "This module reads the contracts for future extensions. New detectors and AI features must follow the same rules.",
    ["Read the detector base contract.", "List generative AI plugins.", "Read integration documents."],
    "PASS. The contract is clear. All plugin names are verified.",
    "A new developer can build an extension from the contract alone.",
    "No bad case. This is a reading module.")

module(19, "Correlation Slice",
    "One person walks past two cameras. Guards should get one incident, not two. This module joins events by label, time, and camera neighbors.",
    ["Send a dock event at time 100.", "Send a fence event at time 110 with the same label.", "Join them into one incident with both evidence ids.", "Validate the incident format.", "Add a plain summary line."],
    "PARTIAL. Joining works. Both test files pass the format check. Rule-made summaries work. A real AI model summary was not tested. No model exists on this machine.",
    "Two cameras, one incident, full proof chain.",
    "Events 40 seconds apart or on wrong cameras stay separate. Correct behavior, still recorded as the negative case.")

module(20, "Complete Bring-Up",
    "This module starts everything from zero, like a new client site.",
    ["Start Docker containers.", "Wait for health.", "Log in. Check cameras detect.", "Check MQTT, database, UI, and restream."],
    "PASS. The full stack comes up healthy. Two cameras detect. All services work.",
    "One command brings the whole system alive.",
    "An invalid config value puts Frigate into safe mode. Cameras show empty. The error is clear. Fix the value, restart, recover.")

module(21, "Verifier Number 4",
    "A verifier is an automatic judge. It runs a test and prints passed or failed. No human opinion allowed.",
    ["Trigger a person in the dock zone.", "Run the verifier script.", "Check API and database agree.", "Check the empty camera gives zero person events."],
    "PASS. The verifier prints passed: true. API and database agree. The empty camera gives zero.",
    "The machine judges itself. Humans only read the verdict.",
    "If the person never enters the zone, the verifier correctly fails. The negative case protects against false green lights.")

module(22, "Ops Dashboard",
    "This module proves an operations person can see system health and audit proof.",
    ["Read the stats JSON.", "Call the metrics endpoint.", "Insert one audit row. Read it back by its correlation id."],
    "PASS. Stats are complete. Metrics return 200. The audit row reads back exactly.",
    "Health and proof are both visible on demand.",
    "No bad case. The dashboard only reads.")

module(23, "Security Drill",
    "This module attacks the system like a stranger. Then we fix every hole and attack again.",
    ["Call 8971 with no login, bad login, good login.", "Try port 5000 from the host. It must fail.", "Try anonymous MQTT. It must fail after the fix.", "Check restream ports bind to localhost only."],
    "PASS on the second run. Login doors hold. Internal port stays closed. Anonymous MQTT is refused. Restream ports listen on 127.0.0.1 only.",
    "Every door is locked except the logged-in front door.",
    "First run failed twice: MQTT was open to anyone, and restream ports faced all networks. Both holes are fixed and retested.")

module(24, "Load Curve",
    "This module measures cost. More cameras and more fps cost more CPU. We must find the limit before the client buys hardware.",
    ["Run 2 cameras at 5 fps. Measure CPU.", "Run 1 camera at 10 fps. Measure CPU.", "Run 5 cameras live. Measure detector CPU and inference time."],
    "PASS on the second run. The detector process used 215 percent CPU with 5 cameras. Inference took 18.38 ms. The detector is the bottleneck.",
    "Load grows in a straight line with active cameras. We can predict cost.",
    "No clear knee point was found. The host is small and shared. The curve is noisy. A client box must be measured at pilot time.")

module(25, "Disaster Recovery",
    "This module destroys the system on purpose. Then it proves recovery from backup.",
    ["Back up the config.", "Destroy the config volume.", "Restore from backup.", "Log in. Check events and cameras."],
    "PASS with one serious finding. Login returns 200. Events return 200. Cameras return. 239 recordings survive.",
    "A destroyed system returns from backup in minutes.",
    "Killing a capture process with kill -9 was not restarted by the watchdog within 120 seconds. Stats stayed stale. Only a container restart recovered it. This is Finding 1.")

module(26, "Dry-Run the Deal",
    "This is a business role-play. One person plays the client. The team sells the system. Every sales claim must trace to a module or a test.",
    ["Play the warehouse client.", "Ask 10 discovery questions in order.", "Build the 6-part proposal pack.", "Give both pitches: business owner and solution architect.", "Close with the UAT plan."],
    "PASS as a dry run. The full pack exists: discovery, proposal, delivery gates, security annex, claim trace, UAT plan, training, SLA, pitches, answers, and debrief.",
    "Every kept claim has evidence. Every unproven claim is marked proposal or cut.",
    "Browser push, AI summaries, the 8-camera hardware tier, and response time cannot be backed today. They are homework, not sales claims. A real client never signed. A real pilot is still needed.")

h("Chapter 4: Eight Real Defects We Found", 1)
numbered([
    "Watchdog gap: a killed capture process does not restart within 120 seconds. Stats lie while the camera is dead. Recovery needs a container restart.",
    "MQTT was open in run 1: anyone could publish and subscribe. Fixed in run 2 with password and ACL. Retested and proven.",
    "Restream ports faced all networks in run 1: 8554 and 8555 were public. Fixed to localhost only.",
    "Handbook config shapes differ from version 0.18.4: mask is a dictionary, zones need 4 points.",
    "Handbook text errors: version file location, worker count 12 versus real 14, database path, review UI path.",
    "Calibration gate: while the motion detector calibrates, no detection runs. A large moving subject blocks calibration forever. Static background plus subject under 5 percent of frame fixes it.",
    "Security was client-side only in run 1. Server-side auth and localhost binding fixed it in run 2.",
    "Lab 17 prototype crash: a text time value stops the run and locks the database. Input checks are missing. Recorded, not fixed.",
])

h("Chapter 5: How to Run It Tomorrow", 1)
para("Start the system:")
doc.add_paragraph("cd ~/frigate && docker compose up -d", style="List Bullet")
para("Wait 30 seconds. Then open http://localhost:8971 in your browser and log in as admin.")
para("Read the full report:")
doc.add_paragraph("visionguard_lab_run/REPORT.md", style="List Bullet")
para("Or read it on GitHub: https://github.com/panimalarsiba/LearningAi")
para("Stop the system later:")
doc.add_paragraph("cd ~/frigate && docker compose down", style="List Bullet")

h("Chapter 6: Honest Limits", 1)
bullets([
    "No real camera and no actors were used. All tests used replayed video clips.",
    "No real browser push was tested (Module 17).",
    "No AI model summary was tested (Module 19). Summaries are rule-made text.",
    "No real client signed the Module 26 deal. The dry run is solo rehearsal.",
    "Hardware numbers come from a small shared host: 6 GB RAM, CPU detector.",
    "The load curve knee was not found. Measure the real client box at pilot.",
])

h("Final Words", 1)
para("Good data produces good AI. Attempt first. Verify everything.")
para("Frigate finds. VisionGuard decides. Evidence proves.")

doc.save(OUT)
print("saved", OUT)
