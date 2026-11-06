---
name: higgsfield-plugin
description: "Higgsfield CLI 1.2.3 installed by hand 2026-11-04 as ~/bin/higgsfield.exe; the user still has to run the browser login before anything can generate"
metadata:
  node_type: memory
  type: project
  originSessionId: c63632d3-45ac-402b-a561-14c41fb9a2bf
  modified: 2026-11-04T09:38:05.145Z
---

The `higgsfield@higgsfield` plugin (9 skills) was installed on 2026-11-02 at user scope. On 2026-11-04 the CLI v1.2.3 was installed by hand: the Windows release `hf_1.2.3_windows_amd64.tar.gz` (sha256 checked against checksums.txt), with its `hf.exe` copied to `C:\Users\felix\bin\higgsfield.exe`. That folder is on the Git Bash PATH but maybe not on the PowerShell PATH, so give the user the full path.

Logged in on 2026-11-04 as amarabdullah58@gmail.com; workspace "Private" (3a2ae98c-1fa4-466a-bbf2-b54b1b8df1bb) selected. It's the **free plan with 0 credits**, so nothing can generate until the user buys credits on higgsfield.ai (the CLI can't buy them). Check `higgsfield account status` first.

Prices on 2026-11-04 (9:16): Seedance 2.5 5 s = 80 credits at 1080p, 35 at 720p, 15 as a draft (`--draft true`); 6 s = 96 at 1080p / 42 at 720p. GPT Image 2.5 still = 0.25. Kling 3.0 Turbo 5 s = 7.5. Plan: draft each shot first, then finalise only the good ones via `--draft_job_id`.

**Why:** the skills' `curl ... install.sh | sh` exits with "Unsupported OS" on Git Bash/Windows. Generation spends paid credits.

**How to apply:** have the user run the login themselves. Check the cost with `higgsfield generate cost ...` and confirm it before spending credits. Treat generated clips as ordinary assets in the normal Lumen build, not as a replacement for it. First project: `videos/ai-rent-to-plot/script.md` (Felicity ad, "10 years of rent" hook, 5 Seedance 2.5 shots plus a GPT Image 2.5 character still). The user said not to name-drop Dubai or similar places (2026-11-04): keep cities generic, only Hyderabad gets named. `claude` isn't on the Bash PATH here; the binary is in the VS Code extension folder under `resources/native-binary/claude.exe`.
