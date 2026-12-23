"""Checks on the mock Database container, its examples, and the main schema.

The Database class holds one list of records per table. It exists only for
whole-file examples, tests and mock loading, so it lives in database.yaml,
which only bridge_central_schema_container.yaml imports. The main schema,
bridge_central_schema.yaml, must stay free of it, so that gen-sqlddl on the main
schema makes no Database table.
"""

import re
import sqlite3
from pathlib import Path

import pytest
import yaml
from linkml.generators.pythongen import PythonGenerator
from linkml.generators.sqltablegen import SQLTableGenerator
from linkml.validator import Validator
from linkml.validator.plugins import JsonschemaValidationPlugin
from linkml_runtime import SchemaView
from linkml_runtime.loaders import yaml_loader

SCHEMA_DIR = Path(__file__).resolve().parent.parent / "src" / "bridge_central_schema" / "schema"
MAIN_SCHEMA = SCHEMA_DIR / "bridge_central_schema.yaml"
CONTAINER_SCHEMA = SCHEMA_DIR / "bridge_central_schema_container.yaml"
DATA = Path(__file__).resolve().parent / "data"
CONTAINER_DATA = DATA / "container"
VALID_CONTAINER_FILES = sorted((CONTAINER_DATA / "valid").glob("*.yaml"))
INVALID_CONTAINER_FILES = sorted((CONTAINER_DATA / "invalid").glob("*.yaml"))

# Each Database list slot and the class whose single-record examples in
# tests/data/valid its rows must match.
ROWS_SLOT_CLASS = {
    "sample_rows": "Sample",
    "measurement_rows": "Measurement",
    "phenotypic_measurement_rows": "PhenotypicMeasurement",
    "credit_metadata_rows": "CreditMetadata",
    "person_rows": "Person",
    "organization_rows": "Organization",
    "software_agent_rows": "SoftwareAgent",
    "contributor_role_rows": "ContributorRoles",
    "software_agent_rows": "SoftwareAgent",
    "attribute_rows": "Attribute",
    "ncbi_taxon_rows": "NCBITaxon",
    "taxon_name_rows": "TaxonName",
    "strain_rows": "Strain",
    "genotype_rows": "Genotype",
    "variant_rows": "Variant",
    "genotype_variant_association_rows": "GenotypeVariantAssociation",
    "contig_collection_rows": "ContigCollection",
    "contig_rows": "Contig",
    "feature_rows": "SequenceFeature",
    "mat_process_rows": "MaterialTransformationProcess",
    "data_generation_rows": "DataGenerationProcess",
    "data_transformation_rows": "DataTransformationProcess",
    "research_project_rows": "ResearchProject",
    "physical_feature_rows": "PhysicalFeature",
    "cross_reference_association_rows": "CrossReferenceAssociation",
    "experiment_rows": "Experiment",
    "experimental_factor_rows": "ExperimentalFactor",
    "treatment_group_rows": "TreatmentGroup",
    "treatment_group_factor_value_association_rows": "TreatmentGroupFactorValueAssociation",
    "dataset_rows": "Dataset",
    "dataset_research_project_association_rows": "DatasetResearchProjectAssociation",
    "dataset_variable_measured_association_rows": "DatasetVariableMeasuredAssociation",
}
# The list slots whose rows must each equal a single-record example in
# tests/data/valid. The feature model examples are whole files that cite their
# sources in their own comments, so their rows are not repeated there.
ROWS_SLOT_CLASS_WITH_SINGLE_RECORD_EXAMPLES = {
    "sample_rows": "Sample",
    "measurement_rows": "Measurement",
    "phenotypic_measurement_rows": "PhenotypicMeasurement",
    "attribute_rows": "Attribute",
    "dataset_rows": "Dataset",
    "research_project_rows": "ResearchProject",
    "dataset_research_project_association_rows": "DatasetResearchProjectAssociation",
    "dataset_variable_measured_association_rows": "DatasetVariableMeasuredAssociation",
    "ncbi_taxon_rows": "NCBITaxon",
    "taxon_name_rows": "TaxonName",
    "strain_rows": "Strain",
    "genotype_rows": "Genotype",
    "variant_rows": "Variant",
    "genotype_variant_association_rows": "GenotypeVariantAssociation",
    "experiment_rows": "Experiment",
}


