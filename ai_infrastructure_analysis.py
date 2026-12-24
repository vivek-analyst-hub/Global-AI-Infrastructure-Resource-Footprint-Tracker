# This is a sample Python script.
import os


# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/


import mysql.connector
import pandas as pd


import pandas as pd
print(pd.__version__)


import mysql.connector
print("MySQL Connector Ready")




import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "--upgrade", "mysql-connector-python"])


import mysql.connector
print(mysql.connector.__version__)

import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", "mysql-connector"])


import mysql.connector
print(mysql.connector.__version__)

import mysql.connector
print(mysql.connector.__file__)


import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "show", "mysql-connector-python"])


import mysql.connector
print(mysql.connector.__version__)

import sys
print(sys.executable)

import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "uninstall", "-y", "mysql-connector-python"])

import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "show", "mysql-connector-python"])


import mysql.connector
print(mysql.connector.__file__)
print(mysql.connector.__version__)


import shutil
shutil.rmtree(r"C:\Users\dell\PycharmProjects\AI_Infrastructure_Analytics\.venv\Lib\site-packages\mysql")


import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "mysql-connector-python"])

import mysql.connector
print(mysql.connector.__version__)


import subprocess, sys
subprocess.run([sys.executable, "-m", "pip", "install", "--force-reinstall", "--no-cache-dir", "mysql-connector-python"])

import mysql.connector
print(mysql.connector.__version__)


import subprocess, sys
subprocess.run([
    sys.executable, "-m", "pip", "install",
    "--force-reinstall", "--no-cache-dir",
    "mysql-connector-python==9.5.0"
])



import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="vivek64558",
    database="ai_infra_analytics"
)

print("MySQL Connected Successfully")


import pandas as pd

query = "SHOW FULL TABLES WHERE Table_type = 'VIEW';"

views = pd.read_sql(query, connection)

print(views)


query = "SELECT * FROM city_infra_overview"

df = pd.read_sql(query, connection)

print(df.head())

import subprocess, sys

subprocess.run([
    sys.executable, "-m", "pip", "install",
    "SQLAlchemy"
])


from sqlalchemy import create_engine

engine = create_engine(
    "mysql+mysqlconnector://root:vivek4558@localhost/ai_infra_analytics"
)

print("SQLAlchemy Engine Created Successfully")


#1. Database conncetion setup--
# creating an engine object to establsh a connection with MYSQL Workbench[cit; 4]

engine = create_engine(
    "mysql+mysqlconnector://root:vivek64558@localhost/ai_infra_analytics"
)




#2. Specific view test & Display
# Executing a test query to fetch and display the top 5 rows of a sample view[cite; 2]

query = "SELECT * FROM city_infra_overview"

df = pd.read_sql(query, engine)

print(df.head())




#3. Dynamic views list definition
# Defining a lis of 13 predefind SQL views ecxisting in the MYSQL database[cite; 3,4]


view_names = [
    "avg_ai_infra_total_compu_city",
    "avg_energy_total_nodes",
    "city_infra_overview",
    "city_water_stress",
    "clean_energy_compliance",
    "country_water_risk",
    "geog_cluster_analysis",
    "high_power_clusters",
    "region_peak_capacity",
    "regional_avg_water_total_power",
    "total_record_count",
    "work_power_stress",
    "yarly_power_co2_total"
]



#4. Automated view ingestion via loop
# Iterating though the view list to dynamically load all view into a dictionary of dataframes[cite: 3, 4]

dataframes = {}

for view in view_names:
    dataframes[view] = pd.read_sql(
        f"SELECT * FROM {view}",
        engine
    )

print("All 13 MySQL views loaded successfully.")




#5. How many records and columns are available in each analytical view?

for view, data in dataframes.items():
    print(view, "→", data.shape)



#6. What data fields are available in each analytical view for further analysis?

for view, data in dataframes.items():
    print("\n", view)
    print(data.columns.tolist())


#7. Target data mining & max stress extraction
# Identifing the AI model assocated with the highest infrastructure stress score (.idxmax() + .loc[])[cite: 7]

df_model_stress = dataframes["avg_ai_infra_total_compu_city"]

highest_stress_model = df_model_stress.loc[
    df_model_stress["Average_Infra_Stress"].idxmax()
]

print(highest_stress_model)


#8. Total databse volume cross-verification
# Executing a direct SQL count query to verify the total volume of 15,000 inested rcords.
query = "SELECT COUNT(*) AS Total_Records FROM ai_infrastructure_data"

df_total = pd.read_sql(query, engine)

print(df_total)



#9. Automated visualization & local asset save
# Applying a seaborn theme to genrate chart and them actomatically to a local directory[cite; 7]

import os
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")

os.makedirs("charts", exist_ok=True)

# Top Stress Models Chart
if "avg_ai_infra_total_compu_city" in dataframes:

    df_models = (
        dataframes["avg_ai_infra_total_compu_city"]
        .sort_values(
            by="Average_Infra_Stress",
            ascending=False
        )
        .head(5)
    )

    plt.figure(figsize=(8, 4))

    sns.barplot(
        data=df_models,
        x="AI_Model_Deployed",
        y="Average_Infra_Stress",
        palette="flare"
    )

    plt.xlabel("AI Model")
    plt.ylabel("Avg Stress Rating")
    plt.xticks(rotation=15)
    plt.tight_layout()

    plt.savefig(
        "charts/top_stress_models.png",
        dpi=300
    )

    plt.close()

