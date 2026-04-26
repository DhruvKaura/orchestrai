print("Worker file loaded", flush=True)

from app.workers.worker import start_worker

if __name__ == "__main__":
    print("Starting worker", flush=True)
    start_worker()