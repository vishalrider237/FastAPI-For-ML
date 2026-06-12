from timeit import default_timer as timer
import asyncio

async def run_task(name, second):
    print(f"Task {name} started at: {timer()}")
    await asyncio.sleep(second)
    print(f"Task {name} completed at: {timer()}")
    

async def main():
    start=timer()
    await asyncio.gather(
        run_task("Task 1",2),
        run_task("Task 2",1),
        run_task("Task 3",3)
    )
    end=timer()
    print(f"\n Total time taken: {end-start:.2f}")


asyncio.run(main())