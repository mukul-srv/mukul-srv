<div align="center">

<picture><source media="(max-width: 600px)" srcset="./assets/pix/banner-m.svg?v=5" /><img src="./assets/pix/banner.svg?v=5" width="100%" alt="Mukul Srivastava. Nyxie, a wide-eyed black cat with glowing eyes, perches on a pixel-art terminal window framed by a full moon, aurora sky, and night city skyline. AI Systems, Full-Stack, Interfaces. Open to roles." /></picture>

**Final-year CS student · India (open to remote) · AI Systems, Full-Stack & Product Engineering**

[Email](mailto:msrivastavamukul@gmail.com) · [Portfolio](https://mukulsrv.dev) · [LinkedIn](https://www.linkedin.com/in/mukulsrv) · [X](https://x.com/mukulverse)

</div>

I build AI-assisted systems that hold up when the model is wrong, the network is gone, or the process crashes mid-run. My focus is deterministic guardrails, honest evaluation, and shipping complete products across web, mobile, CLI, and desktop.

Open to **full-time and internship roles** in AI engineering, full-stack, and developer tooling.

---

## Featured Projects

<table>
  <tr>
    <td width="328" valign="middle">
      <a href="https://github.com/mukul-srv/hour-zero">
        <img src="./assets/pix/art-hour-zero.svg?v=5" width="308" alt="Hour Zero: animated pixel-art hash-chained ledger feeding a release gate monitor with four merged green checks and one amber held check." />
      </a>
    </td>
    <td valign="top">
      <strong><a href="https://github.com/mukul-srv/hour-zero">Hour Zero</a></strong> &nbsp;·&nbsp; <code>Public</code> &nbsp;·&nbsp; <em>AI infrastructure · Agent reliability &amp; security automation</em><br/>
      Overnight crew that tracks vulnerability advisories across release branches, prepares exact patch PRs, gates merges on tests + SonarQube Cloud, and logs every step to a hash-chained ledger.
      <ul>
        <li><strong>Guardrails over autonomy:</strong> plain code owns diffs, exposure checks, and merges—agents only propose pins or comment.</li>
        <li><strong>Verified overnight run:</strong> 6 h 50 min replay (9 advisories, 27 release pairs); 5/5 PRs passed tests &amp; SonarQube—4 merged, 1 breaking major bump held for a human.</li>
        <li><strong>Crash recovery:</strong> hard-kill drill kept 49/49 prior entries with zero duplicate step keys; local 3B Tirion landed 12/12 pins with retry (12/16 first attempt).</li>
      </ul>
      <sub><code>TypeScript</code> · <code>Node 22</code> · <code>Omega</code> · <code>Tirion</code> · <code>SonarQube Cloud</code> · <code>Ollama</code></sub>
    </td>
  </tr>
  <tr>
    <td width="328" valign="middle">
      <a href="https://github.com/mukul-srv/VisualArc">
        <img src="./assets/pix/art-edifeye.svg?v=5" width="308" alt="Edifeye: animated pixel-art blueprint grid rising into a furnished 3D room with measurement ticks." />
      </a>
    </td>
    <td valign="top">
      <strong><a href="https://github.com/mukul-srv/VisualArc">Edifeye</a></strong> &nbsp;·&nbsp; <code>Public</code> &nbsp;·&nbsp; <em>Technical depth · CAD parsing &amp; geometry processing</em><br/>
      Reads 2D floor plans (DXF, DWG, PDF, IFC, images) and builds measurable, walkable 3D models without fabricating missing architectural data.
      <ul>
        <li><strong>Provenance-first model:</strong> every dimension is tagged <code>source_extracted</code>, <code>user_provided</code>, <code>defaulted</code>, or <code>inferred</code>.</li>
        <li><strong>Benchmarked correctness:</strong> 15/18 real test drawings built end-to-end (3 flagged unread); 0.0 mm wall-thickness error, watertight solids, stable to 100 km offset, 99 MB peak RAM at 3,328 entities.</li>
        <li><strong>Honest limits:</strong> profiled an O(W³) bottleneck (<code>_plugs</code>) and enforced upload/entity caps before public exposure.</li>
      </ul>
      <sub><code>Python</code> · <code>FastAPI</code> · <code>Three.js</code> · <code>PostgreSQL</code> · <code>DXF/DWG/PDF/IFC</code></sub>
    </td>
  </tr>
  <tr>
    <td width="328" valign="middle">
      <a href="https://github.com/mukul-srv/zubaan">
        <img src="./assets/pix/art-zubaan.svg?v=5" width="308" alt="Zubaan: animated pixel-art Sunnu radio bobbing with pulsing sound waves and a moving paper tape." />
      </a>
    </td>
    <td valign="top">
      <strong><a href="https://github.com/mukul-srv/zubaan">Zubaan</a></strong> &nbsp;·&nbsp; <code>Public</code> · <a href="https://zubaan-lovat.vercel.app"><strong>Live</strong></a> &nbsp;·&nbsp; <em>Applied AI · Voice-first offline agreements</em><br/>
      Lets workers and employers agree on jobs by talking in 14 Indian languages, confirm terms in their own voices, and keep a tamper-evident account offline.
      <ul>
        <li><strong>Grounded, on-device first:</strong> Apple Foundation Models / Gemini Nano with offline rule fallback; drops any amount, date, or name never spoken; SHA-256 + ECDSA hash chain.</li>
        <li><strong>Blind evaluation:</strong> 97.5% accuracy (0 wrong wages) on 61 labelled conversations; 73.1% on 40 unseen holdout conversations—both enforced in CI.</li>
        <li><strong>Shipped everywhere:</strong> 205 KB gzip first-load JS, 84 MB non-root read-only Docker image (~3 s healthy), Android APK + iOS builds on every CI run, 204 unit + 33 Playwright E2E/a11y tests.</li>
      </ul>
      <sub><code>TypeScript</code> · <code>React</code> · <code>Vite</code> · <code>Capacitor</code> · <code>Docker</code></sub>
    </td>
  </tr>
  <tr>
    <td width="328" valign="middle">
      <a href="https://github.com/mukul-srv/maverloom">
        <img src="./assets/pix/art-maverloom.svg?v=5" width="308" alt="Maverloom: animated pixel-art Jacquard loom weaving patterned cloth with a gliding gold shuttle." />
      </a>
    </td>
    <td valign="top">
      <strong><a href="https://github.com/mukul-srv/maverloom">Maverloom</a></strong> &nbsp;·&nbsp; <code>Public</code> · <a href="https://www.npmjs.com/package/maverloom"><strong>npm</strong></a> &nbsp;·&nbsp; <em>Developer tooling · Published agent developer tool</em><br/>
      A trainable design skill in the open <a href="https://agentskills.io">Agent Skills</a> format that takes coding agents from reference research through mockups, motion, and browser QA.
      <ul>
        <li><strong>Real distribution:</strong> published as <code>maverloom@0.4.3</code> (MIT) with <strong>1,535 downloads</strong> in the last 30 days.</li>
        <li><strong>Cross-agent standard:</strong> one 9-step pipeline with 11 specialist agent briefs, contrast/token validators, and QA scripts for Claude Code, Codex, Cursor, Gemini CLI, OpenCode, and Copilot.</li>
      </ul>
      <sub><code>JavaScript</code> · <code>Node</code> · <code>Python</code> · <code>Agent Skills</code> · <code>GSAP</code> · <code>Three.js</code></sub>
    </td>
  </tr>
  <tr>
    <td width="328" valign="middle">
      <a href="https://github.com/PiyushMalik01/North">
        <img src="./assets/pix/art-north.svg?v=5" width="308" alt="North: animated pixel-art polar night sky with aurora bands, a pulsing North Star, and a glowing skill-tree constellation over snow peaks." />
      </a>
    </td>
    <td valign="top">
      <strong><a href="https://github.com/PiyushMalik01/North">North</a></strong> &nbsp;·&nbsp; <code>Public</code> · <strong>Capstone</strong> &nbsp;·&nbsp; <em>Full-stack · Collaborative learning</em><br/>
      AI-driven skill intelligence platform for college students combining structured skill paths, server-graded coding challenges, community rooms, and a streaming AI guide (<em>Nor</em>).
      <ul>
        <li><strong>End-to-end ownership:</strong> lead engineer across multi-role access (student, teacher, admin, recruiter), Monaco code challenges run against hidden tests, direct/group chat, and admin tooling.</li>
        <li><strong>Production discipline:</strong> strict TypeScript, deny-by-default route gating, Auth.js JWT sessions, and automated CI with unit and Playwright E2E suites.</li>
      </ul>
      <sub><code>Next.js 16</code> · <code>React 19</code> · <code>TypeScript</code> · <code>Prisma 7</code> · <code>PostgreSQL</code> · <code>OpenAI SDK</code></sub>
    </td>
  </tr>
  <tr>
    <td width="328" valign="middle">
      <a href="https://github.com/mukul-srv/Nyxie-desk-pet">
        <img src="./assets/pix/art-nyxie.svg?v=5" width="308" alt="Nyxie: animated pixel-art black cat with glowing eyes sitting beside a CRT terminal with live audio bars and a notification toast." />
      </a>
    </td>
    <td valign="top">
      <strong><a href="https://github.com/mukul-srv/Nyxie-desk-pet">Nyxie</a></strong> &nbsp;·&nbsp; <code>Public</code> &nbsp;·&nbsp; <em>Systems integration · Local AI &amp; desktop automation</em><br/>
      Windows-first animated desktop companion and local voice assistant with wake-word detection, English/Hindi/Hinglish speech, notification relay, and optional ESP32 hardware.
      <ul>
        <li><strong>Tight resource &amp; privacy budget:</strong> Ollama (<code>qwen2.5:1.5b</code>) bound strictly to <code>127.0.0.1:11434</code> and unloaded 5 s after each reply to stay light on a 6 GB VRAM laptop GPU.</li>
        <li><strong>OS-level plumbing &amp; safety:</strong> sparse MSIX identity for Windows <code>UserNotificationListener</code>, Claude Code hooks, untrusted-input handling for toast text, and confirmation gates before any send, delete, purchase, or approval action.</li>
      </ul>
      <sub><code>Rust</code> · <code>Ollama</code> · <code>WinRT / MSIX</code> · <code>ESP32</code></sub>
    </td>
  </tr>
</table>

---

## Core Stack

| Area | Technologies |
| --- | --- |
| **AI & Agents** | Multi-agent orchestration, deterministic guardrails, evals & grounding checks, RAG, MCP, tool calling, on-device AI (Gemini Nano / Apple Foundation Models), Ollama, prompt engineering, NLP, computer vision |
| **Languages** | TypeScript, Python, Rust, JavaScript, C/C++, Java, SQL |
| **Frontend & Mobile** | React, Next.js, Vite, Tailwind CSS, Three.js, Capacitor (Android / iOS), GSAP |
| **Backend & Systems** | FastAPI, Node.js, Express, REST APIs, Prisma, WinRT / MSIX packaging, Docker, Linux |
| **Data & Verification** | PostgreSQL, MongoDB, Pinecone, pgvector, Vitest, pytest, Playwright, SonarQube Cloud, GitHub Actions |

---

## Current Focus & More Public Work

- **Right now:** preparing **Edifeye** for a free public beta · calibrating **Zubaan**'s voice matching on real-world speakers · interviewing for teams shipping serious AI and product software.
- **Also public:** [Cognito](https://github.com/mukul-srv/Cognito) (AI student learning platform) · [Mora](https://github.com/mukul-srv/Mora) (local-first knowledge & memory system) · [pinterest-board-downloader](https://github.com/mukul-srv/pinterest-board-downloader) (Chrome/Edge extension) · [python-tools](https://github.com/mukul-srv/python-tools)

---

<a href="mailto:msrivastavamukul@gmail.com"><picture><source media="(max-width: 600px)" srcset="./assets/pix/summon-m.svg?v=5" /><img src="./assets/pix/summon.svg?v=5" width="100%" alt="The gate is open. Got a problem worth solving? Send a message to msrivastavamukul@gmail.com." /></picture></a>

<div align="center">

[msrivastavamukul@gmail.com](mailto:msrivastavamukul@gmail.com) · [mukulsrv.dev](https://mukulsrv.dev) · [LinkedIn](https://www.linkedin.com/in/mukulsrv) · [X](https://x.com/mukulverse)

</div>
