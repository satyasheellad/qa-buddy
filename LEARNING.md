# Learning log

## Session 1: GitHub basics
- Git = tool on my laptop that tracks versions. GitHub = cloud home plus teamwork features.
- Flow: edit, git add, git commit, git push.
- If push is rejected: git pull first, then push.
- .gitignore = a list of files Git must not track. It belongs in the root.
- -u = remember the link to GitHub so plain git push works later.
- Confused me: the space in "-- global", and .gitignore ending up in docs/.

## Session 2: Branches, issues and pull requests
- Branch = safe sandbox. PR = review and test checkpoint. "closes #N" closes the issue on merge.
- git branch -d is the safe delete; -D forces it.
- Confused me: squash-merge made git branch -d warn "not yet merged to HEAD".

## Python setup
- .venv = private toolbox per project; requirements.txt = shopping list that rebuilds it.
- Activate with .\.venv\Scripts\Activate.ps1; (.venv) in the prompt means this terminal uses it.
- Functions (like greet) can be imported and tested; a bare print cannot.
- Confused me: typo Active.ps1, execution policy, wrapper lines pasted into a .py file.

## Session 4: Prompt files, skills, tools (MCP)
- Instructions = rules, always on. Prompt file = a job I start. Skill = a how-to Copilot picks up.
- Skill folder name must match the name: line in SKILL.md.
- MCP = a phone line from Copilot to another system (GitHub). Servers now live in
  Chat: Open Customizations, not the Extensions panel.
- Reads ran without a prompt; a write asked first. Skip = nothing happens. Always check the result.
- Confused me: doubled .github folder, slash menu missing (use Chat: Run Prompt), @mcp moved.

## Session 5: Connect Claude
- API is billed separately from the claude.ai subscription. The key is a password with a credit card attached.
- Key lives in .env (ignored by Git). .env.example is the safe template.
- Claude has no memory between calls: the program resends history. Trim it to control cost.
- ask() is the single front door. Tests use a FakeClient and never spend credits.
- Real answers vary, so check key facts, not exact wording.
- Confused me: code not saved (empty or partial file) caused ImportError.

"Always check a converter on the hardest page (tables) before trusting it."

## Session 6: 
- A starter: "A fingerprint (hash) of file contents detects changes more reliably than dates. Always test a converter on the hardest page (tables) before trusting it.