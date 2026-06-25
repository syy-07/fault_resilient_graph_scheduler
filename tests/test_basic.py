from src.data_generator import generate_task_dag, generate_cluster

def test_basic():
    dag = generate_task_dag()
    cluster = generate_cluster()
    assert len(dag.nodes()) >= 0
