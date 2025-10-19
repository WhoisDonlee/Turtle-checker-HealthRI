# Turtle-checker

A python tool for validating Turtle (.ttl) files. 

## Features

- Parse and validate Turtle files
- Validate against multiple domains/types
- Clean user interface with a clear validation report

## Installation

Clone the repository and install the dependencies:
``` shell
pip install -r requirements.txt
```

Enable the `turtle-checker` command
``` shell
pip install -e .
```


# Run

``` shell
turtle-check <file.ttl> --domain <domain --type 
```

or run the module:
``` shell
python -m src.main
```

## Example

Success case - HealthRI data:
``` shell
turlte-checker tests/data/valid_healthri.ttl --domain healthri --type v2.0.0
```

Fail case - HealthRI data:
``` shell
turlte-checker tests/data/invalid_healthri.ttl --domain healthri --type v2.0.0
```

Success case - dcat-ap data:
``` shell
turlte-checker tests/data/valid_dcat_ap.ttl --domain dcat-ap --type v3.Full1
```

Fail case - HealthRI data:
``` shell
turlte-checker tests/data/invalid_dcat_ap.ttl --domain dcat-ap --type v3.Full1
```
