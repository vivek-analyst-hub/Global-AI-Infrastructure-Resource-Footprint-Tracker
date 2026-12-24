**🌐 Global AI Infrastructure & Resource 👣 Footprint Tracker**
An end-to-end data analytics project focused on analyzing global AI infrastructure capacity, resource consumption, environmental footprint, and infrastructure stress using SQL, Python, and Power BI.

📌 Overview
The rapid expansion of AI infrastructure increases demand for computing capacity, electricity, water, and supporting resources. Understanding these requirements is important for evaluating infrastructure growth, resource utilization, and environmental impact.
This project analyzes AI infrastructure telemetry data covering 2022–2026, with a focus on regional capacity distribution, energy demand, water consumption, carbon emissions, infrastructure stress, and clean energy utilization.
The analysis combines SQL-based data exploration, Python data processing, and interactive Power BI reporting to present infrastructure and resource-related metrics in a structured analytical framework.

🎯 Business Objectives
- Analyze AI infrastructure capacity and its distribution across regions.
- Evaluate power demand and resource consumption patterns.
- Examine water usage and regional water stress.
- Assess carbon emissions and environmental footprint.
- Identify infrastructure clusters with elevated stress levels.
- Analyze clean energy utilization across infrastructure locations.
- Enable interactive exploration of infrastructure metrics through a Power BI dashboard.
- 
📂 Dataset
The project uses a synthetically generated AI infrastructure dataset created with Google Gemini for analytical and portfolio development purposes.
AttributeDetailsDataset TypeSyntheticDataset GenerationGoogle GeminiCoverage Period2022–2026Records15,000Attributes17FormatCSV

📋 Data Attributes
The dataset includes infrastructure, operational, geographical, and environmental attributes:
- Infrastructure Identification: Cluster Node ID, Year
- AI Workload Information: AI Model Deployed, AI Provider Host, AI Workload Category
- Geographical Information: City, Country, Region, Latitude, Longitude
- Computing & Energy: Compute Capacity (H100 Equivalent), Power Load (MW)
- Environmental Metrics: Water Usage, CO₂ Emissions, Water Stress Index
- Infrastructure Risk: AI Infrastructure Stress Score
- Sustainability: Clean Energy Share (%)
Data Disclaimer: The dataset is synthetically generated and does not represent verified operational measurements or actual infrastructure records from real-world AI data centers.

🛠️ Technology Stack
TechnologyApplication📗 Microsoft ExcelData Inspection, Cleaning & Preparation🐬 MySQLData Storage, SQL Queries & Analytical Views🐍 PythonData Processing, Validation & Analysis🐼 PandasData Manipulation & Transformation🔢 NumPyNumerical Computation📈 MatplotlibData Visualization🎨 SeabornStatistical Data Visualization🖥️ PyCharmPython Development Environment📊 Power BIInteractive Dashboard & Business Intelligence

🔄 Data Analytics Workflow
The project follows a structured analytics workflow:
Dataset → Excel → MySQL → Python → Power BI

📗 Data Preparation | Excel
- Inspected the dataset structure and attributes.
- Checked for duplicate records in Excel.
- Applied filters to check for blank columns and missing values.
- Reviewed data consistency and formatting.
- Prepared the dataset for database integration.
- 
🐬 SQL Analysis | MySQL
- Imported the dataset into MySQL.
- Developed analytical queries and SQL views.
- Examined infrastructure capacity, power demand, and resource consumption.
- Analyzed regional water stress and infrastructure risk.
- Prepared aggregated datasets for downstream analysis.
- 
🐍 Data Processing & Analysis | Python
- Established a database connection to MySQL.
- Extracted analytical datasets using SQL views.
- Processed and analyzed data using Pandas and NumPy.
- Performed record count and structural validation.
- Reviewed data types and categorical attributes.
- Conducted memory profiling and data optimization.
- Developed supporting visualizations to examine infrastructure and resource-related patterns.
- 
📊 Business Intelligence | Power BI
Developed an interactive dashboard to consolidate infrastructure, operational, and environmental metrics into a unified analytical view.
The dashboard supports regional comparison, infrastructure monitoring, resource utilization analysis, and interactive exploration of trends.

🔍 SQL Analysis Areas
The SQL layer includes analytical views designed to examine:
- City-Level Infrastructure Metrics
- Regional Computing Capacity
- Power Demand and Infrastructure Load
- Water Usage and Water Stress
- Country-Level Resource Risk
- Geographical Infrastructure Clusters
- High-Power Infrastructure Locations
- Infrastructure Stress Indicators
- Clean Energy Utilization
- Regional Resource Consumption
- 
📈 Python Analysis
Python was used to retrieve and analyze SQL-based datasets, validate data structure, and generate supporting visualizations.
📊 Supporting Visualizations
- Top 5 AI Models by Infrastructure Stress
- Maximum Power Load by Region
- High-Risk Data Centers by Country
- Clean Energy Compliance Distribution
- High-Stress Infrastructure Clusters
These visualizations support the exploration of infrastructure concentration, resource demand, and stress-related patterns.

📊 Power BI Dashboard
🌐 Global AI Infrastructure & Resource Footprint Tracker
The dashboard presents a consolidated view of AI infrastructure capacity, resource consumption, and environmental indicators.

📌 Key Metrics
- Total Compute Capacity
- Total Power Capacity
- Estimated CO₂ Emissions
- Water Usage
- Infrastructure Health & Risk
- AI Infrastructure Stress Index
📉 Dashboard Components

- Global AI Compute Distribution
- Top 5 Regions by Compute Capacity
- AI Infrastructure Stress Index
- Compute Capacity vs. Power Demand (2022–2026)
- Resource Footprint Breakdown
- Carbon Intensity by Region
- AI Infrastructure Build-Out Timeline
- What-If Simulation Panel
- Key Insights
- 
🎛️ Interactive Filters
- Year
- Region
- Country
- AI Provider Host
- AI Workload Category
- 
The dashboard enables users to filter infrastructure data, compare regional performance, and explore resource utilization patterns across the selected reporting period.

💡 Project Outcomes
- Established a multi-tool analytics workflow integrating Excel, MySQL, Python, and Power BI.
- Structured infrastructure data for SQL-based analytical exploration.
- Examined regional differences in computing capacity and resource demand.
- Developed Python-based data validation and visualization processes.
- Consolidated infrastructure and environmental metrics into an interactive BI dashboard.
- 
📁 Repository Contents
- Synthetic dataset
- SQL analytical views
- Python analysis script
- Power BI dashboard
- Project documentation

## 📥 Download Power BI Dashboard (.pbix)
Note: Due to the large file size of the Power BI dashboard (.pbix), it is hosted via Google Drive instead of being uploaded directly to GitHub.
- [Download Global AI Infrastructure & Resource Footprint Tracker (.pbix)](https://drive.google.com/drive/folders/1-_2MhCJ2nHB6j9hcQ8ih2t_G9APybt4j?usp=sharing)

🎓 Skills & Competencies
SQL · MySQL · Python · Pandas · NumPy · Excel · Data Cleaning · Data Validation · Exploratory Data Analysis · Data Visualization · Power BI · KPI Development · Dashboard Design · Analytical Reporting

🚀 Project Context
This project was developed as an independent data analytics portfolio project to demonstrate the application of analytical tools and techniques to a structured AI infrastructure dataset.
The dataset is synthetic, and the analysis is intended for portfolio demonstration and exploratory purposes rather than actual operational, environmental, or investment decision-making.


👨‍💻 Author

Vivek Mahour

Aspiring Data Analyst



