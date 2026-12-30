---
icon: material/remote-desktop
tags:
    - nix
status: draft
---

# :material-remote-desktop: RDP differences on Ubuntu

On Ubuntu, Remote Desktop is not a single monolithic feature—it splits into 
- hosting (letting other devices connect to Ubuntu) and 
- connecting out (using Ubuntu as a client to reach Windows, macOS, or other Linux machines). 
 
On modern releases (Ubuntu 24.04 LTS and 26.04 LTS), the stack is centered around RDP and Wayland, which changes how a few classic Linux setups behave.

## Two Modes of Hosting on Ubuntu Desktop

Modern Ubuntu GNOME exposes Remote Desktop under Settings → System → Remote Desktop (powered by gnome-remote-desktop):   

- **Desktop Sharing (Screen Sharing):** Mirrors the active logged-in session over RDP. Good for support or picking up an open session, though screen locks/logouts can interrupt access and scaling follows the local session.   
Ubuntu
- **Remote Login:** Lets you log into a session when nobody is locally signed in, negotiating window size more cleanly from the client. By default, Ubuntu separates remote desktop credentials from local OS login credentials (and if both modes run together, ports typically split across `3389` and `3390`).

## Comparing Modes

| Aspect | Desktop Sharing (Screen Sharing) | Remote Login |
| --- | --- | --- |
| Primary Purpose | View or control your existing, active local desktop session. | Start a fresh remote session on the machine, even when nobody is logged in locally. |
| Local Login Required? | Yes — someone must already be signed in locally. | No — works at the login screen or on headless machines. |
| Local Screen Behavior | Mirrors the physical monitor in real time (others can watch or co-control). | Runs an independent session; it does not hijack or mirror the physical screen. |
| If Screen Locks / Logs Out | Session is interrupted or inaccessible once locked/logged out. | Stays independent; designed to handle logins, reconnects, and headless use cleanly. |
| Resolution & Scaling | Tied to the local monitor's resolution and scaling. | Dynamically negotiated to match your remote client's window size. |
| Typical Default Port | 3390 (when both modes are enabled) or 3389 (if used alone). | 3389 (default RDP port). |
| Best Use Case | Live tech support, pair programming, or checking an app you left open on your desk. | Accessing a home lab box, workstation, or VM remotely without leaving it logged in. |
