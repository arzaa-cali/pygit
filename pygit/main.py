import sys
import os

def cmd_init(args):
    print("Initializing a new pygit repository...", args)

def main():
    os.system('clear')
    print("Welcome to pygit!")
    argv = sys.argv[1:]

    command = argv[0]
    args = argv[1:]

    if command == 'init':
        cmd_init(args)
    else:
        print(f"Unknown command: {command}")


if __name__ == '__main__':
    main()