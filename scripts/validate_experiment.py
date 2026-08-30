import argparse
from pathlib import Path

from physical_ai_toolbox.validation.experiment import validate_experiment_file

parser = argparse.ArgumentParser()
parser.add_argument("path", type=Path)
args = parser.parse_args()
validate_experiment_file(args.path)
print(f"experiment: OK ({args.path})")
