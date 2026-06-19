# onceperday

Small command runner that executes a configured command only once per day.

## How it works

- You pass one command-line argument, e.g. `example`.
- The argument is sanitized and used as the config base name: `example.conf`.
- The config file must contain:
  - `command`: shell command to run
  - `date`: last run date in `YYYY-MM-DD`
- The program prints the configured command.
- If config date is older than today, it runs the command and updates the date to today.
- If config date is today (or newer), it skips execution.

## Config file format

Example `example.conf`:

```ini
[DEFAULT]
command = echo "Hello, World!"
date = 2026-06-19
```

## Run

```bash
python main.py example
```

## Test

```bash
python -m unittest -v test_main.py
```

