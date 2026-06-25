from src.data_generator import generate_task_dag, generate_cluster
from src.baseline import baseline_schedule
from src.model import adaptive_schedule
from src.evaluation import compare
from src.visualization import plot

def main():
    dag = generate_task_dag()
    cluster = generate_cluster()

    b = baseline_schedule(dag, cluster)
    p = adaptive_schedule(dag, cluster)

    print(compare(b,p))
    plot(b,p)

if __name__ == "__main__":
    main()
