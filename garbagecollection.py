import gc
import time
import tracemalloc

class Node:

    def __init__(self, name):
        self.name = name
        self.ref = None


class GarbageCollection:

    def perform_operations(self):

        # Start memory tracking
        tracemalloc.start()

        # Create circular references
        obj1 = Node("Object 1")
        obj2 = Node("Object 2")

        obj1.ref = obj2
        obj2.ref = obj1

        print("Before Garbage Collection:")
        print("Garbage Collector Status:", gc.isenabled())
        print("Objects Count:", len(gc.get_objects()))

        # Delete objects
        del obj1
        del obj2

        # Manual garbage collection
        start = time.time()
        collected = gc.collect()
        end = time.time()

        print("\nAfter Garbage Collection:")
        print("Objects Collected:", collected)
        print("Time Taken:", end - start, "seconds")

        # Memory usage
        current, peak = tracemalloc.get_traced_memory()

        print("Current Memory:", current, "bytes")
        print("Peak Memory:", peak, "bytes")

        print("\nGarbage Collection Statistics:")
        print(gc.get_stats())

        tracemalloc.stop()


obj = GarbageCollection()
obj.perform_operations()