import numpy as np
import networkx as nx

def generate_task_dag(n_tasks=25, p=0.2, seed=1):
    np.random.seed(seed)
    g = nx.erdos_renyi_graph(n_tasks, p, directed=True)
    dag = nx.DiGraph([(u,v) for u,v in g.edges() if u < v])
    for n in dag.nodes():
        dag.nodes[n]["cost"] = np.random.randint(1, 10)
    return dag

def generate_cluster(n_nodes=6):
    return [{"id":i,"speed":np.random.uniform(0.8,1.5),"failure_prob":np.random.uniform(0.01,0.2)} for i in range(n_nodes)]
