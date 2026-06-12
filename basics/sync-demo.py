import time
from timeit import default_timer as timer

def run_task(name,second):
    print(f"Task {name} started at: {timer()}")
    time.sleep(second)
    print(f"Task {name} completed at: {timer()}")

start=timer()
run_task("Task 1",2)
run_task("Task 2",1)
run_task("Task 3",3)
end=timer()
print(f"\n Total time taken: {end-start:.2f}")