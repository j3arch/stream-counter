import asyncio
from timer_service import Timer

async def terminal_controller(timer: Timer, stop_event: asyncio.Event) -> None:
    print("Terminal controls active.")
    print("Use: start/pause/claim/reset/exit, or a number like 60 / -30")

    while True:
        raw = await asyncio.to_thread(input, "> ")
        cmd = raw.strip().lower()

        if cmd == "start":
            timer.resume()
            print("Starting the stream!")
            continue

        if cmd == "pause":
            timer.pause()
            print("Timer paused")
            continue

        if cmd == "claim":
            timer.claim_gift()
            print("Gift claimed")
            continue

        if cmd == "reset":
            timer.reset_state()
            print("Timer reset")
            continue

        if cmd == "exit":
            stop_event.set()
            return



        try:
            amount = int(raw)
        except ValueError:
            print("Invalid input. Use: start/pause/claim/reset/exit, or a number like 60 / -30")
            continue

        timer.add_seconds(amount)
        print(f"Adjusted timer by {amount}s. Current: {timer.format()}")