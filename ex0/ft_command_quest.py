import sys


def ft_command_quest() -> None:
    args_num = 1
    print("=== Comand Quest ===")
    print("Program name: ", sys.argv[0])
    if len(sys.argv) > 1:
        print("Arguments recieved: ", len(sys.argv) - 1)
        i = 1
        while i < len(sys.argv):
            print("Argument ", args_num, ": ", sys.argv[i])
            args_num += 1
            i += 1
    else:
        print("No arguments Provided")
    return (print("Total arguments: ", len(sys.argv)))


if __name__ == "__main__":
    ft_command_quest()
