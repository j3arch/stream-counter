import asyncio
from timer_service import Timer, run_timer
from socket_service import streamlabs_event_listener, disconnect_socket
from shortcut_service import keyboard_shortcuts_listener, terminal_controller

async def main() -> None:
    initial_time = 7200
    shared_timer = Timer(initial_time)
    shared_timer.load_state()
    shared_timer.pause()
    stop_event = asyncio.Event()
    loop = asyncio.get_running_loop()
    print("Input 'start' to start the stream")

    listener = keyboard_shortcuts_listener(shared_timer, loop)

    tasks = [
        asyncio.create_task(run_timer(shared_timer)),
        asyncio.create_task(streamlabs_event_listener(shared_timer)),
        asyncio.create_task(terminal_controller(shared_timer, stop_event)),
    ]

    try:
        await stop_event.wait()
    finally:
        listener.stop()
        await disconnect_socket()
        for task in tasks:
            task.cancel()
        await asyncio.gather(*tasks, return_exceptions=True)
        

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, asyncio.CancelledError):
        print("\nStream ended!")