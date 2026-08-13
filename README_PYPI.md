# Pepkio Ligation Insert Ratio Calculator

Python client for the Pepkio `ligation-insert-ratio-calculator` REST API.

Batch ligation calculator with vector:insert molar ratios, per-reaction pipetting volumes, pooled master mix recipes, and kit-matched incubation guidance.

## Installation

```bash
pip install pepkio-ligation-insert-ratio-calculator
```

## Environment Variables

- `PEPKIO_API_KEY`: Pepkio API key (tools:run scope)
- `PEPKIO_API_BASE_URL`: Tools API base URL (default: `https://tools.pepkio.com`)

## Python API

```python
from pepkio_ligation_insert_ratio_calculator import PepkioClient

client = PepkioClient()

# Get tool manifest
manifest = client.get_manifest()

# Run using manifest example
input_data = client.get_example_input("sticky_3to1_batch")
result = client.run(input_data)

print(f"Status: {result.status}")
print(f"Run ID: {result.run_id}")
print(f"Result: {result.result}")
```

## CLI

```bash
# View manifest
pepkio-ligation-insert-ratio-calculator manifest

# Run example
pepkio-ligation-insert-ratio-calculator run --example sticky_3to1_batch

# Run custom JSON
pepkio-ligation-insert-ratio-calculator run --input-json '{"ligation_type":"sticky_end", ...}'
```
