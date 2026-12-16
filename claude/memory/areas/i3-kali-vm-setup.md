---
name: "i3-kali-vm-setup"
description: "Customizing i3 window manager on a Kali Linux VM via Claude Code — ongoing display/compositor, IME, panel, and mouse-interaction troubleshooting"
---

- Setting up/customizing i3 window manager on a Kali Linux VM, using Claude Code (terminal-based) to make changes
- Did a full VMware Power Off/Power On (not just a guest reboot) to try to activate the "Accelerate 3D graphics" setting; display flickering/black-screen issues persist, including flicker when hovering/dragging over windows, and previously-fixed polybar layout issue recurred after reboot
- Wallpaper doesn't fill the screen (sizing issue)
- Terminal (kitty) Chinese input issue is resolved
- Wants normal application windows to float by default (XFCE/Windows-like behavior — overlapping, freely movable/resizable, not auto-tiled) while keeping the current i3 rice's futuristic appearance, with tiling kept as an optional toggle
- Wants a taskbar/panel and more mouse-driven interaction, since the i3 setup feels less smooth than XFCE
- Wants 4 workspaces total: workspaces 1-3 keep floating-by-default behavior, workspace 4 should use i3's native tiling behavior instead