def closed_validator(schema: Path) -> Validator:
    """A validator that also rejects slots the class does not have."""
    return Validator(str(schema), validation_plugins=[JsonschemaValidationPlugin(closed=True)])


MAIN_VALIDATOR = closed_validator(MAIN_SCHEMA)
CONTAINER_VALIDATOR = closed_validator(CONTAINER_SCHEMA)


def table_names(ddl: str) -> list[str]:
    return re.findall(r'CREATE TABLE "?(\w+)"?', ddl)


@pytest.fixture(scope="module")
def main_view():
    return SchemaView(str(MAIN_SCHEMA))


@pytest.fixture(scope="module")
def container_view():
    return SchemaView(str(CONTAINER_SCHEMA))


@pytest.fixture(scope="module")
def main_ddl():
    return SQLTableGenerator(str(MAIN_SCHEMA)).serialize()


@pytest.fixture(scope="module")
def container_ddl():
    return SQLTableGenerator(str(CONTAINER_SCHEMA)).serialize()


# (a) The SQL generated from the main schema has no container and no NamedThing.


def test_main_schema_sql_has_no_database_table(main_ddl):
    tables = table_names(main_ddl)
    assert tables, "gen-sqlddl made no tables, so this test would pass for the wrong reason"
    assert "Database" not in tables
    assert "Database_id" not in main_ddl


def test_main_schema_sql_has_no_namedthing_table(main_ddl):
    assert "NamedThing" not in table_names(main_ddl)


def test_container_schema_sql_has_the_database_table(container_ddl):
    """Shows that the main schema checks would catch a Database table."""
    assert "Database" in table_names(container_ddl)
    assert "Database_id" in container_ddl


# (b) The main schema has no tree_root class and does not import database.yaml.


def test_main_schema_has_no_tree_root(main_view):
    assert [c.name for c in main_view.all_classes().values() if c.tree_root] == []


def test_main_schema_does_not_import_database(main_view):
    assert "database" not in main_view.imports_closure()
    assert "Database" not in main_view.all_classes()


def test_database_is_the_only_tree_root_in_the_container(container_view):
    assert [c.name for c in container_view.all_classes().values() if c.tree_root] == ["Database"]


# Identified classes that deliberately have no Database list, each with the
# reason. Add a class here only when its rows never stand alone in a container
# example, and remove it when that changes.
# FundingReference and PermanentID stay nested in CreditMetadata until the
# credit classes are flattened, which
# https://github.com/doe-bridge/bridge-central-schema/issues/125 waits on.
NO_DATABASE_LIST = {
    "FundingReference": "inlined in the funding_references slot of CreditMetadata until the credit classes are flattened",
    "PermanentID": "inlined in the related_identifiers slot of CreditMetadata until the credit classes are flattened",
}


def identified_classes_without_a_list(container_view):
    """Concrete classes with an identifier slot that no Database list ranges over.

    Abstract classes and mixins are skipped, because they never become rows of
    their own. Classes with no identifier are skipped, because their records
    only appear inlined in another record, as FeatureLocation does."""
    listed = {container_view.induced_slot(s, "Database").range for s in container_view.class_slots("Database")}
    missing = set()
    for name, cls in container_view.all_classes().items():
        if cls.abstract or cls.mixin or name == "Database":
            continue
        if any(container_view.induced_slot(s, name).identifier for s in container_view.class_slots(name)):
            if name not in listed:
                missing.add(name)
    return missing


def test_every_identified_class_has_a_database_list(container_view):
    """A class whose records have their own id can be the range of a slot, and
    gen-sqltables then makes that slot a foreign key. Without a Database list
    for the class, no container example can hold the rows the key points at."""
    missing = identified_classes_without_a_list(container_view) - set(NO_DATABASE_LIST)
    assert not missing, f"identified classes with no Database list and no listed reason: {sorted(missing)}"


def test_no_database_list_exceptions_are_current(container_view):
    """Each exception names a class that exists and still has no list."""
    still_needed = identified_classes_without_a_list(container_view)
    stale = sorted(name for name in NO_DATABASE_LIST if name not in still_needed)
    assert not stale, f"remove these from NO_DATABASE_LIST: {stale}"


def test_database_rows_slots(container_view):
    slots = container_view.class_slots("Database")
    assert sorted(slots) == sorted(ROWS_SLOT_CLASS)
    for name in slots:
        slot = container_view.induced_slot(name, "Database")
        assert slot.range == ROWS_SLOT_CLASS[name], name
        assert slot.multivalued and slot.inlined and slot.inlined_as_list, name


