
# RISC-V Cache System with Adaptive Sequential Prefetching

## Project Overview

This project focuses on designing and evaluating a configurable cache simulator for a RISC-V-based system.

The simulator analyzes memory access behaviour under different cache architectures and implements adaptive sequential prefetching to predict future memory accesses and improve cache performance.

The primary goal is to study how cache organization and prefetching techniques affect memory performance.

## Objectives

- Design a configurable cache simulator.
- Understand and implement different cache architectures.
- Simulate memory access patterns.
- Implement sequential prefetching.
- Evaluate cache performance with and without prefetching.
- Analyze performance using hit rate, miss rate and other metrics.
- Develop a Verilog implementation of the prefetcher.

## Project Structure

```text
RISC-V-Cache-Prefetcher/
│
├── main.py
├── config.py
│
├── cache/
│   ├── __init__.py
│   ├── cache.py
│   ├── cache_line.py
│   └── replacement.py
│
├── prefetcher/
│   ├── __init__.py
│   └── sequential.py
│
├── workloads/
│   ├── __init__.py
│   └── generator.py
│
├── evaluation/
│   ├── __init__.py
│   ├── metrics.py
│   └── plots.py
│
├── rtl/
│   └── prefetcher.v
│
├── tests/
│   └── test_cache.py
│
└── results/
```

## Technologies Used

- Python
- Verilog HDL
- RISC-V architecture concepts
- VS Code
- Git and GitHub

## Implementation Progress

### Phase 1: Project Planning
- Defined project objectives and architecture.

### Phase 2: Project Setup
- Created project directory and module structure.
- Configured the Python development environment.

### Phase 3: Basic Cache Simulator
- Implemented direct-mapped cache.
- Implemented cache line structure.
- Implemented memory address to block number conversion.
- Implemented cache index and tag calculation.
- Implemented cache hit and miss detection.
- Implemented cache statistics.
- Created unit tests.

**Phase 3 Test Status:** 7/7 tests passed.

### Phase 4: Configurable Cache Architectures

Implemented four cache architectures:

- Direct-Mapped Cache
- 2-Way Set-Associative Cache
- 4-Way Set-Associative Cache
- Fully Associative Cache

Features:
- Configurable cache associativity.
- Multiple cache sets and ways.
- Cache hit and miss detection.
- Round-robin replacement for associative caches.
- Cache eviction tracking.
- Architecture performance comparison.

#### Phase 4 Simulation Results

| Architecture | Hits | Misses | Evictions | Hit Rate |
|---|---:|---:|---:|---:|
| Direct Mapped | 0 | 15 | 14 | 0% |
| 2-Way Set Associative | 0 | 15 | 13 | 0% |
| 4-Way Set Associative | 0 | 15 | 11 | 0% |
| Fully Associative | 10 | 5 | 0 | 66.67% |

All 13 unit tests passed.

## Phase 5: Cache Replacement Policies

Implemented three cache replacement policies:

1. FIFO (First In, First Out)
2. LRU (Least Recently Used)
3. Random Replacement

### Features
- Configurable replacement policies
- Integration with Direct Mapped cache
- Integration with 2-Way Set Associative cache
- Integration with 4-Way Set Associative cache
- Integration with Fully Associative cache
- Comparison of 12 architecture-policy configurations
- Separate FIFO, LRU and Random replacement tests

### Testing
- Total unit tests: 17
- Test status: All passed

### Execution
Run the simulator:

    python main.py

Run unit tests:

    python -m unittest discover -s tests -v


## Phase 6: Memory Workload Performance Evaluation

### Objective
Evaluate the performance of different cache architectures and replacement policies under different memory access patterns.

### Cache Configuration
- Cache Size: 256 bytes
- Cache Block Size: 16 bytes
- Word Size: 4 bytes
- Number of Cache Lines: 16

### Workloads Implemented
1. Sequential Access
2. Random Access
3. Repeated Access
4. Strided Access
5. Conflict-Heavy Access

Each workload generates 100 memory accesses.

### Cache Architectures Evaluated
- Direct Mapped
- 2-Way Set Associative
- 4-Way Set Associative
- Fully Associative

### Replacement Policies Evaluated
- FIFO (First In First Out)
- LRU (Least Recently Used)
- RANDOM

