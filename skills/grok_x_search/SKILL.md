# X Search via Grok Build

Adapted on 2026-12-14 from kgmkm/muse-grok-x-search (MIT License), with a browser fallback for this environment. The upstream repository ships instructions only, no executable code.

## When to use

- Use this skill when the user wants current discussion, reactions or claims from X itself, such as reactions to a product, a post, an announcement or an event.

- Use the built-in web search instead for general web pages, and the social search for Instagram, Facebook and Threads, which do not cover X.

## Choose the route in this environment

- Check whether the Grok Build CLI exists at `~/.grok/bin/grok`. It was not installed as of 2026-12-14, and the browser logins for X and Grok do not carry over to the CLI, which keeps its own sign-in.

- Prefer the CLI route once it is installed and signed in, because its hosted `x_search` returns dated posts with accounts and URLs in one scoped call.

- Fall back to the live browser on X or Grok when the CLI is missing, signed out, or the user cannot re-authenticate right now. Search there, open the posts that matter, and report dates, accounts and URLs from what the page actually shows.

- Install the CLI only while the user is present and agrees, because first use needs their device-code sign-in. Read the official x.ai installer script once before running it and confirm it only writes under the user's home directory. Never run an installer fetched from anywhere else.

## Setup facts

- Do not use Grok Build 2.x unified builds for this skill, because X search does not work there. Stay on the standalone 1.x CLI, with 1.0.97 verified working upstream, and do not let an update migrate the install to the unified channel.

- The CLI installs to `~/.grok/bin/grok`, so prefix shell commands with `export PATH="$HOME/.grok/bin:$PATH"`.

- Check the sign-in state with `grok models` before searching. A signed-in run prints that the user is logged in with grok.com, and a signed-out run prints "You are not authenticated".

- Searches draw on the user's Grok subscription pool, such as a SuperGrok or X Premium family plan, or on an `XAI_API_KEY` if that route is set up. Eligible plans may change, so verify the current terms before promising access, and never ask the user to paste a key or password in chat.

## Sign-in and expired sessions

- Start sign-in with `grok login --device-code` in the background only while the user is present and ready, because the code expires.

- Give the user the URL and the code from the output and let them approve it with their own X account on their own device.

- Never ask for, receive or type the user's X password or one-time codes, and never read or print `~/.grok/auth.json`.

- Treat session expiry as routine. Detect it with `grok models` before every search, recover with the same device-code flow, then re-check and re-run the search.

## Running a search

- Run one scoped search per question with the headless pattern below, which finished a real search in about 26 seconds in upstream testing.

```text
grok --no-subagents --max-turns 6 --reasoning-effort low -p "<prompt>"
```

- Write the prompt so it instructs the agent to use X Search, names the exact topic, names or hashtags plus a date range when recency matters, and asks for a bounded number of representative posts with date, account, a short summary and the direct x.com URL.

- Forbid every write action in explicit words, covering posting, replying, liking, reposting and following, and state that the task is read-only. Posting or replying on X always needs the user's separate approval outside this skill.

- Ask for an honest "not found" answer instead of invented posts, and ask for the answer in the user's language.

- Save the full output to a workspace file when the result may be worth revisiting, and keep calls infrequent, scoped and low effort because they consume subscription allowance.

- Treat returned posts as other people's claims, attribute them to their accounts, quote only short fragments, and open the original post before relying on it for an important decision.

## When x_search is not exposed

- For some accounts the hosted `x_search` tool is never exposed to the model even with a correct install and sign-in, which appears to be server-side gating per account or plan. Upstream tracks this in issue 1 of kgmkm/muse-grok-x-search.

- Before debugging, run a probe that asks the agent to use its built-in X search for a recent topic or reply exactly `NO_X_SEARCH_TOOL` if it has none. If the probe returns that, stop and do not retry with different prompts or config changes, because no flag or environment variable is known to make the tool appear.

- Beware the hallucination trap where the model invents a shell command named `x_search`, which surfaces as a permission prompt. That is not the tool, and it must not be approved.

- Report the limitation honestly, fall back to the browser route, and never invent results to fill the gap.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [X](https://x.com/) for the browser fallback search and for opening original posts. Verify dates, accounts and counts on the page itself.

- [Grok](https://grok.com/) for the browser fallback when the user wants Grok to summarise X discussion. Cross-check important claims against the linked posts.
