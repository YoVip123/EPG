```markdown
<div align="center">

# 📺 IPTV EPG

### Automatically Updated XMLTV Electronic Program Guides

Reliable • Lightweight • XMLTV Compatible

![GitHub License](https://img.shields.io/github/license/YoVip123/EPG?style=for-the-badge)
![GitHub Last Commit](https://img.shields.io/github/last-commit/YoVip123/EPG?style=for-the-badge)
![GitHub Repo Size](https://img.shields.io/github/repo-size/YoVip123/EPG?style=for-the-badge)
![GitHub Stars](https://img.shields.io/github/stars/YoVip123/EPG?style=for-the-badge)

Free XMLTV EPGs for Indian IPTV & OTT providers.

</div>

---

## 📊 EPG Status

<!-- EPG_STATUS_START -->
| Provider | Last Updated | Size (GZ) | Status | XML.GZ |
|----------|--------------|-----------|:------:|--------|
| **All-In-One (Combined)** | 1h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/allinone.xml.gz) |
| **Airtel** | 1h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/Airtelepg.xml.gz) |
| **Dish TV** | 2h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/dishtvEPG.xml.gz) |
| **GTPL** | 2h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/GTPL.xml.gz) |
| **JioTV** | 1h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/jio.xml.gz) |
| **Sun NXT** | 3h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/sunnxt.xml.gz) |
| **Tata Play** | 25h ago | — | 🔴 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/tata.xml.gz) |
| **Tata Play (7-Day V2)** | 1h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/tata7dayV2.xml.gz) |
| **ZEE5** | 2h ago | — | 🟢 | [GZ](https://raw.githubusercontent.com/YoVip123/EPG/main/Zee5.xml.gz) |

_Status last checked: 2026-11-30 05:58 UTC_
<!-- EPG_STATUS_END -->

**Status Legend**

* 🟢 Updated within the last 24 hours
* 🔴 Older than 24 hours (Outdated)

> 💡 **Tip:** Right-click on any **GZ** link above and select **Copy link address** to paste directly into your IPTV player.

---

## ✨ Features

* 📺 **XMLTV Compliant** — Works seamlessly with standard IPTV guide parsers
* 🔄 **Updated Automatically** — Fresh program schedules via GitHub Actions
* 📦 **Compressed `.xml.gz` Format** — Faster downloads and lower bandwidth usage
* 🧩 **All-in-One Option** — Single merged file (`allinone.xml.gz`) or individual provider guides
* 📱 **Universal Compatibility** — Supported across Android TV, mobile, and desktop media servers

---

## 📱 Compatible Applications

* TiviMate
* OTT Navigator
* IPTV Smarters Pro
* Sparkle TV
* Kodi
* Jellyfin
* Emby
* Plex
* VLC

---

## 📁 Repository Structure

All compressed EPG files are located directly in the root directory of the repository:

```text
EPG/
├── allinone.xml.gz
├── Airtelepg.xml.gz
├── dishtvEPG.xml.gz
├── GTPL.xml.gz
├── jio.xml.gz
├── sunnxt.xml.gz
├── tata.xml.gz
├── tata7dayV2.xml.gz
└── Zee5.xml.gz

```
## 📋 Guide Information
Depending on the provider, each guide includes:
 * Programme titles & subtitles
 * Show descriptions
 * Genres / Categories
 * Accurate start and end timestamps
 * Audio languages
 * Channel icons (where available)
## ❓ FAQ
### What is XMLTV?
XMLTV is the standard XML-based format used by IPTV players and media servers to display Electronic Program Guide (EPG) schedules.
### Which file should I use?
 * Use **allinone.xml.gz** if your playlist mixes channels from multiple providers and you want a single EPG URL.
 * Use **individual provider files** (e.g., tata7dayV2.xml.gz, jio.xml.gz) for faster loading if you only watch channels from specific networks.
### Does this repository include IPTV playlists or streams?
No. This repository provides EPG metadata only.
## ⚠️ Disclaimer
This repository distributes Electronic Program Guide (EPG) metadata only and does not host IPTV playlists, M3U links, live streams, DRM keys, or any video/audio content.
## 🤝 Contributing
Issues, suggestions, and pull requests are welcome.
## 📜 License
Licensed under the MIT License.
<div align="center">
⭐ If this project helps you, consider giving it a star!
Made with ❤️ by **YoVip123**
</div>
```

*(Note: I've kept the `<!-- EPG_STATUS_START -->` and `<!-- EPG_STATUS_END -->` comment markers intact with sample times and file sizes so if you use a GitHub Action script to auto-update the README, it will overwrite that exact block dynamically. Let me know if you also want the Python/GitHub Action script to auto-update those timestamps and sizes!)*

```
