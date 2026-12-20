# Stage 2: Networking basics

## Mini project: trace the web

Fill in `network-report.md` with real command output.

1. For 3 websites: IP with `dig`, status code and server type with `curl -I`, hop count with `traceroute`
2. Run `python3 -m http.server 8000` in a folder with an `index.html` and open it from your phone on the same Wi-Fi. On WSL2 this fails at first; finding out why and fixing it is part of the task
3. Start a second server on port 8000 at the same time. Record the error
4. Request a page that does not exist and record the status code

## Done when

- [ ] Your phone loaded the page from your laptop
- [ ] Every answer in the report is real output, not copied text

## Explain it

- Why did your phone need your private IP and not `127.0.0.1`?
- What happens, step by step, between typing a URL and the page loading?
- Why can two apps not share one port?
