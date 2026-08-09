# Data Schemas & Demonstration Datasets

This directory contains data schemas and controlled demonstration datasets for EcoVerify.

## Structure
- `schemas/`: JSON Schema definitions (`claim.json`).
- `examples/`: Benchmark dataset (`demo_corpus.json`) used as a pre-indexed fallback corpus during live hackathon demonstrations.

## Fallback Corpus Policy
During live judging, if external public APIs (EPA ECHO, SEC EDGAR) experience latency or downtime, EcoVerify operates on `data/examples/demo_corpus.json` and clearly displays the UI badge: `DATA SOURCE: PRE-INDEXED DEMONSTRATION CORPUS` to maintain 100% disclosure honesty.
