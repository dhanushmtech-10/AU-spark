# def has_cycle(deps):
#     raise NotImplementedError

# def topological_order(deps):
#     raise NotImplementedError

# def count_retries(runs):
#     raise NotImplementedError
def has_cycle(deps):
    """Return True if the dependency graph contains a cycle."""
    order, total_tasks = _schedule_tasks(deps)
    return len(order) < total_tasks


def topological_order(deps):
    """Return the lexicographically smallest valid order, or [] on a cycle."""
    order, total_tasks = _schedule_tasks(deps)
    if len(order) < total_tasks:
        return []
    return order


def count_retries(runs):
    """Count all attempts after the first attempt of each run."""
    return sum(max(0, run["attempts"] - 1) for run in runs)