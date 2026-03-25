# Python Log File Analyzer

A small Python project that analyses log files and summarises:

- ERROR count
- WARNING count
- INFO count
- DEBUG count
- unmatched lines

It also prints a few example lines for each log level.

## Features

- Reads log files line by line
- Identifies common log levels (ERROR, WARNING, INFO, DEBUG)
- Outputs a clear summary report
- Displays sample log entries for each level

## Run it

```bash
python analyzer.py sample.log
```

Or use your own log file:

```bash
python analyzer.py /path/to/your.log
```

## Example Output

```
Total lines: 12
Errors: 2
Warnings: 2
Info: 6
Debug: 2
```
