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
    SYSTEM_BUILTIN = ["echo", "exit", "type", "pwd", "cd"]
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
            input_path = arguments

            # Might need some refactoring to work on windows
            arguments = os.path.expanduser(arguments).rstrip(os.sep)
            if not arguments.startswith(os.sep):
                dirs_in_args = arguments.split(os.sep)
                arguments = working_dir
                for dir in dirs_in_args:
                    dir = dir.strip(os.sep)
                    if dir == "":
                        continue
                    if dir == "..":
                        dir_split = arguments.rsplit(os.sep, maxsplit=1)
                        arguments = dir_split[0] if dir_split[0] else "/"
                    elif dir == ".":
                        continue
                    else:
                        arguments = f"{arguments}{os.sep}{dir}"

            path = pathlib.Path(arguments)

            # Checking if path exists
            if path.is_dir():
                working_dir = arguments
            elif path.is_file():
                print(f"cd: '{input_path}' is not a directory")
            else:
                print(f"cd: {input_path}: No such file or directory")

        elif command == "type":
            if arguments in SYSTEM_BUILTIN:
                print(f"{arguments} is a shell builtin")
            else:
                command_path = is_command_excecutable(arguments)
                print(
                    f"{arguments} is {command_path}"
                    if command_path
                    else f"{arguments}: not found"
                )
        elif is_command_excecutable(command):
            if command == "rm" and "-rf" in arguments:
                print("Trying to delete my system?")
                continue
            subprocess.run(inp, shell=True)
        else:
            print(f"{command}: command not found")


if __name__ == "__main__":
    main()
