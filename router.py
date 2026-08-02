from skills.analyze_data_quality import analyze_data_quality
from skills.basic_stats import analyze_basic_statistics
from skills.group_aggregate import analyze_grouped_data
from skills.filter_data import analyze_filtered_data
from skills.analyze_correlation import analyze_correlation
from skills.analyze_plot import analyze_plot

def route_request(execution_plan,df):
    
    skill_name = execution_plan["skill"]
    
    
    if skill_name == "quality":
        return {"skill": analyze_data_quality,
                "arguments": {"df": df}
                 }
    
    if skill_name == "statistics":
     return {"skill": analyze_basic_statistics,
             "arguments": { "df": df,"col": execution_plan["column"]
                            }
                            }
    
    if skill_name == "aggregation":
        return {
            "skill": analyze_grouped_data,
            "arguments": {
                "df": df,
                "group_column": execution_plan["group_column"],
                "value_column": execution_plan["value_column"],
                "metric": execution_plan["metric"]
            }
        }
    
    if skill_name == "filter":
        return {
            "skill": analyze_filtered_data,
            "arguments": {
                "df": df,
                "column": execution_plan["column"],
                "operator": execution_plan["operator"],
                "value": execution_plan["value"]
            }
        }
    
    if skill_name == "correlation":
        return {
            "skill": analyze_correlation,
            "arguments": {
                "df": df,
                "column1": execution_plan["column1"],
                "column2": execution_plan["column2"]
            }
        }

    if skill_name == "plot":
        return {
            "skill": analyze_plot,
            "arguments": {
                "df": df,
                "column1": execution_plan["column1"],
                "column2": execution_plan.get("column2")
            }
        }

    raise ValueError("No matching skill found")