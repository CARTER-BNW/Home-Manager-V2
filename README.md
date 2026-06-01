# 🏠 Home Manager

## 🚀 Version 2.2 — Log Sync & Visual Polish Update

Home Manager is a lightweight Minecraft companion tool for managing homes, teleporting efficiently, and keeping your home list fully in sync with the game.

---

## 📥 Download

- ✅ `.exe` → For general users (no setup required)
- 🧠 `.py` → Source version for developers / advanced users

---

## ✨ Features

### 📡 Minecraft Log Integration (NEW)
- Connect to your Minecraft `latest.log`
- Automatically sync homes from in-game chat
- Smart startup detection for default log location

---

### 🔄 Live Home Sync
- Updates homes instantly when `/homes` is used
- Adds new homes automatically
- Removes deleted homes automatically
- Keeps:
  - `warp_`
  - `command_`
  - custom homes intact

---

### ⚠️ Smart External Change Detection
When homes are created outside the app:
```
Home set to current location.
```

You’ll get a prompt:
> ⚠️ Sync homes now?

✅ Prevents desync  
✅ No automatic chat spam  
✅ Fully user-controlled  

---

### 🧾 Multi-Column Search
- Grid-style layout for better visibility
- More homes visible at once
- Faster navigation and selection

---

### 🖱️ Improved Selection
- Right-click now selects items properly
- Visual highlighting restored in grid mode
- Matches UI behaviour

---

### ⚙️ Log Controls (Settings)
- View connection status ✅
- Change log file path
- Sync homes (`/homes`)
- Force sync from log

---

### 🎨 Icon System (UI Upgrade)
Consistent icon usage across the app:

| Icon | Purpose |
|------|--------|
| 🏠 main_icon | App window |
| ⚙️ settings.ico | Settings & actions |
| 🔄 sync.ico | Sync & success |
| ⚠️ warn.ico | Errors & warnings |

---

## ⚡ TP System

### ✅ Flexible Naming
Supports both:
```
tree5
tree_5
```

---

### 🔁 Smart Navigation
- Next / Previous skips missing homes
- Handles gaps (e.g. 1 → 10 → 20)
- Prevents invalid teleports

---

### 🎯 Clean Commands
- `/home`, `/sethome`, `/delhome` handled correctly
- No invalid commands for warp/command types

---

## 🧰 Quick Access
- Add custom commands or homes
- Right-click to remove
- Duplicate prevention
- Button-based quick execution

---

## 🛠️ Improvements
- More reliable command sending
- Better Minecraft window focus handling
- Improved UI consistency
- Cleaner popup system with icons

---

## 🐛 Fixes
- Fixed log sync startup duplication
- Fixed right-click selection issue
- Fixed missing selection highlight in grid
- Fixed popup inconsistencies
- Fixed intermittent TP command failures

---

## 🔥 Summary

Home Manager V2.2 transforms the app into:

✅ A real-time Minecraft-aware tool  
✅ A fully synchronised home manager  
✅ A clean, modern UI experience  
✅ A reliable and safe command system  

---

## 📌 Notes

- Minecraft must be open for commands to work
- Log syncing requires connecting to a valid log file
- Supports both numbered formats (`tree5` / `tree_5`)

---

## 💬 Feedback

Feel free to report bugs or suggest features — this tool is actively evolving!
