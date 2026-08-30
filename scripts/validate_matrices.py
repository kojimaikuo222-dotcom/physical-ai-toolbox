from pathlib import Path

from physical_ai_toolbox.validation.matrix import load_hardware_matrix, load_software_matrix

root = Path(__file__).resolve().parents[1]
load_hardware_matrix(root / "docs" / "hardware-matrix.yaml")
print("hardware matrix: OK")
load_software_matrix(root / "docs" / "software-matrix.yaml")
print("software matrix: OK")
