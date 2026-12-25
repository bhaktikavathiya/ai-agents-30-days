# Progress

**Rules:** type the code myself, 1-2 hours a day, commit at the end of every day.

## Week 1: Python for scripts
- [x] Day 1: Setup. Script that prints every file in a folder.
- [x] Day 2: Core Python. Count files by extension.
- [x] Day 3: `pathlib` and `shutil`. Downloads sorter v1.
- [x] Day 4: `try/except` and logging. Handle duplicates and locked files.
- [x] Day 5: JSON. Log everything the sorter moved.
- [x] Day 6: `requests`. Call a free public API.
- [x] Day 7: Mini project. Sorter driven by a JSON config.

## Week 2: Talking to a model, then tools
- [x] Day 8: Install Ollama. Get a Gemini API key.
- [x] Day 9: First model call. Terminal chatbot.
- [x] Day 10: System prompts and JSON output. Caption generator.
- [x] Day 11: Parse bad JSON safely and retry.
- [x] Day 12: Write a `list_files` tool and describe it to the model.
- [ ] Day 13: Full tool call round trip.
- [ ] Day 14: Mini project. Q&A bot over a folder with 3 tools.

## Week 3: The agent loop, then n8n
- [ ] Day 15: Write the loop by hand with a step limit and timeout.
- [ ] Day 16: History and step logs.
- [ ] Day 17: Add `move_file` and `rename_file` tools.
- [ ] Day 18: Clip organizer v1 on a test folder.
- [ ] Day 19: Timeouts, retries, rate limits.
- [ ] Day 20: Install n8n. Folder-watch workflow.
- [ ] Day 21: n8n AI Agent node. Compare with my own code.

## Week 4: Approval, resume, ship
- [ ] Day 22: Human approval (y/n) before risky actions.
- [ ] Day 23: Save progress to JSON after every step.
- [ ] Day 24: Resume from the saved file.
- [ ] Day 25: Caption drafting tool.
- [ ] Day 26: Approval queue with an `approved/` folder.
- [ ] Day 27: Dry-run mode, no auto-delete, API keys in `.env`.
- [ ] Day 28: Real run on real clips.
- [ ] Day 29: Clean the README, record a demo, post it.
- [ ] Day 30: Write down what broke and what's next.

## Safety
- Never commit `.env` or API keys.
- Test on a copy of my clips first.
- The agent stops at an approved draft. I post manually.