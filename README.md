# Operating Systems Memory Simulations

Python programs for exploring page replacement, virtual memory, and paging
costs. Each program walks through its calculations or memory changes so the
results are easy to follow.

Built while studying operating systems in 2024.

## Programs

| Script | What it does |
| --- | --- |
| `FifoLruOptimal.py` | Compares FIFO, LRU, and optimal page replacement |
| `PageFrameHexadecimal.py` | Translates virtual addresses and assigns free frames on page faults |
| `MemoryAccessTime.py` | Calculates effective memory access time |
| `MaxAcceptablePageFaultRate.py` | Estimates a page-fault rate from an access-time budget |

## Run

Requires Python 3 with no additional packages.

```sh
python3 FifoLruOptimal.py
python3 PageFrameHexadecimal.py
python3 MemoryAccessTime.py
python3 MaxAcceptablePageFaultRate.py
```

Follow the prompts to enter reference strings, frame counts, addresses, or
timing values. The page-replacement program pauses before each algorithm to
let you compare the steps.

## Page-replacement example

```sh
python3 FifoLruOptimal.py < examples/page_replacement_input.txt
```

The sample uses the sequence `7,0,1,2,0,3,0,4,2,3,0,3,2` with three frames:

| Algorithm | Page faults |
| --- | --- |
| FIFO | 10 |
| LRU | 9 |
| Optimal | 7 |

Optimal replacement looks ahead at future references and provides a baseline
for comparing the other policies.

Use positive frame/page sizes and consistent page-table entries. See
[implementation notes](SOURCE_NOTES.md) for the address and timing models.

## Sample output

The page-replacement sample finishes with these fault totals (with each
algorithm's memory trace printed before its total):

```text
FIFO Faults: 10
LRU Faults: 9
Optimal Faults: 7
```
