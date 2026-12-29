# stream-counter
## Description:
- Stream counter v.1.0.0
    - Python script that converts donations/subs/bits to the time, and adds it to the countdown timer. When the timer runs out, stream ends.
    - Timer displayed with streaming software (ie OBS, Streamlabs, etc.)

## Quick Start:
- Create a 'userdata.json' file in your home directory (or use example.userdata.json, remove the "example." part) with the following structure:
```json
{
    "TWITCH_TOKEN": "Your twitch token",
    "STREAMLABS_SOCKET_TOKEN": "Your streamlabs token",
    "TWITCH_NAME": "your twitch name",
    "TWITCH_CHANNEL": "your twitch channel",
    "SECONDS_PER_SUB": 60,
    "SECONDS_PER_100_BITS": 30,
    "SECONDS_PER_1_USD": 30,
    "BONUS_SECONDS_PER_5_SUBS": 120,
    "BONUS_SECONDS_PER_10_SUBS": 300,
    "BONUS_SECONDS_PER_20_SUBS": 600,
    "BONUS_SECONDS_PER_25_USD": 150,
    "BONUS_SECONDS_PER_100_USD": 600,
    "TIMER_CAP_SECONDS": 43200
}
```
> [!CAUTION] 
> Do not share your twitch/streamlabs token, or other sensitive data.

- Set your desired values if needed. (otherwise the program will use the default ones)
- Display the output of timer.txt and milestones.txt with your desired streaming software.

## Usage:
- Download the lastest release.
- Run the script.
- Use the terminal commands:
    - start - starts the timer.
    - pause - pauses the timer.
    - reset - resets the timer and all values to default ones.
    - claim - claims the milestone (can also be done with 'Right Shift' button)
    - exit - exits the program, and closes the script (note that the current values remain saved)
    - numbers like "60" / "-60" - to manually add or remove time if needed.

## Contributing:

----