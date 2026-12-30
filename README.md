<div align="center">

<!-- Header Wave -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:312e81,100:6c63ff&height=170&section=header&text=Fata%20Fatikhul%20Karim&fontSize=42&fontColor=ffffff&animation=fadeIn&fontAlignY=38&desc=Systems%20%7C%20Application%20Security%20%7C%20Backend%20Automation&descAlignY=63&descSize=16" width="100%" alt="Fata Fatikhul Karim Banner" />

<!-- Dynamic Typing Subtitle -->
<a href="https://fatakarim.github.io">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=17&duration=3000&pause=1000&color=A5B4FC&center=true&vCenter=true&width=640&lines=Systems+%26+ARM64+Runtime+Engineer+(C+%2F+Assembly);Application+Security+%26+OWASP+Researcher+(%40zeonmaltius);Kreator+vroot+%E2%80%94+Rootless+ARM64+OCI+Container+Engine;Backend+%26+Protocol+Automation+(Python+3+%2F+Node.js)" alt="Typing SVG" />
</a>

<br />

<!-- Action Badges -->
<p>
  <a href="https://fatakarim.github.io"><img src="https://img.shields.io/badge/PORTFOLIO-fatakarim.github.io-6C63FF?style=for-the-badge&logo=vercel&logoColor=white" alt="Portfolio" /></a>
  <a href="https://github.com/fatakarim/vroot"><img src="https://img.shields.io/badge/FLAGSHIP-vroot_v4.4.0-0EA5E9?style=for-the-badge&logo=linux&logoColor=white" alt="vroot v4.4.0" /></a>
  <a href="https://fatakarim.github.io/Fata-Fatikhul-Karim-Resume.pdf"><img src="https://img.shields.io/badge/CV_/_RESUME-PDF-10B981?style=for-the-badge&logo=adobeacrobatreader&logoColor=white" alt="Resume PDF" /></a>
  <a href="https://www.linkedin.com/in/fata-fatikhul-karim"><img src="https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://hackerone.com/zeonmaltius"><img src="https://img.shields.io/badge/HackerOne-@zeonmaltius-494649?style=for-the-badge&logo=hackerone&logoColor=white" alt="HackerOne" /></a>
</p>

<!-- Profile Views -->
<img src="https://komarev.com/ghpvc/?username=fatakarim&label=PROFILE%20VIEWS&color=6C63FF&style=flat-square" alt="Profile Views" />

</div>

---

### 👋 Halo, aku Fata!

Aku mahasiswa **Universitas Jenderal Soedirman (UNSOED)** *(target lulus 2027)* asal Purbalingga yang suka ngulik **Linux internals & ARM64 runtime** di **C + Assembly**, bikin **security & OCI tooling** di **Python 3 / Node.js**, serta melakukan **audit keamanan aplikasi web (OWASP Top 10)** secara bertanggung jawab.

```yml
nama      : Fata Fatikhul Karim
fokus     : Systems Programming, AppSec (OWASP), Backend & Protocol Tooling
proyek    : vroot v4.4.0 — Rootless ARM64 Linux OCI Container Engine
riset     : HackerOne @zeonmaltius (8 temuan: 2 High, 4 Medium, 1 Low, 1 Info)
lokasi    : Purbalingga, Indonesia
```

---

### 🚀 Sorotan Utama — [`vroot` v4.4.0](https://github.com/fatakarim/vroot)

> **100% Non-Root ARM64 Linux OCI Container Engine** — *bukan VM, bukan QEMU, bukan PRoot `ptrace`.*  
> Menjalankan image OCI (`alpine`, `debian`, `ubuntu`, `nginx`, `postgres`, `redis`, `node`) langsung di Android/Termux tanpa root atau di Linux unprivileged.

