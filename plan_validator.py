
REQUIRED_PARAMETERS = {
    "filter": {"required":["column", "operator", "value"], "df_columns_parameters":['column'], "optional_df_columns_parameters": []} ,
    "aggregation": {"required":["group_column", "value_column", "metric"],"df_columns_parameters":["group_column", "value_column"], "optional_df_columns_parameters": []},
    "correlation": {"required":["column1", "column2"],"df_columns_parameters":["column1", "column2"], "optional_df_columns_parameters": []},
    "statistics": {"required":["column"],"df_columns_parameters":["column"], "optional_df_columns_parameters": []},
    "quality": {"required":[],"df_columns_parameters":[], "optional_df_columns_parameters": []},
    "plot": {"required":["column1"],"df_columns_parameters":["column1"], "optional_df_columns_parameters": ["column2"]}
}
    

def validate_execution_plan(execution_plan,df):
    """Checks whether the execution plan has the required structure."""

    if "skill" not in execution_plan:
           return  {
                 "is_valid": False, 
                 "error": "Missing skill"
                    }
    
    skill_name = execution_plan["skill"]
    if skill_name not in REQUIRED_PARAMETERS:
          return {
                "is_valid": False,
                "error": f"Unsupported skill: {skill_name}"
          }
    

    missing_parameters=[]
    required_parameters=REQUIRED_PARAMETERS[skill_name]
    for param in required_parameters["required"]:
          if param not in execution_plan:
              missing_parameters.append(param)  



    if  missing_parameters :
         return {
            "is_valid": False,
            "error": f"Missing required parameters: {missing_parameters}"
                } 
    

    for param in required_parameters['df_columns_parameters']:
        column_name = execution_plan[param]

        if column_name not in df.columns:
            return {
            "is_valid": False,
            "error": f"Column does not exist: {column_name}"
        }

    for param in required_parameters['optional_df_columns_parameters']:
        if param in execution_plan:
            column_name = execution_plan[param]

            if column_name not in df.columns:
                return {
                "is_valid": False,
                "error": f"Column does not exist: {column_name}"
            }

    return {
        "is_valid": True,
        "error": None
            }