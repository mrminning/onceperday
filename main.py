import sys
import re
import configparser
import subprocess
from datetime import date

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print("Usage: main.py <command>")
        sys.exit(1)

    # Sanitize: keep only alphanumeric characters, hyphens, and underscores
    raw_arg = sys.argv[1]
    command = re.sub(r'[^\w\-]', '', raw_arg)

    if not command:
        print("Error: invalid command argument after sanitization.")
        sys.exit(1)

    config_file = f"{command}.conf"

    config = configparser.ConfigParser()
    read_files = config.read(config_file)

    if not read_files:
        print(f"Error: config file '{config_file}' not found or could not be read.")
        sys.exit(1)

    try:
        cfg_command = config.get('DEFAULT', 'command')
        cfg_date = config.get('DEFAULT', 'date')
    except configparser.NoOptionError as e:
        print(f"Error: missing entry in config file: {e}")
        sys.exit(1)

    print(f"command: {cfg_command}")
    print(f"date:    {cfg_date}")

    try:
        last_run_date = date.fromisoformat(cfg_date)
    except ValueError:
        print("Error: config date must use YYYY-MM-DD format.")
        sys.exit(1)

    today = date.today()

    if last_run_date < today:
        completed = subprocess.run(cfg_command, shell=True)
        if completed.returncode != 0:
            print(f"Error: command exited with code {completed.returncode}.")
            sys.exit(completed.returncode)

        config['DEFAULT']['date'] = today.isoformat()
        with open(config_file, 'w', encoding='utf-8') as config_out:
            config.write(config_out)
        print(f"updated date: {today.isoformat()}")
    else:
        print("Skipping command: config date is not older than today.")