[![CI](https://github.com/fatakarim/vroot/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/vroot/actions)
![Release](https://img.shields.io/badge/release-v4.4.0-0EA5E9?style=flat-square)
![Arch](https://img.shields.io/badge/arch-ARM64_(aarch64)-6C63FF?style=flat-square)
![License](https://img.shields.io/badge/license-MPL--2.0-10B981?style=flat-square)

- **Zero-SIGSYS Binary Rewriter:** Patch instruksi `svc #0` saat *load-time* ke branch island ARM64 (`--no-rewrite` tetap tersedia untuk mode pure `SIGSYS`).
- **Sandbox & Isolasi (`--sandbox`):** `SECCOMP_RET_USER_NOTIF` di kernel `5.9+` dan fallback otomatis `SECCOMP_RET_TRACE + PTRACE_SEIZE` di `4.14–5.8`.
- **Eksperimental Lanjutan:** `Mini-CRIU v7` (HMAC-SHA256 `.vckpt`, multithread `vtid`, multi-process `MTREE`, `savepoint`/`rewind`), `vwake` TCP-hold `--idle-freeze`, dan zero-libc Compute-Only Vulkan ICD (`--gpu`).
- **Teruji & Terverifikasi:** **`vk=130`** syscall tervirtualisasi · **`6/6`** Fortress Gates · **`343+`** tes keamanan & regresi · **`152k`** iterasi fuzz ASan+UBSan · **4/4 SLSA v1** provenance attestations.

<details>
<summary><b>🎬 Lihat demo live <code>vroot</code> di Android non-root</b></summary>
<br />
<p align="center">
  <img src="https://raw.githubusercontent.com/fatakarim/vroot/main/docs/assets/demo.gif" alt="Demo vroot menjalankan nginx:alpine di Android non-root" width="680" />
  <br />
  <sub><em>Capture asli di Android 16 Termux (ARM64): <code>vrun doctor</code>, sandboxed <code>nginx:alpine</code> (HTTP 200), <code>vrun top</code>, dan <code>--sandbox</code> memblokir <code>/proc/self/mem</code>.</em></sub>
</p>
</details>

---

### 🛠️ Proyek Pilihan Lainnya

| Proyek | Kategori | Stack | Ringkasan | Status |
| :--- | :--- | :--- | :--- | :---: |
| [**Fata Recon & AppSec Suite v3.0**](https://github.com/fatakarim/fata-termux-toolkit) | `AppSec CLI` | `Python 3` · `OSINT` · `OWASP` | Audit HTTP security headers, CORS/cookie, enumerasi subdomain pasif (`OTX`, `HackerTarget`, `crt.sh`), probing batas numerik API, & GitHub Action siap pakai. | [![CI](https://github.com/fatakarim/fata-termux-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/fata-termux-toolkit/actions) |
| [**MCP Device & Browser Bridge**](https://github.com/fatakarim/android-browser-mcp) | `Protocol Tooling` | `Node.js` · `MCP` · `ADB` · `CDP` | Server MCP JSON-RPC 2.0 (`stdio`) dengan **44 tools** (21 ADB + 23 CDP) untuk otomasi Android fisik & Chromium headless dengan validasi input ketat (`execFile`). | [![CI](https://github.com/fatakarim/android-browser-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/android-browser-mcp/actions) |
| [**JARVIS WhatsApp AI**](https://github.com/fatakarim/jarvis-whatsapp-ai) | `AI Prototype` | `Node.js` · `Gemini 2.5` · `Baileys` | Asisten triage pesan WhatsApp 1:1 berbasis event dengan filter grup/broadcast teruji (`0` panggilan LLM untuk trafik grup) & isolasi `.env`. | [![CI](https://github.com/fatakarim/jarvis-whatsapp-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/jarvis-whatsapp-ai/actions) |
| [**Portfolio & DNS Analyzer**](https://github.com/fatakarim/fatakarim.github.io) | `Web / AppSec` | `HTML5` · `CSS3` · `JavaScript` | Kumpulan studi kasus rekayasa, writeup RCA keamanan, `security.txt` (RFC 9116), & analyzer DNS SPF/DMARC/CAA client-side via Cloudflare DoH. | [![Live](https://img.shields.io/badge/live-online-10B981?style=flat-square)](https://fatakarim.github.io) |

---

### 🧰 Tech Stack & Tooling

<div align="center">

<a href="https://skillicons.dev">
  <img src="https://skillicons.dev/icons?i=c,py,js,nodejs,express,bash,linux,docker,git,github,githubactions,html,css&theme=dark" alt="Tech Stack Icons" />
</a>

<br /><br />

![ARM64 ASM](https://img.shields.io/badge/ARM64_Assembly-0F172A?style=flat-square&logo=arm&logoColor=0EA5E9)
![Seccomp](https://img.shields.io/badge/Linux_Seccomp_%26_ELF-0F172A?style=flat-square&logo=linux&logoColor=FCC624)
![Vulkan](https://img.shields.io/badge/Vulkan_Compute_ICD-0F172A?style=flat-square&logo=vulkan&logoColor=AC162C)
![OWASP](https://img.shields.io/badge/OWASP_Top_10-0F172A?style=flat-square&logo=owasp&logoColor=white)
![Burp Suite](https://img.shields.io/badge/Burp_Suite-0F172A?style=flat-square&logo=burpsuite&logoColor=FF6633)
![MCP](https://img.shields.io/badge/MCP_JSON--RPC_2.0-0F172A?style=flat-square&logo=json&logoColor=A5B4FC)
![ADB & CDP](https://img.shields.io/badge/ADB_%2F_CDP-0F172A?style=flat-square&logo=android&logoColor=3DDC84)

</div>

<details>
<summary><b>📋 Detail kompetensi teknis (5 pilar terverifikasi)</b></summary>
<br />

1. **Systems Programming & Linux Internals (`C` / `ARM64`):** Userspace ELF loader (`4K`/`16K`/`64K` pages), ARM64 `svc #0` binary rewriting & trampoline ABI, `seccomp_unotify` / `ADDFD` / cBPF VM, userspace OverlayFS & checkpoint/restore, freestanding `-nostdlib` shared libs, `DMA-BUF` (`SCM_RIGHTS`) & Khronos Vulkan Compute ICD, fuzzing ASan/UBSan.
2. **Web Application Security (OWASP Top 10):** Broken Access Control (IDOR), validasi batas numerik & business logic, audit HTTP security headers (`CSP`, `HSTS`, `XFO`), CORS & atribut cookie, DNS/OSINT pasif (`SPF`, `DMARC`, `CAA`), `Burp Suite`, `Nuclei`, `Subfinder`.
3. **Python 3 (OCI Runtime & Security CLI):** Client OCI/registry tanpa dependensi eksternal (verifikasi layer SHA-256, Basic/Bearer auth), daemon Docker Engine API, probing HTTP/SSL (`urllib`, `ssl`, `socket`), concurrency multi-thread, dan `unittest`.
4. **Node.js & JavaScript (Backend & Protocol Servers):** Server JSON-RPC 2.0 `stdio`, Express.js REST API, eksekusi subprocess terparameterisasi (`execFile`), validasi skema server-side (`Zod`), dan automated testing (`node:test`, `Jest`).
5. **Automation Protocols & CI/CD:** Model Context Protocol (`MCP`), Android Debug Bridge (`ADB` & XML Accessibility Tree), Chrome DevTools Protocol (`CDP`), GitHub Actions CI/Release (Android NDK API 26, `-static-pie` musl, matriks QEMU multi-kernel, SLSA provenance), Linux CLI, dan `Git`.

</details>

---

### 📊 Statistik GitHub

<div align="center">
  <img height="165" src="https://github-profile-summary-cards.vercel.app/api/cards/stats?username=fatakarim&theme=github_dark" alt="GitHub Stats" />
  <img height="165" src="https://github-profile-summary-cards.vercel.app/api/cards/repos-per-language?username=fatakarim&theme=github_dark" alt="Bahasa Pemrograman Terbanyak" />
  <br />
  <img height="165" src="https://streak-stats.demolab.com?user=fatakarim&background=0D1117&border=30363D&stroke=30363D&ring=6C63FF&fire=0EA5E9&currStreakNum=C9D1D9&sideNums=C9D1D9&currStreakLabel=A5B4FC&sideLabels=A5B4FC&dates=8B949E" alt="GitHub Streak" />
</div>

---

### 📬 Yuk Terhubung!

<div align="center">

Terbuka untuk diskusi seputar **systems engineering**, **keamanan aplikasi**, **tooling open-source**, atau peluang kolaborasi/magang.

<br />

<a href="https://www.linkedin.com/in/fata-fatikhul-karim"><img src="https://img.shields.io/badge/LinkedIn-Fata_Fatikhul_Karim-0A66C2?style=flat-square&logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
<a href="https://fatakarim.github.io"><img src="https://img.shields.io/badge/Portfolio-fatakarim.github.io-6C63FF?style=flat-square&logo=googlechrome&logoColor=white" alt="Portfolio" /></a>
<a href="https://hackerone.com/zeonmaltius"><img src="https://img.shields.io/badge/HackerOne-@zeonmaltius-494649?style=flat-square&logo=hackerone&logoColor=white" alt="HackerOne" /></a>
<a href="mailto:fatafatikhul@gmail.com"><img src="https://img.shields.io/badge/Email-fatafatikhul%40gmail.com-EA4335?style=flat-square&logo=gmail&logoColor=white" alt="Email" /></a>

<!-- Footer Wave -->
<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0f172a,50:312e81,100:6c63ff&height=90&section=footer" width="100%" alt="Footer Wave" />

</div>
