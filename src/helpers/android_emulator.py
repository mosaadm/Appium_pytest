from .terminal_commands import TerminalCommands
import subprocess
from typing import Optional


class AndroidEmulator:
    """Helper class for Android emulator operations.

    This class keeps a class-level `_proc` variable that holds the running
    emulator subprocess (if started via `start_emulator`). Storing the process
    here makes it easy to stop or inspect the emulator from other code.
    """

    # class-level (static) Popen reference for the emulator process
    _proc: Optional[subprocess.Popen] = None

    @classmethod
    def start_emulator(cls, avd_name: str) -> None:
        """Start the Android emulator with the given AVD name and store the
        subprocess in the class variable `_proc` so it can be stopped later.
        """
        import time

        # Start emulator in background (do not add shell '&' — our helper handles detachment)
        cmd = f"emulator -avd {avd_name}"
        cls._proc = TerminalCommands.start_background_command(cmd, detach=True)
        print(f"Starting emulator {avd_name}...")

        # Wait for the emulator to boot (simple polling with retries)
        booted = False
        retries = 5
        while not booted and retries > 0:
            out, err = TerminalCommands.execute_command("adb shell getprop sys.boot_completed")
            # execute_command returns (stdout, stderr) strings
            if out and out.strip() == '1':
                booted = True
            else:
                time.sleep(5)
                retries -= 1

        if booted:
            print(f"Emulator {avd_name} started and booted.")
        else:
            print(f"Emulator {avd_name} started but did not report boot completion.")

    @classmethod
    def stop_emulator(cls) -> None:
        """Stop the running Android emulator.

        If the emulator was started via `start_emulator` the stored process will
        be terminated. Otherwise we fall back to `adb emu kill`.
        """
        # If we have a Popen instance, try to terminate it
        if cls._proc is not None:
            try:
                cls._proc.terminate()
                cls._proc.wait(timeout=5)
            except Exception:
                print("Warning: Failed to terminate emulator process. Fallback to adb.")
            finally:
                cls._proc = None
            return

        # Fallback: instruct adb to kill the emulator
        TerminalCommands.execute_command("adb -s emulator-5554 emu kill")
        print("Emulator stopped (adb fallback).")