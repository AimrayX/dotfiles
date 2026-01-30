#!/bin/bash

# 1. Get the full list of windows
windows=$(niri msg -j windows)

# 2. Extract the ID of the workspace that has the focused window
active_ws=$(echo "$windows" | jq -r '.[] | select(.is_focused) | .workspace_id')

# 3. Process the JSON:
#    - Select windows on the active workspace
#    - Sort them by their "x" coordinate (Left -> Right)
#    - Find which index (1-based) is focused
echo "$windows" | jq --argjson ws "$active_ws" -c '
  # Filter windows for the current workspace only
  [ .[] | select(.workspace_id == $ws) ] 
  | sort_by(.x) 
  | . as $sorted_wins 
  | ($sorted_wins | length) as $total
  
  # Find the focused window within this sorted list
  | to_entries 
  | .[] 
  | select(.value.is_focused) 
  | .key + 1 as $current
  
  # Output the formatted JSON for Waybar
  | { text: "\($current) / \($total)", tooltip: "Window \($current) of \($total)", class: "active" }
'
