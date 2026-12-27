# CueClock

Which whole second should a transcript note link to? CueClock measures how often rounding places the target after an SRT cue begins. It runs locally in Python 3.9+ with no dependencies or network calls.

For a cue starting at 00:00:10,640, a note at 00:11 starts 360 ms late. A note at 00:10 gives 640 ms of lead-in. Choose floor for lead-in or nearest for small absolute offsets.

## Run

    python cueclock.py sample.csv
    python cueclock.py your-file.srt
    python -m unittest

Use UTF-8 SubRip files with HH:MM:SS,mmm start times. Periods are accepted too. The parser scans timing lines and skips unrecognized lines. Check the cue count before relying on the summary. The CSV input expects clip and start_ms columns.

## Two worked examples

The sample contains only cue starts from two public Reel exports made with [Reeltext](https://getreeltranscript.com/). The [opening analysis](https://getreeltranscript.com/instagram-transcript-reel-hooks) describes A and the [quotation check](https://getreeltranscript.com/instagram-transcript-quote-check) describes B. No speech or video is bundled.

| Rule | Late targets A | Late targets B | Pooled late | Max lateness (ms) | Mean absolute error (ms) |
| --- | ---: | ---: | ---: | ---: | ---: |
| Floor | 0/5 | 0/26 | 0/31 | 0 | 388.1 |
| Nearest, half up | 1/5 | 10/26 | 11/31 | 490 | 250.6 |
| Ceiling | 3/5 | 25/26 | 28/31 | 970 | 515.2 |

Error is the rounded destination in milliseconds minus the original cue start. A positive error is late. Each cue counts once. The max column is clamped at zero if no destination is late.

These are offsets from subtitle boundaries, not measured player delays, missed words or transcription error rates. The two clips are convenience examples. Their timing distributions cannot represent all videos.

## Development

Code and documentation were generated with AI assistance. Tests cover exact seconds, half-second ties, hour parsing and every millisecond offset in a second.
