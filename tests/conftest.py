"""Test fixtures and mock manifest data."""

from __future__ import annotations

import pytest


@pytest.fixture
def mock_manifest():
    return {
        "schema_version": "1.0",
        "tool_id": "ligation-insert-ratio-calculator",
        "title": "Ligation Insert Ratio Calculator",
        "description": "Batch ligation calculator",
        "tags": ["cloning", "ligation"],
        "category": "cloning-pcr",
        "execution_mode": "sync",
        "estimated_runtime_sec": 1,
        "input": {
            "type": "object",
            "required": [
                "ligation_type",
                "calc_mode",
                "vector_size",
                "vector_concentration",
                "vector_mass",
                "reaction_volume_ul",
                "ligase_volume_ul",
                "buffer_fraction",
                "overage_mode",
                "inserts",
            ],
        },
        "output": {"type": "object"},
        "examples": [
            {
                "name": "sticky_3to1_batch",
                "input": {
                    "ligation_type": "sticky_end",
                    "calc_mode": "fixed_vector_mass",
                    "vector_size": 5000,
                    "vector_size_unit": "bp",
                    "vector_concentration": 50,
                    "vector_conc_unit": "ng_uL",
                    "vector_mass": 50,
                    "vector_mass_unit": "ng",
                    "reaction_volume_ul": 20,
                    "ligase_volume_ul": 1,
                    "buffer_fraction": 0.1,
                    "overage_mode": "percent_10",
                    "inserts": [
                        {
                            "id": "ins1",
                            "name": "Insert-A",
                            "size": 1500,
                            "size_unit": "bp",
                            "concentration": 20,
                            "conc_unit": "ng_uL",
                            "molar_ratio": 3,
                        }
                    ],
                },
                "output": {"rows": [{"insert_mass_ng": 45}]},
            },
            {
                "name": "insert_limited_mode",
                "input": {
                    "ligation_type": "blunt_end",
                    "calc_mode": "insert_limited",
                    "vector_size": 5,
                    "vector_size_unit": "kb",
                    "vector_concentration": 100,
                    "vector_conc_unit": "ng_uL",
                    "vector_mass": 50,
                    "vector_mass_unit": "ng",
                    "reaction_volume_ul": 10,
                    "ligase_volume_ul": 1,
                    "buffer_fraction": 0.1,
                    "overage_mode": "plus_one",
                    "inserts": [
                        {
                            "id": "ins1",
                            "name": "PCR-insert",
                            "size": 800,
                            "size_unit": "bp",
                            "concentration": 15,
                            "conc_unit": "ng_uL",
                            "molar_ratio": 5,
                            "insert_mass_ng": 30,
                        }
                    ],
                },
                "output": {"rows": [{"valid": True}]},
            },
        ],
    }


@pytest.fixture
def mock_run_response():
    return {
        "run_id": "run_test123",
        "status": "completed",
        "result": {
            "ligation_type": "sticky_end",
            "calc_mode": "fixed_vector_mass",
            "vector_bp": 5000,
            "vector_mass_ng": 50,
            "reaction_volume_ul": 20,
            "rows": [
                {
                    "id": "ins1",
                    "name": "Insert-A",
                    "size_bp": 1500,
                    "molar_ratio": 3,
                    "insert_mass_ng": 45,
                    "insert_volume_ul": 2.25,
                    "water_volume_ul": 14.75,
                }
            ],
            "master_mix": {
                "vector_vol_ul": 1,
                "buffer_vol_ul": 2,
                "ligase_vol_ul": 1,
            },
            "global_warnings": [],
            "has_blocking_errors": False,
        },
        "error": None,
        "result_url": "https://tools.pepkio.com/api/tools/v1/runs/run_test123",
        "permalink": "https://tools.pepkio.com/r/run_test123",
    }
