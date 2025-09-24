#!/bin/bash
set -e

echo "Collecting tweets..."
python data_collection/collect.py

echo "Processing data..."
python data_processing/process.py

echo "Saving data..."
python storage/save.py

echo "Analyzing data..."
python analysis/analyze.py
