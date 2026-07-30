# AI_agents_for_data_analysis
# AI Data Analyst Agent

An AI-powered Data Analyst Agent that transforms natural language questions into data analysis using a modular agent architecture.

## Project Goal

Build an end-to-end AI Agent that can analyze tabular datasets through natural language while demonstrating modern AI Agent design principles.

Example:

> "Show me the correlation between profit and revenue"

↓

Planner → Validator → Router → Skill → Tools → Answer Generator

↓

Natural language answer

---

## Current Architecture

```
User
   │
   ▼
Planner
   │
   ▼
Validator
   │
   ▼
Router
   │
   ▼
Skill
   │
   ▼
Tools
   │
   ▼
Answer Generator
```

---

## Implemented Features

### Planner
- Converts user requests into structured execution plans.

### Validator
- Validates execution plans before execution.
- Detects missing or invalid parameters.
- Returns meaningful validation errors.

### Router
- Maps execution plans to the correct Skill.
- Dynamically passes arguments without hardcoded logic.

### Skills

- Data Quality
- Basic Statistics
- Aggregation
- Filtering
- Correlation Analysis

### Tools

- Dataset inspection
- Missing values
- Duplicate detection
- Basic statistics
- Group-by aggregations
- Dataset filtering
- Correlation calculation

### Answer Generator

- Converts technical analysis results into business-friendly explanations using an LLM.

---

## Technologies

- Python
- Pandas
- OpenAI API
- Modular AI Agent Architecture

---

## Current Status

✅ End-to-end execution is fully working.

Natural Language
→ Planner
→ Validator
→ Router
→ Skill
→ Tools
→ Answer Generator

---

## Next Steps

- Improve Answer Generator prompts
- Support more complex analytical requests
- Add visualization capabilities
- Improve planning robustness
- Expand supported Skills

---

## Learning Objective

This project was built to learn how modern AI Agents are designed by implementing every architectural component from scratch instead of relying on frameworks.
 
