from src.logic import create_task
from pathlib import Path
import readline
import argparse

BASE = Path(__file__).parent
PATH = BASE / "stats.json"


def main():
    parser = argparse.ArgumentParser(description="task appender")

    # Define Tasks
    parser.add_argument("-t", "--name", type=str, help="task name to be added")

    # WIP
    # parser.add_argument("-s", action="stats", help="shows stats for all time")

    args = parser.parse_args()
    test1 = create_task(PATH, args.name)
    return


if __name__ == "__main__":
    main()
