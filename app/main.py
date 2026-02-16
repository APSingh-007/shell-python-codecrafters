import os
import sys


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
        if command == "exit":
            break
        elif command == "echo":
            sys.stdout.write(f"{arguments}\n")
        elif command == "type":
            path_variable = os.environ["PATH"].split(os.pathsep)
            if arguments in SYSTEM_BUILTIN:
                sys.stdout.write(f"{arguments} is a shell builtin\n")
            else:
                for path in path_variable:
                    command_path = f"{path}/{arguments}"
                    exists = os.access(command_path, os.F_OK)
                    is_excecutable = os.access(command_path, os.X_OK)
                    if exists and is_excecutable:
                        sys.stdout.write(f"{arguments} is {command_path}\n")
                        break
                else:
                    sys.stdout.write(f"{arguments}: not found\n")
        else:
            sys.stdout.write(f"{command}: command not found\n")


if __name__ == "__main__":
    main()
