queue = ["Task 1", "Task 2", "Task 3"]

# Assign next task from the front using pop(0)
assigned = queue.pop(0)
print("Assigned Task:", assigned)
print("Remaining Queue:", queue)

# Add a batch of new tasks using extend()
new_batch = ["Task 4", "Task 5"]
queue.extend(new_batch)
print("Updated Queue after new batch:", queue)