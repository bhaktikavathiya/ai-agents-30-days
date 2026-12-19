# Config Sorter

A Python script that sorts files into folders by type. All settings live in `config.json`, so rules change without touching the code.

## What it does
- Sorts files into Images, Videos, Documents, Audio and more
- Dry-run mode shows what would move before anything moves
- Renames duplicates (`notes (1).txt`) instead of overwriting
- Skips locked files instead of crashing
- Writes a log of every move to `move_log.json`

## How to use
1. Set `test_folder` in `config.json` to the folder you want to sort.
2. Keep `is_dry_run` as `true` and run `py sorter.py` to preview.
3. Set `is_dry_run` to `false` and run it again to move the files.