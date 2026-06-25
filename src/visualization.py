import matplotlib.pyplot as plt

def plot(b, p):
    plt.bar(["baseline","proposed"], [b,p])
    plt.ylabel("makespan")
    plt.title("Fault-Resilient Scheduling Comparison")
    plt.show()