### Experimental Evaluation
A total of 60 simulations were performed:

5 Workloads × 4 Cache Architectures × 3 Replacement Policies = 60 Simulations

### Key Results

| Workload | Key Result |
|---|---|
| Sequential | 75% hit rate across all configurations |
| Random | Hit rate between 6% and 8% |
| Repeated | 96% hit rate across all configurations |
| Strided | 0% hit rate for most configurations |
| Conflict-Heavy | Fully associative cache achieved 95% hit rate |

### Testing
- All 17 test cases passed successfully.

### Outcome
The simulator successfully evaluates cache performance under different memory access patterns and demonstrates the effects of spatial locality, temporal locality, cache associativity, conflict misses, and replacement policies.


---

## Phase 7: Performance Visualization

In this phase, graphical analysis was performed to visualize and compare cache performance across different cache architectures, memory workloads, and replacement policies.

### Graphs Generated

The following performance graphs were generated using Python's Matplotlib library:

1. **Cache Hit Rate Comparison** (`hit_rate_comparison.png`)
   - Compares cache hit rates across different architectures and memory workloads.

2. **Cache Miss Rate Comparison** (`miss_rate_comparison.png`)
   - Visualizes the percentage of memory accesses that result in cache misses.

3. **Cache Eviction Comparison** (`eviction_comparison.png`)
   - Compares the number of cache block evictions across architectures and workloads.

4. **Replacement Policy Comparison** (`replacement_policy_comparison.png`)
   - Evaluates FIFO, LRU, and RANDOM replacement policies based on their average hit rates.

5. **Overall Cache Architecture Performance** (`overall_architecture_comparison.png`)
   - Compares the average hit rate of Direct Mapped, 2-Way Set Associative, 4-Way Set Associative, and Fully Associative caches.

### Key Observations

- Sequential workloads demonstrate spatial locality, resulting in a 75% cache hit rate across all architectures.
- Repeated workloads achieve a 96% hit rate because frequently accessed blocks remain in the cache.
- Random workloads produce relatively low hit rates due to limited spatial and temporal locality.
- Strided workloads demonstrate the impact of cache conflicts and replacement behavior.
- Fully Associative mapping achieves the highest overall average hit rate of approximately 54.87% for the evaluated workloads.
- The results demonstrate how cache architecture, memory access patterns, and replacement policies influence cache performance.

### Tools and Libraries

- Python
- Matplotlib
- NumPy (if used)
- VS Code

### Output Files

All generated performance graphs are stored in the `results/` directory.

```text
results/
├── hit_rate_comparison.png
├── miss_rate_comparison.png
├── eviction_comparison.png
└── replacement_policy_comparison.png
```

---

**Phase 7 Status: Completed**




### Upcoming Phases

- Phase 4: Implementation of different cache architectures.
- Phase 5: Cache replacement policies.
- Phase 6: Adaptive sequential prefetching.
- Phase 7: Performance evaluation and visualization.
- Phase 8: Verilog implementation and verification.
- Phase 9: Final analysis and documentation.

## Performance Metrics

The simulator will evaluate:

- Cache hit rate
- Cache miss rate
- Total memory accesses
- Prefetch accuracy
- Prefetch coverage
- Memory traffic
- Performance improvement

## Current Baseline Results

Configuration:
- Cache size: 16 bytes
- Block size: 4 bytes
- Number of cache lines: 4
- Mapping: Direct-mapped

Memory access sequence:

`[0, 4, 8, 12, 0, 4, 16, 20]`

| Metric | Result |
|---|---:|
| Total accesses | 8 |
| Cache hits | 2 |
| Cache misses | 6 |
| Hit rate | 25% |
| Miss rate | 75% |

These are initial baseline simulation results before implementing prefetching.

## How to Run

Clone the repository:

```bash
git clone https://github.com/Devika-0726/RISC-V-Cache-Prefetcher.git
```

Navigate to the project directory:

```bash
cd RISC-V-Cache-Prefetcher
```

Run the simulator:

```bash
python main.py
```

Run unit tests:

```bash
python -m unittest discover -s tests -v
```

## Contributors

- Devika Dhantala

## Project Status

Currently under development.

This project is being developed as part of a VLSI Minor Project.
