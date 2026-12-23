# PS5 Payloads — FW 14.23 (Elnino)

A standalone payload page you open in the **PS5 web browser** to launch your
payloads (PLDMGR, FTP, etaHEN, servers, dev tools…). The jailbreak is assumed
already done — this page is just the launcher, with a filterable, animated UI.

## Folder layout
```
ps5-payload-page/
├─ index.html        the payload page (open this on the PS5 browser)
├─ config.js         EDIT THIS — firmware label + payload list
├─ serve.py          local web server (hosts this folder to your LAN)
├─ send_payload.py   push an .elf to a listening loader over TCP
└─ payloads/         put pldmgr.elf, ftp.elf, etahen.elf … here
```

## Setup
1. Put your `.elf` payloads in `payloads/` — names must match `config.js`
   (`pldmgr.elf`, `ftp.elf`, …). Remove entries you don't have; add ones you do.
2. (Optional) In `config.js`, set `LOADER_HOOK` to your in-browser loader's global
   function name if your setup leaves one resident. Otherwise leave it — tapping a
   card then just **verifies the .elf is reachable**, and you push it with
   `send_payload.py`.

## Run it
On the PC (Python 3):
```
python serve.py
```
It prints a URL like `http://192.168.1.20:8080/`. On the **PS5 browser**, go there.
Cards are controller-focusable; use the search box / category chips to filter.

## How "launch" works
- **In-browser loader present** → tapping a card calls `LOADER_HOOK(path, payload)`
  and hands the `.elf` to it. Cards show a spinner, then green (sent) or red (error).
- **No in-browser loader** → the card confirms the file is reachable over HTTP,
  then push it to a listening loader (etaHEN/PLDMGR/elfldr) from the PC:
  ```
  python send_payload.py <PS5-IP> payloads/pldmgr.elf
  python send_payload.py <PS5-IP> payloads/ftp.elf --port 9020
  ```
  Default port `9021`; match whatever your loader shows on screen.

## Notes
- Serve over `http://` with `serve.py` — don't open the file directly; the PS5
  browser needs a real HTTP origin, and `serve.py` disables its aggressive caching.
- The page is a launcher around *your* payload files — it doesn't contain them.
- The Browser-pane preview here won't fill the list (it can't load the local
  `config.js`); it populates correctly once served by `serve.py`.