# (c) The container schema accepts the valid Database examples and rejects the invalid ones.


@pytest.fixture(scope="module")
def container_python():
    return PythonGenerator(str(CONTAINER_SCHEMA)).compile_module()


def container_problems(path: Path, container_python) -> list[str]:
    """Validate a Database document against the container schema, then load it
    with the generated Python classes, which also reject a repeated id."""
    instance = yaml.safe_load(path.read_text())
    problems = [r.message for r in CONTAINER_VALIDATOR.validate(instance, "Database").results]
    if not problems:
        try:
            yaml_loader.load(str(path), target_class=container_python.Database)
        except Exception as error:  # the loader raises ValueError and others
            problems.append(f"{type(error).__name__}: {error}")
    return problems


def test_container_examples_exist():
    assert VALID_CONTAINER_FILES and INVALID_CONTAINER_FILES


@pytest.mark.parametrize("path", VALID_CONTAINER_FILES, ids=lambda p: p.name)
def test_valid_container_example(path, container_python):
    assert container_problems(path, container_python) == []


@pytest.mark.parametrize("path", INVALID_CONTAINER_FILES, ids=lambda p: p.name)
def test_invalid_container_example(path, container_python):
    assert container_problems(path, container_python) != []


@pytest.mark.parametrize("path", INVALID_CONTAINER_FILES, ids=lambda p: p.name)
def test_invalid_container_example_fails_for_one_reason(path, container_python):
    """CONTRIBUTING.md asks that each invalid example be invalid for one single reason."""
    found = container_problems(path, container_python)
    assert len(found) == 1, found


def test_strand_word_form_fails_on_strand(container_python):
    """The Club Lake 6 counter-example fails because StrandEnum does not take the word plus."""
    found = container_problems(CONTAINER_DATA / "invalid" / "Database-strand-word-form.yaml", container_python)
    assert found == ["'plus' is not one of ['+', '-', '.', '?'] in /feature_rows/0/strand"]


def test_invalid_method_fails_on_method(container_python):
    """The invalid-method counter-example fails because MethodEnum spells SUPERFAMILY as supfam, not superfamily."""
    found = container_problems(CONTAINER_DATA / "invalid" / "Database-invalid-method.yaml", container_python)
    assert found == [
        "'superfamily' is not one of ['pfam', 'cog', 'tigrfam', 'smart', 'supfam', 'cath_funfam', 'ko_ec', 'tmhmm', 'signalp'] in /feature_rows/0/method"
    ]


def test_main_schema_sql_has_dataset_table(main_ddl):
    """Dataset metadata is a concrete entity with its own deployed table."""
    assert "Dataset" in table_names(main_ddl)


DATASET_PROJECT_EXAMPLE = CONTAINER_DATA / "valid" / "Database-dataset-research-project.yaml"
ASSOCIATION_INSERT = (
    'INSERT INTO "DatasetResearchProjectAssociation" (dataset, research_project) VALUES (?, ?)'
)
VARIABLE_ASSOCIATION_INSERT = (
    'INSERT INTO "DatasetVariableMeasuredAssociation" (dataset, variable_measured) VALUES (?, ?)'
)


@pytest.fixture(scope="module")
def dataset_project_example():
    return yaml.safe_load(DATASET_PROJECT_EXAMPLE.read_text())


@pytest.fixture
def dataset_project_db(main_ddl, dataset_project_example):
    """Use the actual generated DDL with foreign keys enforced."""
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("PRAGMA foreign_keys = ON")
        connection.executescript(main_ddl)
        connection.executemany(
            'INSERT INTO "Dataset" (id, name) VALUES (?, ?)',
            [(row["id"], row["name"]) for row in dataset_project_example["dataset_rows"]],
        )
        connection.executemany(
            'INSERT INTO "ResearchProject" (id, name) VALUES (?, ?)',
            [(row["id"], row["name"]) for row in dataset_project_example["research_project_rows"]],
        )
        yield connection
    finally:
        connection.close()


