import json
from .policy import Task, evaluate, order

def main():
    tasks=[Task("plan","demo","internal_plan"),Task("release","demo","production_deploy",depends_on=("plan",))]
    grants=frozenset({"internal_plan","production_deploy"})
    print(json.dumps({"mode":"synthetic_plan_only","executed":False,"tasks":[{"id":t.id,"status":evaluate(t,"demo",grants)} for t in order(tasks,"demo")]},indent=2))

if __name__=="__main__":
    main()
