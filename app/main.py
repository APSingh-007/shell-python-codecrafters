import os
import shlex
import subprocess
import sys


# Check if a user entered command is excecutable or not
def is_command_excecutable(argument) -> str:
    path_folders = os.environ["PATH"].split(os.pathsep)
    for path in path_folders:
        command_path = os.path.join(path, argument)
        if os.path.exists(command_path) and os.access(command_path, os.X_OK):
            return command_path
    return ""


def main():
    # Available system builtin commands
    SYSTEM_BUILTIN = ["echo", "exit", "type", "pwd", "cd"]
    # REPL implementation
    while True:
        sys.stdout.write("$ ")
        sys.stdout.flush()

        # Input Cleaning
        inp = input().strip()
        if not inp:
            continue
        command, *arguments = shlex.split(inp)

        # Commands Logic
        if command == "exit":
            sys.exit(0)
        elif command == "echo":
            print(" ".join(arguments))
        elif command == "pwd":
            print(os.getcwd())
        elif command == "cd":
            if len(arguments) > 1:
                print("Too many args: cd accepts only 1 command")

            # building full path
            # Might need some refactoring to work on windows
            given_path = os.path.expanduser(arguments[0]).rstrip(os.sep)

            # Checking if path exists
            if os.path.isdir(given_path):
                os.chdir(given_path)
            elif os.path.isfile(given_path):
                print(f"cd: '{arguments[0]}' is not a directory")
            else:
                print(f"cd: {arguments[0]}: No such file or directory")

        elif command == "type":
            for i, arg in enumerate(arguments):
                if arg in SYSTEM_BUILTIN:
                    print(f"{arguments[i]} is a shell builtin")
                elif command_path := is_command_excecutable(arg):
                    print(f"{arguments[i]} is {command_path}")
                else:
                    print(f"{arguments[i]}: not found")

        elif is_command_excecutable(command):
            if command == "rm" and "-rf" in arguments:
                print("Trying to delete my system?")
                continue
            subprocess.run(inp, shell=True)
        else:
            print(f"{command}: command not found")


if __name__ == "__main__":
    main()