def test_dataset_project_many_to_many_links(dataset_project_db, dataset_project_example):
    pairs = [
        (row["dataset"], row["research_project"])
        for row in dataset_project_example["dataset_research_project_association_rows"]
    ]
    dataset_project_db.executemany(ASSOCIATION_INSERT, pairs)
    stored = dataset_project_db.execute(
        'SELECT dataset, research_project FROM "DatasetResearchProjectAssociation"'
    ).fetchall()
    assert sorted(stored) == sorted(pairs)
    assert len(stored) == 3
    assert len({dataset for dataset, _ in stored}) == 2
    assert len({project for _, project in stored}) == 2


def test_dataset_project_duplicate_pair_is_rejected(dataset_project_db, dataset_project_example):
    row = dataset_project_example["dataset_research_project_association_rows"][0]
    pair = (row["dataset"], row["research_project"])
    dataset_project_db.execute(ASSOCIATION_INSERT, pair)
    with pytest.raises(sqlite3.IntegrityError, match="UNIQUE constraint failed"):
        dataset_project_db.execute(ASSOCIATION_INSERT, pair)


@pytest.mark.parametrize("missing_endpoint", ["dataset", "research_project"])
def test_dataset_project_dangling_reference_is_rejected(
    dataset_project_db, dataset_project_example, missing_endpoint
):
    row = dict(dataset_project_example["dataset_research_project_association_rows"][0])
    row[missing_endpoint] = "urn:uuid:c8a56fd2-a018-48b5-9e2a-c9cfd40346db"
    with pytest.raises(sqlite3.IntegrityError, match="FOREIGN KEY constraint failed"):
        dataset_project_db.execute(ASSOCIATION_INSERT, (row["dataset"], row["research_project"]))


def test_dataset_project_endpoint_columns_are_text_foreign_keys(dataset_project_db):
    columns = {
        row[1]: row for row in dataset_project_db.execute('PRAGMA table_info("DatasetResearchProjectAssociation")')
    }
    for name in ("dataset", "research_project"):
        assert columns[name][2] == "TEXT"
        assert columns[name][3] == 1  # NOT NULL
    targets = {
        (row[3], row[2], row[4])
        for row in dataset_project_db.execute('PRAGMA foreign_key_list("DatasetResearchProjectAssociation")')
    }
    assert targets == {("dataset", "Dataset", "id"), ("research_project", "ResearchProject", "id")}


def test_dataset_rejects_legacy_associated_studies():
    dataset = yaml.safe_load((DATA / "valid" / "Dataset-001.yaml").read_text())
    dataset["associated_studies"] = ["urn:uuid:b8400b98-57d9-4200-99b2-c169e7d437b4"]
    found = MAIN_VALIDATOR.validate(dataset, "Dataset").results
    assert len(found) == 1
    assert "associated_studies" in found[0].message


def test_dataset_variable_many_to_many_links(dataset_project_db, dataset_project_example):
    pairs = [
        (row["dataset"], row["variable_measured"])
        for row in dataset_project_example["dataset_variable_measured_association_rows"]
    ]
    dataset_project_db.executemany(VARIABLE_ASSOCIATION_INSERT, pairs)
    stored = dataset_project_db.execute(
        'SELECT dataset, variable_measured FROM "DatasetVariableMeasuredAssociation"'
    ).fetchall()
    assert sorted(stored) == sorted(pairs)
    assert len(stored) == 3
    assert len({dataset for dataset, _ in stored}) == 2
    assert len({variable for _, variable in stored}) == 2


def test_dataset_variable_duplicate_pair_is_rejected(dataset_project_db, dataset_project_example):
    row = dataset_project_example["dataset_variable_measured_association_rows"][0]
    pair = (row["dataset"], row["variable_measured"])
    dataset_project_db.execute(VARIABLE_ASSOCIATION_INSERT, pair)
    with pytest.raises(sqlite3.IntegrityError, match="UNIQUE constraint failed"):
        dataset_project_db.execute(VARIABLE_ASSOCIATION_INSERT, pair)


def test_dataset_variable_dangling_dataset_is_rejected(dataset_project_db):
    with pytest.raises(sqlite3.IntegrityError, match="FOREIGN KEY constraint failed"):
        dataset_project_db.execute(
            VARIABLE_ASSOCIATION_INSERT,
            ("urn:uuid:c8a56fd2-a018-48b5-9e2a-c9cfd40346db", "bridge_property:ph"),
        )


