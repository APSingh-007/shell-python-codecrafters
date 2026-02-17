import os
import subprocess
import sys


def is_command_excecutable(arguments) -> str:
    path_variable = os.environ["PATH"].split(os.pathsep)
    for path in path_variable:
        command_path = f"{path}/{arguments}"
        exists = os.access(command_path, os.F_OK)
        is_excecutable = os.access(command_path, os.X_OK)
        if exists and is_excecutable:
            return command_path
    return ""


def main():
    # Available system builtin commands
    SYSTEM_BUILTIN = ["echo", "exit", "type"]

    # REPL implementation
    while True:
        sys.stdout.write("$ ")

        # Input Cleaning
        inp = input()
        first_space = inp.index(" ") if " " in inp else 0
        command = inp[:first_space] if first_space else inp
        arguments = inp[first_space + 1 :] if first_space else ""

        # Commands Logic
        if is_command_excecutable(command):
            if command == "rm":
                print("Trying to delete my system?")
                break
            subprocess.run(inp, shell=True, check=True)
        elif command == "exit":
            break
        elif command == "echo":
            sys.stdout.write(f"{arguments}\n")
        elif command == "type":
            if arguments in SYSTEM_BUILTIN:
                sys.stdout.write(f"{arguments} is a shell builtin\n")
            elif command_path := is_command_excecutable(arguments):
                sys.stdout.write(f"{arguments} is {command_path}\n")
            else:
                sys.stdout.write(f"{arguments}: not found\n")
        else:
            sys.stdout.write(f"{command}: command not found\n")


if __name__ == "__main__":
    main()
