Auto-refreshes the Advent of Code website on command (e.g. after a successful
submit), by broadcasting a "refresh" signal over a local WebSocket to a
Tampermonkey/Greasemonkey script running in the browser tab.

Pieces
------
server.py            WebSocket relay server. Run this first; leave it running.
refresh.py            One-shot client: connects to the server and sends "refresh".
greasemonkey.user.js  Browser userscript. Listens on the socket; on "refresh" it
                      jumps to #part2 and reloads the page. Matches any AoC day
                      page: https://adventofcode.com/*/day/*
aoc.py (../aoc.py)   `aoc submit` calls send_page_refresh() on a successful
                      submit (see on_success()), which connects to the same
                      socket as refresh.py.

All three (server.py, refresh.py, greasemonkey.user.js) must agree on the port.
Currently: 8766. (Not 8765 - that port is permanently held on this machine by
an unrelated browser-mgmt-daemon process, so the server can never bind it.)

One-time setup
---------------
1. Install the userscript in Firefox:
     - Open file:///home/jumb/ctf/adventofcode/scripts/autorefresh/greasemonkey.user.js
       directly in Firefox (not copy-pasted into the GM editor). This triggers
       a native "Install userscript?" dialog.
     - If you instead paste into Greasemonkey's in-browser editor and hit
       Save, Firefox Nightly can throw:
         "Promised response from onMessage listener went out of scope"
       and refuse to save. This is a known Firefox/WebExtensions messaging
       bug (background page unloads before its save promise resolves), not
       a problem with the script. Work around it by installing from the
       .user.js file URL as above instead of the editor. If you already have
       an older copy installed, remove it first so this doesn't duplicate.

2. Make sure `websocket-client` (not `websocket`) is installed in whatever
   Python env runs aoc.py (the `advent` pyenv env):
     PYENV_VERSION=advent pip install websocket-client
   There's a PyPI name collision: a totally unrelated package is also
   importable as `websocket` (a gevent-based server lib, no
   create_connection()). If the wrong one is installed, aoc.py's
   send_page_refresh() raises AttributeError, which on_success() calls with
   verbose=False -- so the failure is silent and nothing ever refreshes.
   Check which one you have:
     PYENV_VERSION=advent pip show websocket
   (Summary should mention "WebSocket client" / websocket-client, not gevent.)

Every session
--------------
1. Start the relay server and leave it running in a terminal:
     cd scripts/autorefresh
     uv run --with websockets python3 server.py
   (`websockets` doesn't need to be preinstalled anywhere; `uv run --with`
   fetches it into an ephemeral env on each run.)

2. Open your AoC day page in Firefox. Check the devtools console for:
     Connected to WebSocket server.
   If you see a WebSocket error instead, the server isn't running or the
   port doesn't match what's in greasemonkey.user.js.

How to test it's working
--------------------------
With the server running and an AoC page open (any year/day works, the
pattern matches all of them -- handy before Dec 1 when the current year
isn't unlocked yet):

  cd scripts/autorefresh
  uv run --with websockets python3 refresh.py

The browser tab should reload and jump to #part2. If it doesn't:
  - Check the devtools console on the tab for connection/WebSocket errors.
  - Confirm the port in greasemonkey.user.js, server.py, refresh.py, and
    ../aoc.py (WS_REFRESH_URI) all match.
  - Confirm nothing else already owns that port: `ss -ltnp | grep <port>`.

To test the real trigger path (what actually fires after `aoc submit`),
without needing a live puzzle to submit against:

  cd scripts
  PYENV_VERSION=advent python3 -c "
from aoc import send_page_refresh
send_page_refresh(verbose=True)
"

Should print "Refreshing page..." with no "Failed to refresh" line, and the
browser tab should reload same as above.
