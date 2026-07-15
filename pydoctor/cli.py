import sys

from pydoctor.commands.scan import run_scan
from pydoctor.commands.score import run_score
from pydoctor.commands.report import run_report


def main():

    args = sys.argv[1:]


    if not args:

        print(
            """
🩺 PyDoctor

Usage:

pydoctor scan .
pydoctor score .
pydoctor report .

"""
        )

        return



    command = args[0]


    project_path = (
        args[1]
        if len(args) > 1
        else "."
    )



    if command == "scan":

        run_scan(project_path)



    elif command == "score":

        run_score(project_path)



    elif command == "report":

        run_report(project_path)



    else:

        print(
            f"Unknown command: {command}"
        )

        print(
            """
Available commands:

scan
score
report
"""
        )



if __name__ == "__main__":
    main()