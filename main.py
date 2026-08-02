import pandas as pd
import numpy as np
import os
from router import route_request
from skills.group_aggregate import analyze_grouped_data
from planner import plan
from answer_generator import generate_answer
from plan_validator import validate_execution_plan

def main():
 
    
    MAX_ITERATIONS=3
    #print("Current directory:", os.getcwd())
    #print("Files:", os.listdir())

    df = pd.read_csv("AI_agents_for_data_analysis/dataset.csv")
    
    for _ in range(MAX_ITERATIONS):
        user_request = input("What would you like to analyze? ")

        try:
            
            execution_plan = plan(user_request)
            #print(execution_plan)

            validation = validate_execution_plan(execution_plan,df)

            if not validation["is_valid"]:
                print(validation["error"])
                continue

            
            route = route_request(execution_plan,df)

            analysis_result = route["skill"](**route["arguments"])
            answer = generate_answer(user_request, analysis_result)

            print(answer)

            if analysis_result.get("analysis_type") == "plot":
                plot_path = analysis_result["result"]["path"]
                print(f"Plot saved to: {plot_path}")
                try:
                    os.startfile(plot_path)
                except AttributeError:
                    pass  # os.startfile only exists on Windows

        except Exception as e:
            print(f"Unexpected error: {e}")
            continue
   

if __name__ == "__main__":
    main()


    