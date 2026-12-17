"""Permette ``python -m boss_bench run <esperimenti.yaml>`` (come ``boss-bench``)."""

import sys

from boss_bench.application.cli import main

sys.exit(main())
