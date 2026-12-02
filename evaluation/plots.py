
import os
import matplotlib.pyplot as plt


# ---------------------------------------------------------
# HELPER FUNCTION: Calculate Average Performance Metrics
# ---------------------------------------------------------

def calculate_average(
    results,
    workload,
    architecture=None,
    policy=None,
    metric="hit_rate"
):
    """
    Calculate the average of a metric while optionally
    filtering by workload, architecture, and replacement policy.
    """

    values = []

    for (workload_name, architecture_name, policy_name), stats in results.items():

        if workload_name != workload:
            continue

        if architecture is not None and architecture_name != architecture:
            continue

        if policy is not None and policy_name != policy:
            continue

        values.append(stats[metric])

    if not values:
        return 0

    return sum(values) / len(values)


# ---------------------------------------------------------
# GRAPH 1: CACHE HIT RATE COMPARISON
# ---------------------------------------------------------

def plot_hit_rate(results, output_dir):
    """
    Compare average hit rates across cache architectures
    for different memory workloads.
    """

    workloads = list(dict.fromkeys(key[0] for key in results))
    architectures = list(dict.fromkeys(key[1] for key in results))

    x = list(range(len(workloads)))
    width = 0.8 / len(architectures)

    plt.figure(figsize=(12, 6))

    for i, architecture in enumerate(architectures):

        values = [
            calculate_average(
                results,
                workload,
                architecture=architecture,
                metric="hit_rate"
            )
            for workload in workloads
        ]

        positions = [
            position - 0.4 + width / 2 + i * width
            for position in x
        ]

        plt.bar(
            positions,
            values,
            width,
            label=architecture
        )

    # Add numerical labels
    for container in plt.gca().containers:
        plt.bar_label(
            container,
            fmt="%.1f",
            padding=2,
            fontsize=8
        )

    plt.xlabel("Memory Workload")
    plt.ylabel("Average Hit Rate (%)")
    plt.title("Cache Hit Rate Comparison Across Architectures")

    plt.xticks(x, workloads, rotation=15)
    plt.ylim(0, 110)

    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    path = os.path.join(
        output_dir,
        "hit_rate_comparison.png"
    )

    plt.savefig(path, dpi=300)
    plt.close()

    print(f"Saved: {path}")


# ---------------------------------------------------------
# GRAPH 2: CACHE MISS RATE COMPARISON
# ---------------------------------------------------------

def plot_miss_rate(results, output_dir):
    """
    Compare average miss rates across cache architectures
    for different memory workloads.
    """

    workloads = list(dict.fromkeys(key[0] for key in results))
    architectures = list(dict.fromkeys(key[1] for key in results))

    x = list(range(len(workloads)))
    width = 0.8 / len(architectures)

    plt.figure(figsize=(12, 6))

    for i, architecture in enumerate(architectures):

        values = [
            calculate_average(
                results,
                workload,
                architecture=architecture,
                metric="miss_rate"
            )
            for workload in workloads
        ]

        positions = [
            position - 0.4 + width / 2 + i * width
            for position in x
        ]

        plt.bar(
            positions,
            values,
            width,
            label=architecture
        )

    # Add numerical labels
    for container in plt.gca().containers:
        plt.bar_label(
            container,
            fmt="%.1f",
            padding=2,
            fontsize=8
        )

    plt.xlabel("Memory Workload")
    plt.ylabel("Average Miss Rate (%)")
    plt.title("Cache Miss Rate Comparison Across Architectures")

    plt.xticks(x, workloads, rotation=15)
    plt.ylim(0, 110)

    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    path = os.path.join(
        output_dir,
        "miss_rate_comparison.png"
    )

    plt.savefig(path, dpi=300)
    plt.close()

    print(f"Saved: {path}")


# ---------------------------------------------------------
# GRAPH 3: CACHE EVICTION COMPARISON
# ---------------------------------------------------------

def plot_evictions(results, output_dir):
    """
    Compare average cache evictions across architectures
    for different memory workloads.
    """

    workloads = list(dict.fromkeys(key[0] for key in results))
    architectures = list(dict.fromkeys(key[1] for key in results))

    x = list(range(len(workloads)))
    width = 0.8 / len(architectures)

    plt.figure(figsize=(12, 6))

    for i, architecture in enumerate(architectures):

        values = [
            calculate_average(
                results,
                workload,
                architecture=architecture,
                metric="evictions"
            )
            for workload in workloads
        ]

        positions = [
            position - 0.4 + width / 2 + i * width
            for position in x
        ]

        plt.bar(
            positions,
            values,
            width,
            label=architecture
        )

    # Add numerical labels
    for container in plt.gca().containers:
        plt.bar_label(
            container,
            fmt="%.1f",
            padding=2,
            fontsize=8
        )

    plt.xlabel("Memory Workload")
    plt.ylabel("Average Number of Evictions")
    plt.title("Cache Eviction Comparison Across Architectures")

    plt.xticks(x, workloads, rotation=15)

    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    path = os.path.join(
        output_dir,
        "eviction_comparison.png"
    )

    plt.savefig(path, dpi=300)
    plt.close()

    print(f"Saved: {path}")


