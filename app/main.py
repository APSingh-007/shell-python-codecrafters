import os
import pathlib
import subprocess
import sys


# Check if a user entered command is excecutable or not
def is_command_excecutable(arguments) -> str:
    path_variable = os.environ["PATH"].split(os.pathsep)
    for path in path_variable:
        command_path = f"{path}{os.sep}{arguments}"
        exists = os.access(command_path, os.F_OK)
        is_excecutable = os.access(command_path, os.X_OK)
        if exists and is_excecutable:
            return command_path
    return ""


def main():
    # Available system builtin commands
    SYSTEM_BUILTIN = ["echo", "exit", "type", "pwd"]
    working_dir = os.getcwd()
    # REPL implementation
    while True:
        sys.stdout.write("$ ")

        # Input Cleaning
        inp = input().strip()
        if not inp:
            continue
        parts = inp.split(maxsplit=1)
        command = parts[0]
        arguments = parts[1] if len(parts) > 1 else ""

        # Commands Logic
        if command == "exit":
            sys.exit(0)
        elif command == "echo":
            print(arguments)
        elif command == "pwd":
            print(working_dir)
        elif command == "cd":
            # building full path
            if not arguments.startswith(os.sep):
                arguments = f"{working_dir}{os.sep}{arguments}"
            path = pathlib.Path(arguments.rstrip(os.sep))
            if path.is_dir():
                working_dir = arguments
            elif path.is_file():
                sys.stdout.write(f"cd: '{arguments}' is not a directory")
            else:
                sys.stdout.write(f"cd: {arguments}: No such file or directory")

        elif command == "type":
            if arguments in SYSTEM_BUILTIN:
                sys.stdout.write(f"{arguments} is a shell builtin\n")
            else:
                command_path = is_command_excecutable(arguments)
                sys.stdout.write(
                    f"{arguments} is {command_path}\n"
                    if command_path
                    else f"{arguments}: not found\n"
                )
        elif is_command_excecutable(command):
            if command == "rm" and "-rf" in arguments:
                print("Trying to delete my system?")
                continue
            subprocess.run(inp, shell=True)
        else:
            sys.stdout.write(f"{command}: command not found\n")


if __name__ == "__main__":
    main()
