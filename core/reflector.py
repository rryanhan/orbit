import json
from core.models import Knobs, Reflection
from langchain_core.prompts import PromptTemplate
from core.llm_factory import get_llm

def reflect(plan: dict, completed: dict, notes: str, prev_knobs: Knobs) -> Reflection:
    llm = get_llm()
    prompt = PromptTemplate.from_template(open("prompts/reflection_prompt.txt").read())
    res = llm.invoke(prompt.format(
        plan_json = json.dumps(plan),
        completed_json = json.dumps(completed.get("completed_task_ids", [])),
        notes = notes,
        prev_knobs_json = prev_knobs.model_dump_json()
    ))

    txt = res if isinstance(res, str) else res.content
    data = json.loads(txt[txt.find('{'):txt.rfind('}')+1])

    return Reflection(
        summary=data.get("summary", ""),
        insights = {k : data.get(k, []) for k in ["what_worked", "what_failed", "hypotheses", "adjustments"]},
        knobs = Knobs(**data["new_knobs"])
    )


