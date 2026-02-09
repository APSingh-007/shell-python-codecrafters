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
            if arguments in SYSTEM_BUILTIN:
                sys.stdout.write(f"{arguments} is a shell builtin\n")
            else:
                sys.stdout.write(f"{arguments}: not found\n")
        else:
            sys.stdout.write(f"{command}: command not found\n")


if __name__ == "__main__":
    main()
