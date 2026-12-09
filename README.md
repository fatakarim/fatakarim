<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=6C63FF&height=120&section=header&text=Fata%20Fatikhul%20Karim&fontSize=38&fontColor=ffffff&animation=fadeIn&fontAlignY=35&desc=Systems%2C%20Application%20Security%20%26%20Backend%20Engineer%20(C%20%2F%20ARM64%20%2F%20Python%203%20%2F%20Node.js)&descAlignY=60&descSize=14" width="100%" />

[![Portfolio Website](https://img.shields.io/badge/🌐_PORTFOLIO-fatakarim.github.io-6C63FF?style=for-the-badge)](https://fatakarim.github.io)
[![vroot v4.0.2](https://img.shields.io/badge/🚀_FLAGSHIP-vroot_v4.0.2-0EA5E9?style=for-the-badge)](https://github.com/fatakarim/vroot)
[![Download Resume](https://img.shields.io/badge/📄_ATS_RESUME-DIRECT_PDF-10B981?style=for-the-badge)](https://fatakarim.github.io/Fata-Fatikhul-Karim-Resume.pdf)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Fata_Fatikhul_Karim-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/fata-fatikhul-karim)
[![HackerOne](https://img.shields.io/badge/HackerOne-@zeonmaltius-494649?style=for-the-badge&logo=hackerone&logoColor=white)](https://hackerone.com/zeonmaltius)

</div>

---

## About Me

I am **Fata Fatikhul Karim**, a **Systems, Application Security & Backend Automation Engineer** building low-level Linux/ARM64 runtime infrastructure in **C & ARM64 Assembly**, deterministic security/OCI tooling in **Python 3 & Node.js**, and conducting authorized **Web Application Security (OWASP Top 10)** assessments.

- ⚙️ **Flagship Systems Project (`vroot v4.0.2`):** Creator of [**vroot**](https://github.com/fatakarim/vroot) — a rootless ARM64 Linux OCI container engine (~13k LOC C + ARM64 assembly + zero-dep Python 3 CLI) featuring Zero-SIGSYS `svc #0` binary rewriting, an out-of-process `SECCOMP_RET_USER_NOTIF` `--sandbox` (with `AUDIT_ARCH_AARCH64` guard & hardened OCI/checkpoint extraction), Mini-CRIU v5 live checkpoint/restore, an `18 KB` native C `vwake` Scale-to-Zero proxy (`564 kB` idle private anon), and a `57 KB` zero-libc (`0 DT_NEEDED`, `0` undefined symbols) Compute-Only Khronos Vulkan ICD (`libvulkan_vroot.so`) with per-container token-authenticated `vgpud` & `DMA-BUF` zero-copy across Adreno Turnip (`4.0 GFLOP/s`) and proprietary ARM Mali-G57 (`7.25 GFLOP/s`, Vulkan 1.3).
- 🛡️ **Security Research (Coordinated Disclosure):** Executed authorized web application security assessments ([**HackerOne @zeonmaltius**](https://hackerone.com/zeonmaltius)), identifying and remediating **8 findings (2 High, 4 Medium, 1 Low, 1 Informational)** across Broken Access Control (IDOR), Numeric Boundary Validation, and CORS/Header Hardening.
- 🔌 **Protocol & AppSec Tooling:** Building sandboxed **Model Context Protocol (MCP)** bridges for physical Android ADB & Chrome DevTools Protocol (CDP) E2E testing, plus zero-dependency Python 3 security auditing CLIs backed by automated GitHub Actions CI.
- 🌐 **Engineering Case Studies & Writeups:** [**https://fatakarim.github.io**](https://fatakarim.github.io) · [**Web Resume**](https://fatakarim.github.io/cv.html) · [**Direct PDF**](https://fatakarim.github.io/Fata-Fatikhul-Karim-Resume.pdf)
- 🎓 **Academic Background:** Active student at **Universitas Jenderal Soedirman (UNSOED)** (Expected Graduation: 2027) — combining quantitative modeling with systems & security engineering.

---

## Featured Engineering & Security Repositories

| Repository | Domain | Core Stack | Verification & Engineering Summary |
| :--- | :--- | :--- | :--- |
| [**🚀 vroot (v4.0.2)**](https://github.com/fatakarim/vroot) | `Systems / Container Engine` | `C`, `ARM64 ASM`, `Linux Seccomp`, `Vulkan`, `Python 3` | [![CI](https://github.com/fatakarim/vroot/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/vroot/actions) ![Release](https://img.shields.io/badge/release-v4.0.2-blue) Rootless ARM64 Linux OCI engine for non-root Android & Linux: Zero-SIGSYS `svc #0` rewriter (`7.79 µs` `newfstatat`, `1.13×` native), `SECCOMP_RET_USER_NOTIF` `--sandbox` (`AUDIT_ARCH_AARCH64` guard, 62 hard-denies, loopback isolation, `--read-only`, `--pids-limit`), Mini-CRIU v5 + `18 KB` C `vwake` Scale-to-Zero (`564 kB` idle, `79.3 ms` warm OpenAI `/v1/completions`), and `57 KB` zero-libc Compute-Only Vulkan ICD (per-container `0600` socket + token + VRAM quota, `DMA-BUF` zero-copy at `4.0 GFLOP/s` Adreno & `7.25 GFLOP/s` Mali-G57). Gated by **110k ASan+UBSan fuzz cases**, **39 security/extraction tests**, **SLSA build provenance attestation**, live **QEMU 16K/64K/5.4/4.19** matrix & **5 physical Android devices (kernels 4.14–6.12, 3 GPU families)**. |
| [**🛡️ Fata Recon & AppSec Audit Suite v3.0**](https://github.com/fatakarim/fata-termux-toolkit) | `AppSec CLI` | `Python 3`, `OSINT`, `OWASP` | [![CI](https://github.com/fatakarim/fata-termux-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/fata-termux-toolkit/actions) Zero-dependency Python 3 CLI & Composite GitHub Action (`action.yml`) for HTTP Security Header auditing, CORS/Cookie inspection, multi-source passive subdomain enumeration (`OTX + HackerTarget + crt.sh`), non-destructive boundary fuzzing (`--confirm-authorized`), and Markdown remediation reports. |
| [**🔌 Sandboxed MCP Device & Browser Bridge**](https://github.com/fatakarim/android-browser-mcp) | `Protocol Tooling` | `Node.js`, `MCP`, `ADB`, `CDP` | [![CI](https://github.com/fatakarim/android-browser-mcp/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/android-browser-mcp/actions) JSON-RPC 2.0 `stdio` Model Context Protocol server exposing 44 structured automation tools for physical Android hardware (via XML Accessibility Tree parsing) and headless Chromium E2E testing with parameterized `execFile` and `PACKAGE_REGEX` guardrails. |
| [**🤖 JARVIS — Personal WhatsApp AI Triage Prototype**](https://github.com/fatakarim/jarvis-whatsapp-ai) | `Personal Prototype` | `Node.js`, `Gemini 2.5`, `Baileys` | [![CI](https://github.com/fatakarim/jarvis-whatsapp-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/fatakarim/jarvis-whatsapp-ai/actions) Event-driven Node.js personal triage prototype integrating multi-file session persistence with Google GenAI (`gemini-2.5-flash`), `.env` secret isolation, and unit-tested `@g.us` group broadcast filtering. |
| [**🌐 Engineering Portfolio & Passive DNS Analyzer**](https://github.com/fatakarim/fatakarim.github.io) | `Web / AppSec` | `HTML5`, `CSS3`, `JavaScript` | Engineering case studies, standalone Root-Cause Analysis writeups, Interactive AppSec Remediation Sandbox, RFC 9116 `security.txt`, and a client-side Cloudflare DNS-over-HTTPS (DoH) SPF/DMARC/CAA posture analyzer. |

---

## Core Technical Competencies (5 Verified Pillars)

1. **Systems Programming & Linux Internals (`C` / `ARM64`):** Userspace ELF loading (`4K`/`16K`/`64K` pages), ARM64 `svc #0` binary rewriting & trampoline ABI, Linux `seccomp_unotify` / `ADDFD` / cBPF VM, userspace OverlayFS & checkpoint/restore (`rt_sigreturn`), freestanding `-nostdlib` shared libraries, `DMA-BUF` (`SCM_RIGHTS`) & Khronos Vulkan Compute ICDs, ASan/UBSan fuzzing.
2. **Web Application Security (OWASP Top 10):** Broken Access Control (IDOR), Business-Logic & Numeric Domain Validation, HTTP Security Headers (`CSP`, `HSTS`, `XFO`, `Helmet`), CORS & Cookie Attribute Auditing, Passive DNS/OSINT (`SPF`, `DMARC`, `CAA`), `Burp Suite`, `Nuclei`, `Subfinder`.
3. **Python 3 (OCI Runtime, Security & CLI Engineering):** Zero-dependency standard-library OCI image/registry clients (SHA-256 layer verification, Basic/Bearer auth), Docker Engine API v1.47 daemons, HTTP/SSL probing (`urllib`, `ssl`, `socket`), multi-threaded concurrency, and automated unit testing (`unittest`).
4. **Node.js & JavaScript (Backend & Protocol Servers):** JSON-RPC 2.0 `stdio` servers, Express.js REST APIs, parameterized subprocess execution (`child_process.execFile`), server-side schema validation (`Zod`), and automated testing (`node:test`, `Jest`).
5. **Automation Protocols & CI/CD Infrastructure:** Model Context Protocol (`MCP`), Android Debug Bridge (`ADB` & `uiautomator` XML Accessibility Tree), Chrome DevTools Protocol (`CDP`), GitHub Actions CI/Release pipelines (Android NDK API 26, `-static-pie` musl, QEMU multi-kernel matrices), Linux CLI, and `Git`.

---

## Connect

- 💼 **LinkedIn:** [linkedin.com/in/fata-fatikhul-karim](https://www.linkedin.com/in/fata-fatikhul-karim)
- 🌐 **Portfolio:** [fatakarim.github.io](https://fatakarim.github.io)
- 🛡️ **HackerOne:** [hackerone.com/zeonmaltius](https://hackerone.com/zeonmaltius)
- ✉️ **Email:** [fatafatikhul@gmail.com](mailto:fatafatikhul@gmail.com)
