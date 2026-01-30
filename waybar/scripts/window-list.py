#!/usr/bin/env python3
import json
import subprocess
import sys

def run_niri(cmd):
    try:
        output = subprocess.check_output(["/usr/bin/niri", "msg", "-j"] + cmd.split()).decode("utf-8")
        return json.loads(output)
    except:
        return []

def main():
    windows = run_niri("windows")
    focused_window_obj = run_niri("focused-window")

    if not windows:
        print("", flush=True)
        return

    # Determine Focus and Workspace
    if focused_window_obj:
        focused_id = focused_window_obj.get("id")
        active_workspace_id = focused_window_obj.get("workspace_id")
    else:
        focused_id = -1
        active_workspace_id = windows[0].get("workspace_id")

    # Filter for active workspace only
    current_windows = [w for w in windows if w.get("workspace_id") == active_workspace_id]

    # SORTING FIX: Sort by Column (x) then Row (y)
    # This ensures "1" is always Top-Left, "2" is next, etc.
    def get_pos(w):
        try:
            # [x, y] coordinates
            coords = w["layout"]["pos_in_scrolling_layout"]
            return (coords[0], coords[1])
        except:
            return (0, 0)
    
    current_windows.sort(key=get_pos)

    output = []
    for idx, win in enumerate(current_windows, start=1):
        win_id = win.get("id")
        # Get a short title for debugging (First 10 chars)
        title = win.get("title", "Unknown")[:10]
        
        if win_id == focused_id:
            # Active: Purple, Bold, with Title
            output.append(f"<span color='#cba6f7' weight='extrabold' size='large'> {idx}:{title} </span>")
        else:
            # Inactive: Gray, just number
            output.append(f"<span color='#585b70'> {idx} </span>")

    print("".join(output), flush=True)

if __name__ == "__main__":
    main()
