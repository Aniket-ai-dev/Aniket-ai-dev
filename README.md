<div align="center">
 
<img src="hero.svg" alt="Aniket Chakraborty: AI/ML engineer. A silhouette stands in rippling water beneath planets." width="100%"/>
 
<br/>
 
[![Portfolio](https://img.shields.io/badge/portfolio-aniketchakrabortydev.in-3b4280?style=for-the-badge&labelColor=0b0d1a)](https://aniketchakrabortydev.in)
[![LinkedIn](https://img.shields.io/badge/linkedin-aniketchakrabortydev-3b4280?style=for-the-badge&labelColor=0b0d1a)](https://linkedin.com/in/aniketchakrabortydev)
 
</div>
 
> [!NOTE]
> **Open to internships** in AI/ML, LLM systems, Computer Vision, Edge AI and Embedded AI and FDE roles. If you work on on-device vision, or want someone who has shipped real software and real hardware, message me on LinkedIn.
 
<br/>
 
## ~/boot
 
<div align="center">
<img src="boot.svg" alt="Boot log: sensors mounted, models loaded, quantized, deployed, still learning, ready" width="100%"/>
</div>
 
I don't treat IoT and AI as separate fields. The interesting problems sit where a sensor produces data, a small model has to understand it, and the answer has to arrive in milliseconds on hardware with almost no memory. I started in IoT and full-stack work, and I've been moving steadily toward the model side: retrieval, detection, quantization, and getting all of it to run on a board that costs less than a dinner.
 
<br/>
 
## ~/whoami
 
<div align="center">
<img src="neofetch.svg" alt="neofetch-style summary of Aniket Chakraborty" width="100%"/>
</div>
 
<br/>
 
## ~/principles
 
Five habits that show up in everything I've shipped. Each one comes from a project below, not from a poster on a wall.
 
| Principle | Where it shows up |
|---|---|
| **Safety paths work offline** | Netra Sathi's speech engine falls back cache → ElevenLabs → offline Flite, and the wake word runs offline on Vosk, so a warning never waits on Wi-Fi |
| **Constrain the model, then give it a fallback** | In Project Pyros the LLM's Moon/Mars gravity predictions are held inside combustion scaling-law bounds, with a deterministic offline fallback behind them |
| **Beat a baseline before claiming a win** | Hybrid retrieval scored 90% top-1 against 73% for BM25 and 87% for dense-only. The banknote detector went from 92.5% to 95% mAP@0.5 against its own starting point |
| **Know what compression costs** | INT8 quantization cost 0.33 mAP points (95% → 94.67%) and bought a 6.5 MB model that runs on a Raspberry Pi 3B |
| **Ship against a real deadline** | A 36-hour solo hardware build, and a festival site whose traffic peak doesn't care whether you're ready |
 
<br/>
 
## ~/how-i-build
 
```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#10132a','primaryTextColor':'#e6e8ff','primaryBorderColor':'#a9b4ff','lineColor':'#7f86b8','fontFamily':'monospace'}}}%%
flowchart LR
    S["sense<br/>camera, ultrasonic, IR"] --> M["model<br/>YOLO, RAG"]
    M --> C["compress<br/>INT8, TFLite"]
    C --> D["deploy<br/>Pi, ESP32, browser"]
    D --> X["measure<br/>mAP, FPS, latency, MB"]
    X -.->|results change the question| M
```
 
<br/>
 
## ~/projects
 
<table>
<tr>
<td width="50%" valign="top">
 
<b><a href="https://projectpyros.earth">Project Pyros</a></b> · 2026<br/>
<sub>Spacecraft fire-safety RAG and simulation platform</sub>
<ul>
<li>Global Nominee, NASA Space Apps Challenge 2026</li>
<li>LangGraph RAG pipeline (FastAPI + Next.js) over 22 NASA PSI investigations, across 5 interactive 3D environments: ISS, Moon, Mars, Rover, Combustion Lab</li>
<li>Hybrid FAISS + BM25 retrieval (RRF): <b>90% top-1</b> on a 30-query benchmark, vs 73% BM25-only and 87% dense-only; <b>0.94 MRR@5</b>; 352-edge knowledge graph for multi-hop queries</li>
<li>LLM predictions for Moon/Mars gravity constrained to combustion scaling-law bounds, with a deterministic offline fallback; 37 automated tests</li>
<li>3D Navier–Stokes solvers as WebGPU compute shaders (393K cells) with a raymarched fire renderer, <b>~35 FPS</b> on an RTX 3050</li>
</ul>
<sub>FastAPI · Next.js · LangGraph · FAISS · WebGPU</sub>
 
</td>
<td width="50%" valign="top">
 
<b>Netra Sathi</b> · 2026<br/>
<sub>AI smart glasses and cane for the visually impaired</sub>
<ul>
<li>Winner, <b>Best Use of ElevenLabs</b>, Diversion 2K26 (MLH). 36-hour solo build</li>
<li>Smart glasses on a Raspberry Pi Zero 2W stream frames over a custom TCP protocol to a YOLOv5 obstacle-detection server, which speaks directional warnings</li>
<li>3-tier speech engine (cache → ElevenLabs → offline Flite) and an offline Vosk wake word, so safety alerts work without internet</li>
<li>ESP32 cane firmware fuses ultrasonic + IR sensors, polling every 200 ms, and sends UDP hazard alerts</li>
</ul>
<sub>Raspberry Pi · ESP32 · YOLOv5 · Vosk · ElevenLabs</sub>
 
</td>
</tr>
<tr>
<td width="50%" valign="top">
 
<b>Banknote denomination detection</b> · 2024 to 2026<br/>
<sub>Research, IEDC lab, IEM Kolkata</sub>
<ul>
<li>YOLOv8n transfer learning on 30K images (denominations, orientations, lighting, backgrounds): mAP@0.5 from 92.5% to <b>95%</b></li>
<li>INT8 quantization: <b>6.5 MB</b> model at 94.67% mAP@0.5, running on a Raspberry Pi 3B at <b>~8 FPS</b></li>
</ul>
<sub>YOLOv8 · TFLite · INT8 · Raspberry Pi</sub>
 
</td>
<td width="50%" valign="top">
 
<b><a href="https://pujoplanner.com">PujoPlanner</a></b> · 2025<br/>
<sub>PWA for planning visits to 105 Durga Puja pandals</sub>
<ul>
<li><b>120K+ visitors</b> and <b>78.5K registered users</b> during Puja 2025; peak of 27K visitors on Ashtami</li>
<li>Interactive map with traffic-adjusted travel times, multi-stop routing and real-time itinerary sync</li>
<li>Organic growth through Google search, zero ad spend. Not actively maintained now, and it taught me what it takes to run software people depend on</li>
</ul>
<sub>React · TypeScript · Firebase</sub>
 
</td>
</tr>
</table>
 
<!-- TODO: add repo links for Project Pyros, Netra Sathi and the banknote work once you decide which to link. -->
 
<details>
<summary><b>Architecture: Netra Sathi</b> (how the glasses, server, speech engine and cane fit together)</summary>
 
<br/>
 
```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#10132a','primaryTextColor':'#e6e8ff','primaryBorderColor':'#a9b4ff','lineColor':'#7f86b8','fontFamily':'monospace'}}}%%
flowchart LR
    subgraph G["Smart glasses · Pi Zero 2W"]
        CAM["camera frames"]
        WAKE["Vosk wake word<br/>offline"]
    end
    subgraph SV["Detection server"]
        YOLO["YOLOv5<br/>obstacle detection"] --> DIR["directional warning"]
    end
    subgraph SP["3-tier speech engine"]
        T1["cache"] --> T2["ElevenLabs"] --> T3["Flite<br/>offline"]
    end
    subgraph CANE["Cane · ESP32"]
        US["ultrasonic"] --> FUSE["sensor fusion<br/>200 ms poll"]
        IR["IR"] --> FUSE
    end
    CAM -->|custom TCP| YOLO
    DIR --> T1
    FUSE -->|UDP| ALERT["hazard alerts"]
```
 
</details>
 
<details>
<summary><b>Architecture: Project Pyros</b> (retrieval, knowledge graph, physics bounds, fallback)</summary>
 
<br/>
 
```mermaid
%%{init: {'theme':'base','themeVariables':{'primaryColor':'#10132a','primaryTextColor':'#e6e8ff','primaryBorderColor':'#a9b4ff','lineColor':'#7f86b8','fontFamily':'monospace'}}}%%
flowchart LR
    UI["Next.js UI<br/>5 interactive 3D environments<br/>WebGPU Navier–Stokes"] --> API["FastAPI"]
    API --> LG["LangGraph pipeline"]
    LG --> HY["hybrid retrieval"]
    LG --> KG["knowledge graph<br/>352 edges, multi-hop"]
    HY --> FA["FAISS dense"]
    HY --> BM["BM25"]
    FA --> RRF["RRF fusion"]
    BM --> RRF
    RRF --> LLM["LLM"]
    KG --> LLM
    LLM --> PH["scaling-law bounds<br/>combustion physics"]
    LLM -.->|offline| FB["deterministic fallback"]
```
 
</details>
 
<br/>
 
## ~/measured
 
Numbers I've actually measured, in one place.
 
<div align="center">
<img src="monitor.svg" alt="Measured results: retrieval accuracy, banknote detection mAP, real-time and scale numbers" width="100%"/>
</div>
 
A few honest footnotes. The retrieval benchmark has 30 queries, so I treat it as a regression test for my own pipeline and not as a claim about retrieval in general. The Pi numbers are one board and one model. And the next thing on the list is something I won't claim until I've run it:
 
```
$ cat TODO.md
[ ] Netra Sathi: benchmark on-device (accuracy, latency, FPS, memory)
[ ] write it up as a proper paper
```
 
<br/>
 
## ~/constellation
 
<div align="center">
<img src="constellation.svg" alt="Skill constellation: tools grouped into vision, LLM systems, core, edge and graphics, and web clusters" width="100%"/>
</div>
 
<br/>
 
## ~/hackathons
 
| Event | Result |
|---|---|
| NASA Space Apps Challenge 2026 | Global Nominee, Project Pyros |
| Diversion 2K26 (MLH) | Winner, Best Use of ElevenLabs, Netra Sathi |
| Hacktropica 2026 | Best Innovation , GhostOS|
| Hacktropica 2026 | Best Use of Eleven Labs , GhostOS |
| Hackolution 2K24 | Winner |
 
Five shown here. The full count is **8 wins**, 3 of them at MLH events, and 2× Best Use of ElevenLabs.
 
<br/>
 
## ~/log
 
```
$ git log --graph --oneline --decorate
 
* 4e1b7a9 (HEAD -> main) 2026  Global Nominee, NASA Space Apps. Project Pyros
* b92c0f3 2026  Winner, Best Use of ElevenLabs, Diversion 2K26 (MLH). Netra Sathi
* 5d8a1e6 2026  Best Innovation, Hacktropica 2026
* a07f3c4 2025  Best Hardware, Metamorph 2K25
* 31c9d2b 2025  Launched PujoPlanner: 120K+ visitors, 78.5K registered users
* e6a4b58 2025  AI/ML study-abroad program, Asian Institute of Technology, Thailand
* 9c2f7a1 2024  Winner, Hackolution 2K24
* 0b5e8d3 2024  Research Intern, IEDC lab, IEM Kolkata: IoT, TinyML, edge vision
```
 
|  |  |
|---|---|
| **Awards** | Best Scientific Mind (2023 to 2026). State-level Gold Medallist, National Cyber Olympiad |
| **Education** | MCA, Data Science, Dayananda Sagar University (expected 2028). BCA, Cloud Computing, IEM Kolkata (2023 to 2026) |
 
<br/>
 
## ~/ask-me-about
 
<details>
<summary><b>Fitting a detector on a Raspberry Pi 3B</b></summary>
 
<br/>
 
I took YOLOv8n from 92.5% to 95% mAP@0.5 with transfer learning on 30K images that varied in denomination, orientation, lighting and background, then quantized it to INT8. The result is a 6.5 MB model at 94.67% mAP@0.5 running at about 8 FPS on the Pi. The compression step cost 0.33 mAP points, which was a trade I was happy to make for a model that fits and runs on the board. Ask me what I'd try next.
 
</details>
 
<details>
<summary><b>Why hybrid retrieval, and what RRF is doing</b></summary>
 
<br/>
 
BM25 is good at exact terms and part numbers, dense retrieval is good at paraphrase, and Reciprocal Rank Fusion merges their rankings without needing the two scoring scales to be calibrated against each other. On my 30-query benchmark that moved top-1 accuracy from 73% (BM25) and 87% (dense) to 90%, with 0.94 MRR@5. I keep that benchmark as a regression test while I change the pipeline.
 
</details>
 
<details>
<summary><b>Keeping a 3D fluid solver interactive in the browser</b></summary>
 
<br/>
 
Project Pyros runs 3D Navier–Stokes solvers as WebGPU compute shaders on a 393K-cell grid, with a raymarched fire renderer on top, at about 35 FPS on an RTX 3050. Ask me about the trade-offs between grid size, frame rate and how believable the fire looks.
 
</details>
 
<details>
<summary><b>A 36-hour solo hardware build</b></summary>
 
<br/>
 
Netra Sathi went from nothing to smart glasses, an ESP32 cane, a detection server and a speech engine in a single weekend, alone. The part I wouldn't compromise on was that safety alerts keep working with no internet. Ask me how I scoped it.
 
</details>
 
<details>
<summary><b>Running a site through a festival traffic spike</b></summary>
 
<br/>
 
PujoPlanner served 120K+ visitors and 78.5K registered users during Puja 2025, with a peak of 27K visitors on Ashtami, and all of that growth came from Google search with no ad spend. Ask me about building for a peak you can't reschedule.
 
</details>
 
<br/>
 
## ~/stats
 
<div align="center">
<img src="stats.svg" alt="GitHub stats card generated from the GitHub API" width="100%"/>
</div>
 
<!-- assets/stats.svg is rebuilt by .github/workflows/update-stats.yml using scripts/gen_stats.py. No third-party stats server involved. -->
 
<br/>
 
## ~/contact
 
```
$ ssh aniket@linkedin
> LinkedIn DM is the fastest way to reach me. The portfolio has the longer write-ups.
```
 
<div align="center">
 
<br/>
 
<img src="cava.svg" alt="" width="100%"/>
 
<sub>Measure first, claim later.</sub>
 
</div>
 
