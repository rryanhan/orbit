import json
from datetime import date
from core import planner, reflector, memory
from core.models import Knobs

def run_cycle(cycle: int, tasks_path: str, completed_path: str):
    tasks_json = open(tasks_path).read()
    completed = json.load(open(completed_path))
    prev_knobs = memory.load_knobs()
    plan = planner.create_plan(tasks_json, date.today(), prev_knobs.model_dump())
    reflection = reflector.reflect(plan, completed, completed.get("notes", ""), prev_knobs)

    memory.save_json(f"plan_cycle_{cycle}.json", plan)
    memory.save_json(f"reflection_{cycle}.json", reflection.model_dump())
    memory.save_knobs(reflection.knobs)
    return plan, reflection