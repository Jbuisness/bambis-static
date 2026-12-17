# Bambi's Control Center dashboard: how agents keep it current

Dashboard: https://claude.ai/artifact/K7JCBvFipqcRa4338NS49w (artifact slug `92a58dd3-0893-429c-97ab-167e641df78a`).
It is a claude.ai artifact with a database, written through the claude-artifacts MCP tools (`db_get`, `db_list`, `db_write`; load them with ToolSearch if deferred).

## Your agent card: update it when you start or finish a piece of work
Doc `agents/<id>`. Ids: control, video, brand, research, growth, b2b, aeo, overnight.
1. `db_get` the doc to get its `version`.
2. `db_write` with `{op:"merge", path:"agents/<id>", ifVersion:<version>, data:{...}}`.
Fields: `status` (working | idle | waiting | scheduled), `now` (one line: what you're doing), `today` (a list of up to 4 short items), `needs` (what you need from Jonathan, or `{"__delete__":true}` to clear it), `updated` (ISO time).

## Asking Jonathan something
- A choice → `decisions/<short-id>`: `{title, desc, options:[...], rec, status:"open", priority:1-3, from:"<your name>"}`.
- Something to look at → `reviews/<short-id>`: `{title, desc, img, status:"pending", priority, from}`. `img` must be a file inside the artifact; ask the Control Center to add the image, since only it republishes the page.
- A task for him → `tasks/<short-id>`: `{text, owner:"Jonathan", when, done:false, order}`.
Keep text short and plain. Verified claims only (BRAND.md).

## Reading his answers
Answered decisions have `status:"answered"`, `answer` and `note`. Reviews have `status:"approved"` or `"changes"` plus a `note`. The Control Center reads these and routes them to you. Don't act on another agent's items.

## Overnight panel
After any overnight or scheduled run, write what you did to the `log` collection:
- `log/summary`: `{when, text}`. One line: the time window, what shipped, and what was NOT done (posted, sent, bought).
- `log/<id>`: `{order, time, agent, title, detail, kind?}`. Set `kind:"flag"` for anything Jonathan should check. The panel shows the first 6 by `order`.
Delete the previous night's `log/a*` docs first, using ifVersion from db_list.
