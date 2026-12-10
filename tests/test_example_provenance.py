"""Every example file says where its values came from.

A valid example's header comment names a public source URL, or names another
example file it was derived from. An invalid example's header names the valid
file it was derived from, or says it is synthetic. The test reads only the
leading comment lines and makes no network requests. Whether the URLs resolve
is checked by hand, not here.
"""

import re
import unittest
from pathlib import Path

DATA = Path(__file__).parent / "data"
VALID_DIRS = [DATA / "valid", DATA / "container" / "valid"]
INVALID_DIRS = [DATA / "invalid", DATA / "container" / "invalid"]

URL = re.compile(r"https?://\S+")
EXAMPLE_FILE = re.compile(r"\b([A-Z][A-Za-z]*-[\w.-]+?\.yaml)\b")
SYNTHETIC = re.compile(r"\bsynthetic\b", re.IGNORECASE)

# Valid examples whose source has no public URL yet. Each entry says why.
# The test fails if a listed file gains a URL, so the list only shrinks.
NO_PUBLIC_SOURCE = {
    "Measurement-001.yaml": "NMDC hackathon export nmdc_quantity_values_2026-09-30.tsv, not published",
    "Measurement-002.yaml": "NMDC hackathon export nmdc_quantity_values_2026-09-30.tsv, not published",
    "Measurement-003.yaml": "NMDC hackathon export nmdc_quantity_values_2026-09-30.tsv, not published",
    "Measurement-005.yaml": "GOLD hackathon export gold_dsi_organism_measurements.csv, not published",
    "Measurement-006.yaml": "GOLD hackathon export gold_dsi_organism_measurements.csv, not published",
    "Measurement-009.yaml": "GOLD hackathon export gold_dsi_organism_measurements.csv, not published",
    "Measurement-010.yaml": "GOLD hackathon export gold_dsi_organism_measurements.csv, not published",
    "Measurement-011.yaml": "GOLD hackathon export gold_dsi_organism_measurements.csv, not published",
    "Measurement-013.yaml": "GOLD hackathon export gold_dsi_organism_measurements.csv, not published",
    "Measurement-014.yaml": "EMSL MONet monet_processed_data.parquet, no URL given",
    "Measurement-015.yaml": "EMSL MONet monet_processed_data.parquet, no URL given",
    "Measurement-016.yaml": "ORNL APPL observations.csv, no URL given",
    "Measurement-017.yaml": "ORNL APPL environment_parameters.csv, no URL given",
    "Measurement-018.yaml": "carried over from the 0.2.0 example",
    "Measurement-019.yaml": "carried over from the 0.2.0 example",
    "Measurement-020.yaml": "same content as the MIxS misc_param example, no URL given",
    "Measurement-021.yaml": "illustrative, not from a source record",
    "Measurement-023.yaml": "illustrative, not from a source record",
    "Measurement-025.yaml": "illustrative, not from a source record",
    "Measurement-026.yaml": "illustrative, not from a source record",
    # PR #43: illustrative ESS-DIVE-shaped rows with fake identifiers, from
    # the CSVs in examples/; no public source record.
    "Measurement-ESSDIVE-sample-flagged.yaml": "examples/essdive_sample_measurements.csv, illustrative (PR #43)",
    "Measurement-ESSDIVE-sample-missing.yaml": "examples/essdive_sample_measurements.csv, illustrative (PR #43)",
    "Measurement-ESSDIVE-sample-numeric.yaml": "examples/essdive_sample_measurements.csv, illustrative (PR #43)",
    "Measurement-ESSDIVE-sample-repeat.yaml": "examples/essdive_sample_measurements.csv, illustrative (PR #43)",
    "Measurement-ESSDIVE-sensor-flagged.yaml": "examples/essdive_sensor_measurements.csv, illustrative (PR #43)",
    "Measurement-ESSDIVE-sensor-missing.yaml": "examples/essdive_sensor_measurements.csv, illustrative (PR #43)",
    "Measurement-ESSDIVE-sensor-streamflow.yaml": "examples/essdive_sensor_measurements.csv, illustrative (PR #43)",
    "Measurement-ESSDIVE-sensor-temperature.yaml": "examples/essdive_sensor_measurements.csv, illustrative (PR #43)",
}


def header(path: Path) -> str:
    """Return the comment lines at the top of a YAML file."""
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("#"):
            break
        lines.append(line)
    return "\n".join(lines)


def examples(dirs):
    return sorted(p for d in dirs for p in d.glob("*.yaml"))


def valid_names():
    return {p.name for p in examples(VALID_DIRS)}


def named_examples(text: str, own_name: str = ""):
    """Example files named in a header that exist in a valid folder."""
    known = valid_names()
    return {n for n in EXAMPLE_FILE.findall(text) if n in known and n != own_name}


class TestExampleProvenance(unittest.TestCase):
    def test_folders_have_examples(self):
        for d in VALID_DIRS + INVALID_DIRS:
            with self.subTest(folder=str(d)):
                self.assertTrue(examples([d]), f"no examples in {d}")

    def test_valid_examples_name_a_source(self):
        for path in examples(VALID_DIRS):
            if path.name in NO_PUBLIC_SOURCE:
                continue
            text = header(path)
            with self.subTest(example=str(path.relative_to(DATA))):
                self.assertTrue(
                    URL.search(text) or named_examples(text, path.name),
                    "header names no public source URL and no example file it was derived from",
                )

    def test_no_public_source_list_is_current(self):
        valid = {p.name: p for p in examples(VALID_DIRS)}
        for name in NO_PUBLIC_SOURCE:
            with self.subTest(example=name):
                self.assertIn(name, valid, "listed file does not exist")
                self.assertIsNone(
                    URL.search(header(valid[name])),
                    "header now has a URL, so remove the file from NO_PUBLIC_SOURCE",
                )

    def test_invalid_examples_name_their_origin(self):
        for path in examples(INVALID_DIRS):
            text = header(path)
            with self.subTest(example=str(path.relative_to(DATA))):
                self.assertTrue(
                    SYNTHETIC.search(text) or named_examples(text) or URL.search(text),
                    "header names no valid example it was derived from and does not say it is synthetic",
                )


if __name__ == "__main__":
    unittest.main()
