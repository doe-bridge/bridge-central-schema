<a href="https://github.com/linkml/linkml-project-copier"><img src="https://img.shields.io/endpoint?url=https://raw.githubusercontent.com/copier-org/copier/master/img/badge/badge-grayscale-inverted-border-teal.json" alt="Copier Badge" style="max-width:100%;"/></a>

# bridge-central-schema

The central [LinkML](https://linkml.io) schema for BRIDGE, supporting harmonized
cross-BER data access. It defines shared base elements and composes domain
modules.

## Documentation Website

[https://doe-bridge.github.io/bridge-central-schema](https://doe-bridge.github.io/bridge-central-schema)

## Repository Structure

* [docs/](docs/) - mkdocs-managed documentation
  * [elements/](docs/elements/) - generated schema documentation
* [examples/](examples/) - Examples of using the schema
* [project/](project/) - project files (these files are auto-generated, do not edit)
* [src/](src/) - source files (edit these)
  * [bridge_central_schema](src/bridge_central_schema)
    * [schema/](src/bridge_central_schema/schema) -- LinkML schema
      (edit this)
    * [datamodel/](src/bridge_central_schema/datamodel) -- generated
      Python datamodel
* [tests/](tests/) - Python tests
  * [data/](tests/data) - Example data

## Main schema and mock Database container

`src/bridge_central_schema/schema/bridge_central_schema.yaml` is the main schema, and every generated artifact for deployment comes from it. `src/bridge_central_schema/schema/bridge_central_schema_container.yaml` imports the main schema plus `database.yaml`, which defines a `Database` class with one list of records per table (`sample_rows` and `measurement_rows`). The container file is used only by tests, by whole-file examples in `tests/data/container/` and for loading mock data before a real database exists. To remove it, delete `bridge_central_schema_container.yaml`, `database.yaml`, `tests/test_database.py` and `tests/data/container/`. The main schema does not change.

The container keeps only the `Database` class out of deployed artifacts. Tables for abstract classes and mixins, such as `Thing`, `Identified` and `Measurable`, are still generated from the main schema until a step before SQL generation makes a copy of the schema without abstract classes and mixins, because turning them off breaks foreign keys in LinkML's gen-sqltables: https://github.com/linkml/linkml/issues/4166

## Developer Tools

There are several pre-defined command-recipes available.
They are written for the command runner [just](https://github.com/casey/just/).
To list all pre-defined commands, run `just` or `just --list`.

## Credits

This project uses the template [linkml-project-copier](https://github.com/linkml/linkml-project-copier).
