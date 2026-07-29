tasks = ["Coding", "Testing", "Documentation"]

manager = ("Priyanka", "Training")

hours = {
    "Coding": 8,
    "Testing": 7,
    "Documentation": 6
}

skills = {"Python", "Debugging"}

def summarize_week(hours):
    total = 0
    for h in hours.values():
        total += h
    return total

total = summarize_week(hours)

print("Tasks:", tasks)
print("Manager:", manager)
print("Skills:", skills)
print("Total Hours:", total)

if total >= 20:
    print("On Track")
else:
    print("Needs Catch-up")