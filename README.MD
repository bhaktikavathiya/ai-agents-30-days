# ai-agents-30-days

30 days of learning AI agents by building them. Python, tool use, the agent loop, and n8n. Free tools only.

## What is an AI agent?

A normal chatbot answers a question. An agent gets a goal and works toward it.

It runs in a loop:

1. A language model reads the goal and decides the next action.
2. My code runs that action (a "tool"), like listing files or renaming a clip.
3. The result goes back to the model.
4. Repeat until the goal is done.

The model supplies the judgment. My code supplies the hands.

## Why agents are useful

- They do repetitive work: downloading, sorting, renaming, drafting.
- They handle messy input that fixed scripts can't.
- They can pause for a human approval before anything risky.

They also fail often, so every project here has step limits, logs, and approval checks.

## What I'm building

| Project | What it does |
|---|---|
| File basics | Python scripts for files, folders, and JSON |
| Downloads sorter | Moves files into folders by type |
| Model basics | Talks to a model from Python and gets structured output |
| Agent loop | The loop above, written by hand with no framework |
| Clip organizer | An agent that renames and sorts video clips |
| n8n workflow | The same idea built visually, to compare |

## Stack

Python, VS Code, Git, Ollama (offline models), Gemini free API, n8n.

## Progress

The day-by-day checklist is in [PROGRESS.md](PROGRESS.md).