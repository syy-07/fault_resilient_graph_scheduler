def baseline_schedule(dag, cluster):
    completion = {n:0 for n in dag.nodes()}
    for t in dag.nodes():
        preds = list(dag.predecessors(t))
        ready = max([completion[p] for p in preds], default=0)
        best = float("inf")
        for c in cluster:
            cost = dag.nodes[t]["cost"]/c["speed"]
            best = min(best, ready+cost)
        completion[t]=best
    return max(completion.values())