print("\nData analysis & plot generation completed successfully!")



# 10. Data Type Parsing, Memory Profiling & Optimization

print("\nDataframe Memory Usage & Optimization")

for view_name, df_view in dataframes.items():

    # Memory before optimization
    initial_memory = (
        df_view.memory_usage(deep=True).sum() / 1024
    )

    # Find text columns
    for col in df_view.select_dtypes(include=["str", "object"]).columns:

        # Convert repeated text values to category
        if df_view[col].nunique() / len(df_view) < 0.5:
            df_view[col] = df_view[col].astype("category")

    # Memory after optimization
    optimized_memory = (
        df_view.memory_usage(deep=True).sum() / 1024
    )

    print(
        f"View: {view_name} | "
        f"Memory Before: {initial_memory:.2f} KB | "
        f"Memory After: {optimized_memory:.2f} KB"
    )

print("\nAll 10 Python technical arguments successfully executed!")



#11. **Which regions require the highest power capacity to support AI infrastructure, and what
# does this indicate for future capacity planning?**

import os
import matplotlib.pyplot as plt
import seaborn as sns

# Create charts directory
os.makedirs("charts", exist_ok=True)

# Set visualization theme
sns.set_theme(style="whitegrid")


# ============================================================
# 1. Top 5 AI Models by Infrastructure Stress
# ============================================================

if "avg_ai_infra_total_compu_city" in dataframes:

    df_models = (
        dataframes["avg_ai_infra_total_compu_city"]
        .sort_values("Average_Infra_Stress", ascending=False)
        .head(5)
    )

    plt.figure(figsize=(9, 5))

    sns.barplot(
        data=df_models,
        x="Average_Infra_Stress",
        y="AI_Model_Deployed",
        hue="AI_Model_Deployed",
        palette="flare",
        legend=False
    )

    plt.title(
        "Top 5 AI Models by Infrastructure Stress",
        fontsize=13,
        fontweight="bold"
    )

    plt.xlabel("Average Infrastructure Stress")
    plt.ylabel("AI Model")

    plt.tight_layout()

    plt.savefig(
        "charts/1_top_stress_models.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 2. Regional Peak Power Capacity
# ============================================================

if "region_peak_capacity" in dataframes:

    df_region = (
        dataframes["region_peak_capacity"]
        .sort_values("Max_Power_Load_MW", ascending=False)
    )

    plt.figure(figsize=(9, 5))

    sns.barplot(
        data=df_region,
        x="Max_Power_Load_MW",
        y="Region",
        hue="Region",
        palette="viridis",
        legend=False
    )

    plt.title(
        "Maximum Power Load by Region",
        fontsize=13,
        fontweight="bold"
    )

    plt.xlabel("Maximum Power Load (MW)")
    plt.ylabel("Region")

    plt.tight_layout()

    plt.savefig(
        "charts/2_region_peak_capacity.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 3. Country Water Risk Analysis
# ============================================================

if "country_water_risk" in dataframes:

    df_water = (
        dataframes["country_water_risk"]
        .sort_values("High_Risk_Datacenters", ascending=False)
    )

    plt.figure(figsize=(9, 5))

    sns.barplot(
        data=df_water,
        x="High_Risk_Datacenters",
        y="Country",
        hue="Country",
        palette="Blues_r",
        legend=False
    )

    plt.title(
        "High-Risk Data Centers by Country",
        fontsize=13,
        fontweight="bold"
    )

    plt.xlabel("High-Risk Data Centers")
    plt.ylabel("Country")

    plt.tight_layout()

    plt.savefig(
        "charts/3_country_water_risk.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 4. Clean Energy Compliance
# ============================================================

if "clean_energy_compliance" in dataframes:

    df_energy = dataframes["clean_energy_compliance"]

    plt.figure(figsize=(8, 5))

    sns.barplot(
        data=df_energy,
        x="Compliance_Status",
        y="Total_Datacenters",
        hue="Compliance_Status",
        palette="Set2",
        legend=False
    )

    plt.title(
        "Data Centers by Clean Energy Compliance Status",
        fontsize=13,
        fontweight="bold"
    )

    plt.xlabel("Compliance Status")
    plt.ylabel("Number of Data Centers")

    plt.tight_layout()

    plt.savefig(
        "charts/4_clean_energy_compliance.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


# ============================================================
# 5. High Power Infrastructure Clusters
# ============================================================

if "high_power_clusters" in dataframes:

    df_clusters = (
        dataframes["high_power_clusters"]
        .sort_values(
            "AI_Infrastructure_Stress_Score",
            ascending=False
        )
        .head(10)
    )

    plt.figure(figsize=(10, 6))

    sns.scatterplot(
        data=df_clusters,
        x="Longitude",
        y="Latitude",
        hue="Region",
        size="AI_Infrastructure_Stress_Score",
        sizes=(60, 250),
        palette="deep"
    )

    plt.title(
        "Top High-Stress Infrastructure Clusters",
        fontsize=13,
        fontweight="bold"
    )

    plt.xlabel("Longitude")
    plt.ylabel("Latitude")

    plt.legend(
        title="Region",
        bbox_to_anchor=(1.05, 1),
        loc="upper left"
    )

    plt.tight_layout()

    plt.savefig(
        "charts/5_high_power_clusters.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()


print(
    "\nSuccessfully generated and saved all 5 analytical charts "
    "in the 'charts/' directory!"
)



