# pandas = The brain that processes data
# openpyxl = The hands that open Excel files

# Behind the scenes:
# 1. pandas says "I need to read Excel"
# 2. pandas calls openpyxl: "Hey, open this .xlsx file for me"
# 3. openpyxl opens the file and gives raw data to pandas
# 4. pandas organizes it into a nice DataFrame

import pandas as pd
import os 
from mcp.server.fastmcp import FastMCP

current_folder = os.path.dirname(__file__)
jobs_df = pd.read_excel(os.path.join(current_folder, "job.xlsx"))

mcp=FastMCP("Job-application-kit")

@mcp.tool()
def list_jobs(Company_name:str)->str:
    "Get the list of the all jobs listed"
    matched_job=jobs_df[jobs_df["Comapny"].str.lower()==Company_name.lower()]

    if matched_job.empty:
        return "no matching job found"

    return matched_job.to_string(index=False)


 