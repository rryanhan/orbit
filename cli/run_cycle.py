# cli/run_cycle.py
import argparse, json
from rich import print
from core.loop import run_cycle
from core.memory import load_knobs

p = argparse.ArgumentParser()
p.add_argument("--cycle", type=int, required=True)
p.add_argument("--tasks", default="data/seed_tasks.json")
p.add_argument("--outcomes", default="data/outcomes_cycle1.json")
args = p.parse_args()

plan, reflection = run_cycle(args.cycle, args.tasks, args.outcomes)

print("\n[bold cyan]PLAN[/]")
print(json.dumps(plan, indent=2))
print("\n[bold green]REFLECTION[/]")
print(json.dumps(reflection.model_dump(), indent=2))
print("\n[bold magenta]UPDATED KNOBS[/]")
print(load_knobs().model_dump())