def test_dataset_variable_endpoint_columns(dataset_project_db):
    columns = {
        row[1]: row for row in dataset_project_db.execute('PRAGMA table_info("DatasetVariableMeasuredAssociation")')
    }
    for name in ("dataset", "variable_measured"):
        assert columns[name][2] == "TEXT"
        assert columns[name][3] == 1  # NOT NULL
    targets = {
        (row[3], row[2], row[4])
        for row in dataset_project_db.execute('PRAGMA foreign_key_list("DatasetVariableMeasuredAssociation")')
    }
    assert targets == {("dataset", "Dataset", "id")}


def test_dataset_rejects_legacy_variable_measured():
    dataset = yaml.safe_load((DATA / "valid" / "Dataset-001.yaml").read_text())
    dataset["variable_measured"] = ["bridge_property:soil_organic_carbon_content"]
    found = MAIN_VALIDATOR.validate(dataset, "Dataset").results
    assert len(found) == 1
    assert "variable_measured" in found[0].message


@pytest.mark.parametrize("path", VALID_CONTAINER_FILES, ids=lambda p: p.name)
def test_valid_container_rows_are_existing_examples(path):
    """Every row must equal a single-record example in tests/data/valid, so a
    Database example holds only records whose sources are already cited. An
    Attribute row that names a record in the same file is exempt: that record's
    row already cites the source."""
    document = yaml.safe_load(path.read_text())
    record_ids = {r["id"] for r in document.get("sample_rows") or []}
    record_ids |= {f["feature_id"] for f in document.get("feature_rows") or []}
    for slot, class_name in ROWS_SLOT_CLASS_WITH_SINGLE_RECORD_EXAMPLES.items():
        known = [yaml.safe_load(p.read_text()) for p in sorted((DATA / "valid").glob(f"{class_name}-*.yaml"))]
        for row in document.get(slot) or []:
            if slot == "attribute_rows" and row.get("feature_of_interest") in record_ids:
                continue
            assert row in known, f"{slot} row is not in tests/data/valid: {row}"


def test_sample_and_its_treatment_group_name_the_same_experiment():
    """The treatment_group slot comment in experimental_design.yaml promises
    this container query: when a sample and its treatment group both state an
    experiment, they must name the same one, because the schema cannot say so."""
    checked = 0
    for path in VALID_CONTAINER_FILES:
        document = yaml.safe_load(path.read_text())
        group_experiments = {
            g["id"]: g.get("part_of_experiment") for g in document.get("treatment_group_rows") or []
        }
        for sample in document.get("sample_rows") or []:
            if sample.get("treatment_group") is None:
                continue
            group_experiment = group_experiments.get(sample["treatment_group"])
            sample_experiment = sample.get("part_of_experiment")
            if group_experiment is None or sample_experiment is None:
                continue
            checked += 1
            assert sample_experiment == group_experiment, (path.name, sample["id"])
    assert checked, "No valid Database example has a sample and group that both state an experiment"


def test_valid_container_measurement_targets_a_sample_in_the_file():
    for path in VALID_CONTAINER_FILES:
        document = yaml.safe_load(path.read_text())
        sample_ids = {s["id"] for s in document.get("sample_rows") or []}
        targets = {m.get("feature_of_interest") for m in document.get("measurement_rows") or []}
        if sample_ids & targets:
            return
    pytest.fail("No valid Database example has a measurement whose target is one of its samples")


# (d) Identifiers: Sample requires id through Identified, and Measurement has none.

SAMPLE_EXAMPLE = DATA / "valid" / "Sample-wyoming-soil.yaml"
MEASUREMENT_EXAMPLE = DATA / "valid" / "Measurement-003.yaml"


def test_sample_takes_a_required_id_from_identified(main_view):
    assert "Identified" in main_view.get_class("Sample").mixins
    id_slot = main_view.induced_slot("id", "Sample")
    assert id_slot.identifier and id_slot.required


def test_sample_without_id_is_rejected():
    sample = yaml.safe_load(SAMPLE_EXAMPLE.read_text())
    assert MAIN_VALIDATOR.validate(sample, "Sample").results == []
    del sample["id"]
    assert MAIN_VALIDATOR.validate(sample, "Sample").results != []


def test_measurement_with_id_is_rejected():
    measurement = yaml.safe_load(MEASUREMENT_EXAMPLE.read_text())
    assert MAIN_VALIDATOR.validate(measurement, "Measurement").results == []
    measurement["id"] = measurement["feature_of_interest"]
    assert MAIN_VALIDATOR.validate(measurement, "Measurement").results != []
