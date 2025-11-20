import subprocess
import os
from typing import Optional

class TerminalCommands:
    """Helper class for terminal command strings."""

    CLEAR_SCREEN = "clear"
    LIST_FILES = "ls -la"
    PRINT_WORKING_DIRECTORY = "pwd"
    SHOW_DISK_USAGE = "df -h"
    SHOW_CURRENT_PROCESSES = "top -o cpu"


    def execute_command(command: str, timeout:int = None) -> str:
        """Execute a terminal command and return its output.

        By default this captures the command output and returns it after the command
        completes. If `stream=True`, output is printed live as the subprocess emits
        it (useful for long-running commands) and the full captured output is
        returned when the process exits.

        Args:
            command: Shell command to run.
            timeout: Optional timeout in seconds for the command to finish.

        Returns:
            The combined stdout/stderr output of the command.
        """

        process =  subprocess.Popen(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        stdout, stderr = process.communicate(timeout=timeout)
        return stdout.decode(), stderr.decode()


    def start_background_command(command: str, *, log_file: Optional[str] = None, detach: bool = True) -> subprocess.Popen:
        """
        Start `command` in the background and return the Popen object immediately.

        - If log_file is provided, stdout/stderr are appended there.
        - If detach=True, the child is started in a new session/process-group
        (Unix: start_new_session).
        """
        stdout = stderr = None
        if log_file:
            f = open(log_file, "ab")  # binary append; subprocess will write bytes
            stdout = f
            stderr = subprocess.STDOUT

        # start_new_session is Python 3.2+ and works on Unix to detach process
        kwargs = {"shell": True, "stdout": stdout, "stderr": stderr, "text": False}
        if detach:
            kwargs["start_new_session"] = True

        proc = subprocess.Popen(command, **kwargs)

        # if we opened a file, keep reference to it on the Popen object so caller can close it later
        if log_file:
            proc._logfile = f  # informal; caller can do: proc._logfile.close()
        return proc