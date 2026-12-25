# Launch posts (drafts, not published)

Ready-to-post drafts for communities. Nothing here was posted automatically.
Post only where community rules allow self-promotion, and disclose that you maintain the project.

## Hacker News / Show HN style (English)

**Title:** Show HN: RedCore – open-source AMD hardware monitor for Windows (Ryzen + Radeon)

**Body:**
RedCore is a free Windows 10/11 monitor focused on AMD hardware. It shows Ryzen per-core real frequency next to the Windows PDH counter (the MSR APERF/MPERF effective clock needs admin plus the PawnIO driver), Radeon core/hot spot/memory temperatures, clocks, power, VRAM, fan RPM with animated fans, and a RAM tab with one card per DIMM. It is written in C# on .NET 10 (WPF) and uses LibreHardwareMonitor for temperatures and fans. Known limits: thermal limits are references per hardware family, not values from ADLX, and the exe is not code-signed yet. Source (MIT): https://github.com/Fand-labs/RedCore — site: https://fand-labs.github.io/RedCore/ — portable and installer zips in Releases.

## Reddit style (English) — r/Amd or r/AMDHelp

Check the subreddit rules on self-promotion first; many subs require a minimum account age or a weekly promotion thread. Prefer replying to questions about Ryzen frequency or GPU hotspot readings with a short answer and a link to the site.

**Title:** I built a free open-source AMD monitor for Windows (Ryzen per-core clocks, Radeon hotspot, RAM per DIMM)

**Body:**
Hi, I maintain Fand-labs, a small independent open-source lab. RedCore is my AMD hardware monitor for Windows: Ryzen per-core frequency (MSR APERF/MPERF via PawnIO, compared with Windows PDH), Radeon Core / Hot Spot / Memory temperatures, clocks, power, VRAM, fan RPM with animated fans, and a RAM tab that lists every DIMM. MIT license, portable zip and installer in GitHub Releases. No company behind it, no account. Limits are listed in the README (thermal limits are references, exe not signed yet). If something is missing on your hardware, open an issue and include CPU/GPU model. Link: https://fand-labs.github.io/RedCore/

## Reddit style (English) — r/DataHoarder, r/Windows, r/sysadmin

**Title:** VeloCopy 0.2 – free open-source Windows copy tool with direct I/O and a queue

**Body:**
I released VeloCopy, a small Windows copy/move utility: direct I/O (FILE_FLAG_NO_BUFFERING), parallel read and write, tuned for SSD → HDD transfers, transfer queue, Explorer context menu, optional xxHash64 verification and a CLI mode (`VeloCopy.exe --cli [--move] [--verify] --to=DEST src...`). MIT license, portable and installer zips. Known limits: no ACL/ADS/reparse points, overwrite or skip on name collision, Windows 11 menu items appear under "Show more options". Feedback and bug reports welcome on GitHub: https://github.com/Fand-labs/VeloCopy — site: https://fand-labs.github.io/VeloCopy/

## Where to post

| Channel | Status | Notes |
|---|---|---|
| Hacker News (Show HN) | not posted | One post per project; links to project site and GitHub. |
| r/Amd, r/AMDHelp | not posted | Read self-promotion rules first; answer real questions before linking. |
| r/DataHoarder, r/Windows | not posted | Prefer a technical post about direct I/O and verification, not an ad. |
| r/opensource | not posted | Allowed if the post is about the open-source release and source. |
| AMD / Windows forums | not posted | Register and check signature/promotion rules. |
| GitHub topics / awesome lists | not submitted | Only where the project fits the list criteria; follow the contribution guide. |
