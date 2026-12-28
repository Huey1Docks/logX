from logic import create_task
import readline
import argparse


def main():
    parser = argparse.ArgumentParser(description="task appender")

    # Define Tasks
    parser.add_argument("-t", "--name", type=str, help="task name to be added")

    # WIP
    # parser.add_argument("-s", action="stats", help="shows stats for all time")

    args = parser.parse_args()
    test1 = create_task(args.name)
    return


if __name__ == "__main__":
    main()
