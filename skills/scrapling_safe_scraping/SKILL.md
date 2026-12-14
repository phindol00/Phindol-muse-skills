# Safe public web scraping

## Check permission before collecting

- Confirm the page is public, the user is allowed to collect it, and the site terms and robots rules allow the planned access.

- Stop and use an official API, an export feature or a connected account route when the data sits behind a login, a paywall or a bot check.

- Never bypass login, CAPTCHA, rate limits, IP blocks or other access controls, and never use stealth fingerprinting, proxy rotation or credential stuffing to get around them.

- Collect only the fields the task needs, avoid personal data unless the user explicitly needs it and may lawfully use it, and keep raw dumps out of shared outputs.

## Choose the lightest route

- Prefer a documented public API or a downloadable dataset over scraping HTML whenever one exists.

- Use `browser.search` and `browser.open` for reading a few public pages, and use the bundled fetcher only when structured extraction or repeat collection is needed.

- Fetch one page first with `python3 ~/workspace/custom-skills/scrapling_safe_scraping/scripts/fetch_public.py <url>` and inspect the fields before collecting more.

- Add delay between requests, cap the page count, cache results locally and stop on the first 403, 429 or robots refusal instead of retrying harder.

## Extract and verify

- Record the source URL, fetch time, HTTP status and the selector or field rule used for every extracted record.

- Validate counts, missing fields and duplicates against the visible page, and report partial coverage honestly instead of filling gaps by guesswork.

- Save structured output as JSON or CSV in the workspace, keep the raw HTML only when debugging needs it, and cite the source pages in the report.

- Respect copyright by summarising and quoting briefly rather than republishing collected text wholesale.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask the user to export or share the data from their own account when the source requires sign-in, rather than automating their credentials.

- Install the upstream Scrapling library only after the user approves it, in an isolated virtual environment with a pinned version, and only for its parsing and session features within the limits above.

## Source and licence

- Adapted in concept from Scrapling by Karim Shoair, https://github.com/D4Vinci/Scrapling , BSD 3-Clause License, Copyright (c) 2024 Karim Shoair.

- No upstream code was copied or installed for this skill. The bundled fetcher was written for this environment using only the Python standard library, and it deliberately omits stealth browsing and proxy rotation.
