<div align="center">
 
<img src="assets/hero.svg" alt="Aniket Chakraborty: AI/ML engineer. A silhouette stands in rippling water beneath planets." width="100%"/>
 
<br/>
 
[![Portfolio](https://img.shields.io/badge/portfolio-aniketchakrabortydev.in-3b4280?style=for-the-badge&labelColor=0b0d1a)](https://aniketchakrabortydev.in)
[![LinkedIn](https://img.shields.io/badge/linkedin-aniketchakrabortydev-3b4280?style=for-the-badge&labelColor=0b0d1a)](https://linkedin.com/in/aniketchakrabortydev)
 
</div>
 
> [!NOTE]
> **Open to internships** in AI/ML, LLM systems, Computer Vision, Edge AI and Embedded AI. If you work on on-device vision, or want someone who has shipped real software and real hardware, message me on LinkedIn.
 
<br/>
 
## ~/whoami
 
<div align="center">
<img src="assets/neofetch.svg" alt="neofetch-style summary of Aniket Chakraborty" width="100%"/>
</div>
 
```python
# about.py
class Aniket:
    building      = ["RAG systems", "on-device vision", "things that run on a Raspberry Pi"]
    shipped       = "a platform with 120K+ visitors, smart glasses in 36 hours, a quantized detector on a Pi 3B"
    studying      = "MCA, Data Science (Dayananda Sagar University)"
    honest_note   = "I publish numbers only after I've measured them."
    looking_for   = "an AI/ML internship with real production exposure"
```
 
I don't treat IoT and AI as separate fields. The interesting problems sit where a sensor produces data, a small model has to understand it, and the answer has to arrive in milliseconds on hardware with almost no memory.
 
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
 
<br/>
 
## ~/measured
 
Numbers I've actually measured, in one place.
 
<div align="center">
<img src="assets/monitor.svg" alt="Measured results: retrieval accuracy, banknote detection mAP, real-time and scale numbers" width="100%"/>
</div>
 
Next on the list, because I won't claim it until I've run it:
 
```
$ cat TODO.md
[ ] Netra Sathi: benchmark on-device (accuracy, latency, FPS, memory)
[ ] write it up as a proper paper
```
 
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
| **Hackathons** | 8× winner, 3 of them at MLH events. 2× Best Use of ElevenLabs |
| **Awards** | Best Scientific Mind (2023 to 2026). State-level Gold Medallist, National Cyber Olympiad |
| **Education** | MCA, Data Science, Dayananda Sagar University (expected 2028). BCA, Cloud Computing, IEM Kolkata (2023 to 2026) |
 
<br/>
 
## ~/stack
 
```
$ pacman -Qe | grep -E "ml|edge|web"
 
ml/ai        pytorch  tensorflow  tflite  opencv  mediapipe  yolov5  yolov8
             int8-quantization  langgraph  faiss  rag  evals
engineering  python  typescript  c++  fastapi  nextjs  react  asyncio
             mongodb  firebase
edge         raspberry-pi  esp32  webgpu  webgl2  threejs
```
 
<br/>
 
## ~/activity
 
<div align="center">
 
<img height="165" src="https://github-readme-stats.vercel.app/api?username=Aniket-ai-dev&show_icons=true&hide_border=true&bg_color=0b0d1a&title_color=a9b4ff&icon_color=8fd1a0&text_color=cbd5e1" alt="GitHub stats"/>
<img height="165" src="https://github-readme-stats.vercel.app/api/top-langs/?username=Aniket-ai-dev&layout=compact&hide_border=true&bg_color=0b0d1a&title_color=a9b4ff&text_color=cbd5e1" alt="Top languages"/>
 
<br/><br/>
 
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/Aniket-ai-dev/Aniket-ai-dev/output/github-snake-dark.svg"/>
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/Aniket-ai-dev/Aniket-ai-dev/output/github-snake.svg"/>
  <img alt="Contribution snake" src="https://raw.githubusercontent.com/Aniket-ai-dev/Aniket-ai-dev/output/github-snake.svg"/>
</picture>
 
<br/><br/>
 
<img src="assets/cava.svg" alt="" width="100%"/>
 
<sub>Measure first, claim later.</sub>
 
</div>
 
