def adaptive_schedule(dag, cluster):
    completion = {n:0 for n in dag.nodes()}
    risk = {c["id"]:c["failure_prob"] for c in cluster}

    for t in dag.nodes():
        preds = list(dag.predecessors(t))
        ready = max([completion[p] for p in preds], default=0)

        best_score = float("inf")

        for c in cluster:
            exec_t = dag.nodes[t]["cost"]/c["speed"]
            score = ready + exec_t + exec_t * risk[c["id"]]
            best_score = min(best_score, score)

        completion[t]=best_score

    return max(completion.values())
