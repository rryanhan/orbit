import json, os
from datetime import date
from langchain_core.prompts import PromptTemplate
from core.llm_factory import get_llm

# Reads prompt from planner_prompt.txt and creates a plan using LLM
def create_plan(tasks_json: str, today: date, knobs: dict):
    llm = get_llm()
    prompt = PromptTemplate.from_template(open("prompts/planner_prompt.txt").read())
    res = llm.invoke(prompt.format(
        today = today.isoformat(),
        tasks_json = tasks_json,
        knobs_json = json.dumps(knobs)
    ))
    txt = res if isinstance(res, str) else res.content
    plan = json.loads(txt[txt.find('{'): txt.rfind('}') + 1])
    return plan
