# Operating Systems Memory Simulations

Python utilities recovered from 2024 operating-systems coursework. They explore
page replacement, virtual-to-physical address translation, and paging costs
through interactive, step-by-step output.

## Programs

| Script | Purpose |
| --- | --- |
| `FifoLruOptimal.py` | Compare FIFO, LRU, and optimal page-replacement fault counts |
| `PageFrameHexadecimal.py` | Translate hexadecimal addresses and assign free frames on faults |
| `MemoryAccessTime.py` | Calculate effective access time for the script's demand-paging model |
| `MaxAcceptablePageFaultRate.py` | Estimate a maximum page-fault rate from timing assumptions |

Requires Python 3; there are no third-party dependencies. Run scripts directly:

```sh
python3 FifoLruOptimal.py
python3 PageFrameHexadecimal.py
```

The first program accepts a count of reference strings, each comma-separated
string, and a positive frame count. Press Enter before each algorithm. A sample
session can be supplied without manual entry:

```sh
python3 FifoLruOptimal.py < examples/page_replacement_input.txt
```

For the sample sequence with three frames, expected faults are FIFO **10**,
LRU **9**, and optimal **7**. Optimal replacement uses knowledge of future
references and serves as a comparison baseline rather than a real online policy.

## Scope and assumptions

The recovered implementations are preserved. Use valid numeric input, positive
frame/page sizes, nonnegative addresses, and a consistent page table. Several
interactive scripts do not fully validate invalid values. The address tool
allocates from a supplied free-frame list and does not perform page eviction.
Two computed page/frame-count variables in that script are unused and use a
bit-length expression that should not be treated as a general sizing formula.

Timing tools use the assumptions encoded in their formulas; the fault-rate
calculator is an approximation that divides the excess access budget by the
weighted service time. They are educational models, not measurements of a live
operating system. See [source notes](SOURCE_NOTES.md) for provenance.
