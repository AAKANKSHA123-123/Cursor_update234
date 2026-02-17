---
description: Launch an explore subagent to map an API project (routes, DB wiring, tests)
---
Launch an explore subagent to map the specified API project.

Arguments: $ARGUMENTS

Subagent task:
- List endpoints per route file
- Identify where DB session is created/injected
- Summarize models + schemas layout
- Summarize tests coverage (which resources are tested)

Output constraints for the subagent:
- Return only file paths + bullet summary (max 10 bullets)

After subagent returns:
- Propose the safest place(s) to implement a new endpoint or fix a bug (based on the map)
- Provide a minimal test plan

