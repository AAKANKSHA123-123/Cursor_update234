---
description: Audit an existing API project using the api-quality-gate skill
---
Apply the `api-quality-gate` skill to the specified API project.

Arguments: $ARGUMENTS

Instructions:
- If the argument is empty, ask which project to audit (suggest: `ecommerce_api`, `library_management_api`, `product_catalog_api`)
- Perform a thorough check by default
- Output must follow the skill's report format (Summary, Findings by severity, Test plan)

