#!/bin/bash

cd "$(dirname "$0")"

echo "================================="
echo "       FORGE 4.0 STARTING"
echo "================================="

# Activate virtual environment
source forge_env/bin/activate

# Start FORGE 4.0
streamlit run app.py