# ---------------------------------------------------------
# GRAPH 4: REPLACEMENT POLICY COMPARISON
# ---------------------------------------------------------

def plot_replacement_policies(results, output_dir):
    """
    Compare replacement policies using average hit rates
    across different memory workloads.
    """

    workloads = list(dict.fromkeys(key[0] for key in results))
    policies = list(dict.fromkeys(key[2] for key in results))

    x = list(range(len(workloads)))
    width = 0.8 / len(policies)

    plt.figure(figsize=(12, 6))

    for i, policy in enumerate(policies):

        values = [
            calculate_average(
                results,
                workload,
                policy=policy,
                metric="hit_rate"
            )
            for workload in workloads
        ]

        positions = [
            position - 0.4 + width / 2 + i * width
            for position in x
        ]

        plt.bar(
            positions,
            values,
            width,
            label=policy
        )

    # Add numerical labels
    for container in plt.gca().containers:
        plt.bar_label(
            container,
            fmt="%.1f",
            padding=2,
            fontsize=8
        )

    plt.xlabel("Memory Workload")
    plt.ylabel("Average Hit Rate (%)")
    plt.title("Replacement Policy Performance Comparison")

    plt.xticks(x, workloads, rotation=15)
    plt.ylim(0, 110)

    plt.legend()
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    path = os.path.join(
        output_dir,
        "replacement_policy_comparison.png"
    )

    plt.savefig(path, dpi=300)
    plt.close()

    print(f"Saved: {path}")


# ---------------------------------------------------------
# GRAPH 5: OVERALL CACHE ARCHITECTURE COMPARISON
# ---------------------------------------------------------

def plot_overall_architecture(results, output_dir):
    """
    Compare overall average hit rates across cache architectures.

    The average is calculated across all memory workloads
    and all replacement policies.
    """

    architectures = list(dict.fromkeys(key[1] for key in results))

    average_hit_rates = []

    for architecture in architectures:

        values = [
            stats["hit_rate"]
            for (workload, architecture_name, policy), stats
            in results.items()
            if architecture_name == architecture
        ]

        average = (
            sum(values) / len(values)
            if values else 0
        )

        average_hit_rates.append(average)

    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        architectures,
        average_hit_rates
    )

    # Add numerical labels
    plt.bar_label(
        bars,
        fmt="%.2f%%",
        padding=3,
        fontsize=10
    )

    plt.xlabel("Cache Architecture")
    plt.ylabel("Overall Average Hit Rate (%)")
    plt.title("Overall Cache Architecture Performance")

    plt.ylim(0, 110)
    plt.xticks(rotation=10)

    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()

    path = os.path.join(
        output_dir,
        "overall_architecture_comparison.png"
    )

    plt.savefig(path, dpi=300)
    plt.close()

    print(f"Saved: {path}")


# ---------------------------------------------------------
# MAIN FUNCTION: GENERATE ALL PERFORMANCE GRAPHS
# ---------------------------------------------------------

def generate_all_plots(results, output_dir=None):
    """
    Generate and save all five Phase 7 performance graphs.
    """

    if not results:
        raise ValueError(
            "No simulation results available for plotting."
        )

    if output_dir is None:

        project_root = os.path.dirname(
            os.path.dirname(
                os.path.abspath(__file__)
            )
        )

        output_dir = os.path.join(
            project_root,
            "results"
        )

    os.makedirs(output_dir, exist_ok=True)

    print("\n" + "=" * 70)
    print("PHASE 7: GENERATING PERFORMANCE GRAPHS")
    print("=" * 70)

    plot_hit_rate(results, output_dir)

    plot_miss_rate(results, output_dir)

    plot_evictions(results, output_dir)

    plot_replacement_policies(results, output_dir)

    plot_overall_architecture(results, output_dir)

    print("\nAll five performance graphs generated successfully!")
    print(f"Output Directory: {output_dir}")
