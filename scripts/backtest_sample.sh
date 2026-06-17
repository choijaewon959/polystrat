#!/usr/bin/env bash
set -euo pipefail

polystrat backtest --strategy simple_edge --data data/sample/market_ticks.csv
