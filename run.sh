#!/bin/sh
set -e
nice -n 10 python3 code/solve.py
nice -n 10 python3 code/verify.py
