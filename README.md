# Pepkio Ligation Insert Ratio Calculator

Python client and CLI for the Pepkio `ligation-insert-ratio-calculator` REST API.

Batch ligation calculator with vector:insert molar ratios, per-reaction pipetting volumes, pooled master mix recipes, and kit-matched incubation guidance.

## Quick Start

```python
from pepkio_ligation_insert_ratio_calculator import PepkioClient

client = PepkioClient(api_key="your_api_key")
manifest = client.get_manifest()

input_data = client.get_example_input("sticky_3to1_batch")
result = client.run(input_data)
print(result.result)
```

## CLI Usage

```bash
pepkio-ligation-insert-ratio-calculator manifest
pepkio-ligation-insert-ratio-calculator run --example sticky_3to1_batch
```
