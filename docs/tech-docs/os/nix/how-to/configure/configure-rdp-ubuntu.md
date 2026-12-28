---
icon: material/remote-desktop
tag:
    - configure
---

# :material-remote-desktop: How to configure RDP on Ubuntu

> this is tested on [Ubuntu 26.04.1 LTS](https://ubuntu.com/download/desktop){:target="_blank"}

## Introduction

This guide explains how to enable Remote Desktop Protocol (RDP) on Ubuntu so you can connect to your desktop remotely.

Modern Ubuntu GNOME exposes Remote Desktop under **Settings** → **System** → **Remote Desktop** (powered by `gnome-remote-desktop`):   

- **Desktop Sharing (Screen Sharing):** Mirrors the active logged-in session over RDP. Good for support or picking up an open session, though screen locks/logouts can interrupt access and scaling follows the local session.   
- **Remote Login:** Lets you log into a session when nobody is locally signed in, negotiating window size more cleanly from the client. By default, Ubuntu separates remote desktop credentials from local OS login credentials (and if both modes run together, ports typically split across 3389 and 3390).   

| Aspect | Desktop Sharing (Screen Sharing) | Remote Login |
| --- | --- | --- |
| Primary Purpose | View or control your existing, active local desktop session. | Start a fresh remote session on the machine, even when nobody is logged in locally. |
| Local Login Required? | Yes — someone must already be signed in locally. | No — works at the login screen or on headless machines. |
| Local Screen Behavior | Mirrors the physical monitor in real time (others can watch or co-control). | Runs an independent session; it does not hijack or mirror the physical screen. |
| If Screen Locks / Logs Out | Session is interrupted or inaccessible once locked/logged out. | Stays independent; designed to handle logins, reconnects, and headless use cleanly. |
| Resolution & Scaling | Tied to the local monitor's resolution and scaling. | Dynamically negotiated to match your remote client's window size. |
| Typical Default Port | 3390 (when both modes are enabled) or 3389 (if used alone). | 3389 (default RDP port). |
| Best Use Case | Live tech support, pair programming, or checking an app you left open on your desk. | Accessing a home lab box, workstation, or VM remotely without leaving it logged in. |

## Enable Remote Desktop

1. Open **Settings**.
2. Select **System** → **Remote Desktop**.

In the **Remote Desktop** settings, there are **2** ways to enable remote access: **Desktop Sharing** and **Remote Login**.

Simply toggle it to enable RDP access and add additional configurations such as a username and password for remote connections.

## Connect from macOS

Once Remote Desktop is enabled, connect from your Mac using [Microsoft Remote Desktop](../../../macos/how-to/rdp-ubuntu.md).


