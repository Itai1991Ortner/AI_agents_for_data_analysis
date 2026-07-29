import pandas as pd
import numpy as np
import os
from router import route_request
from skills.group_aggregate import analyze_grouped_data
from planner import plan
from answer_generator import generate_answer
from plan_validator import validate_execution_plan

def main():
 
    
    
    #print("Current directory:", os.getcwd())
    #print("Files:", os.listdir())

    df = pd.read_csv("AI_agents_for_data_analysis/dataset.csv")
    user_request = input("What would you like to analyze? ")

    execution_plan = plan(user_request)

    print(execution_plan)
   
    validator=validate_execution_plan(execution_plan,df)
    if validator['is_valid']==False:
        print(validator['error'])
        return 
    

    route = route_request(execution_plan, df)

    result = route["skill"](**route["arguments"])

    answer = generate_answer(
        user_request=user_request,
        execution_plan=execution_plan,
        analysis_result=result
    )

    print(answer)
   

if __name__ == "__main__":
    main()