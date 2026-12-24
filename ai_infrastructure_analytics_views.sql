CREATE DATABASE ai_infra_analytics;

USE ai_infra_analytics;

#Query-1.What us the total count of verified records loaded into the ai_infrastructure_data table?

CREATE VIEW total_record_count AS
SELECT COUNT(*)AS total_reords 
FROM ai_infrastructure_data;

SELECT * FROM total_record_count;

#Query-2.What is the average water stress index and tota; power draw by region?

CREATE VIEW regional_avg_water_total_power AS
SELECT
	region,
    ROUND(AVG(water_usage_million_Liters), 1) AS Average_Water_Usage_ML,
    ROUND(SUM(power_load_mw), 0) AS Total_Power_Load_MW
FROM ai_infrastructure_data
GROUP BY region;

SELECT * FROM regional_avg_water_total_power;


#Query-3.What is the average infrastructure stress score amd total computer capacity per AI model?

CREATE VIEW avg_ai_infra_total_compu_city AS
SELECT 
	AI_Model_Deployed,
    ROUND(AVG(AI_Infrastructure_Stress_Score), 1) AS Average_Infra_Stress,
    ROUND(SUM(Compute_Capacity_H100_Eq), 1) AS Total_H100_Units
FROM ai_infrastructure_data
GROUP BY AI_Model_Deployed;

SELECT * FROM avg_ai_infra_total_compu_city;


#Query-4.What is the yearly trend of total power load and total Co2 emission?

CREATE VIEW yarly_power_co2_total AS
SELECT 
	Year,
    ROUND(SUM(power_Load_MW), 0) AS Total_Power_Load_MW,
    ROUND(SUM(CO2_Emissions_MT), 0) AS Total_CO2_Emissions
FROM ai_infrastructure_data
GROUP BY Year;

SELECT * FROM yarly_power_co2_total;


#Query-5.What is the average vlean energy share percentage and total number of cluster nodes per ai provider host?

CREATE VIEW avg_energy_total_nodes AS
SELECT 
	AI_Provider_Host,
    Round(AVG(Clean_Energy_Share_Pct), 1) AS Average_Clean_Energy_Pct,
    COUNT(Cluster_Node_ID) AS Total_Nodes
FROM ai_infrastructure_data
GROUP BY AI_Provider_Host;

SELECT * FROM avg_energy_total_nodes;


#Query-6.What is the total power load and average infrastructure stress score per ai workload category>?

CREATE VIEW work_power_stress AS
SELECT 
	AI_Workload_Category,
    ROUND(SUM(power_Load_MW)) AS Total_Power_Load_MW,
    ROUND(AVG(AI_Infrastructure_Stress_Score), 0) AS Average_Infra_Stess
FROM ai_infrastructure_data
GROUP BY AI_Workload_Category;

SELECT * FROM work_power_stress;


#Query-7.What is the total water usage and count of datacenters in high water stree region (water stress index >3.0) per country?

CREATE VIEW country_water_risk AS
SELECT 
	Country,
    COUNT(*) AS High_Risk_Datacenters,
    ROUND(SUM(water_usage_million_Liters), 0) as Total_Water_Usage_ML
from ai_infrastructure_data
WHERE Water_Stress_Index > 3.0
GROUP BY Country;

SELECT * FROM country_water_risk;



#Query-8. Whart is the total power load and datacenter countt categoixed by high clean energy compliance (>80%) versus grid datacenter risk (<=80%)? 

CREATE VIEW clean_energy_compliance AS
SELECT
    CASE
        WHEN Clean_Energy_Share_Pct > 50
        THEN 'High Compliance (>50%)'
        ELSE 'Grid Dependent Risk (<=50%)'
    END AS Compliance_Status,
    
    COUNT(*) AS Total_Datacenters,
    ROUND(SUM(Power_Load_MW), 0) AS Total_Power_Load_MW

FROM ai_infrastructure_data

GROUP BY
    CASE
        WHEN Clean_Energy_Share_Pct > 50
        THEN 'High Compliance (>50%)'
        ELSE 'Grid Dependent Risk (<=50%)'
    END;
    
    SELECT * FROM Clean_Energy_Compliance;
    
    
    
#Query-9. What is the maximum infrastructure stress score and maximum power load per rtegion?

CREATE VIEW region_peak_capacity AS
SELECT 
	Region,
    MAX(AI_Infrastructure_Stress_Score) AS Max_Stress_Score,
    MAX(Power_Load_MW) AS Max_Power_Load_MW,
    COUNT(*) as Total_Clusters
FROM ai_infrastructure_data
GROUP BY Region;

SELECT * FROM region_peak_capacity;


#Query-10. What are the geographical boundaries (min/max latitude and longitude) and total cluster count each region? 

CREATE VIEW geog_cluster_analysis AS
SELECT 
	Country, City,
    MIN(Latitude) AS Min_Latitude,
    MAX(Latitude) AS MAX_Latitude,
    MIN(Longitude) AS Min_Longitude,
    MAX(Longitude) AS Max_Longitude,
    COUNT(*) AS Total_Clusters
FROM ai_infrastructure_data
GROUP BY Country, City;

SELECT * FROM geog_cluster_analysis;



#Query-11. Which data centers have a power load above 50 MW, and what are their location and AI infrastructure stress scores?

CREATE VIEW High_Power_Clusters AS
SELECT 
	Cluster_Node_ID,
	Region, Country,
    Latitude,
    Longitude,
    Power_Load_MW
    AI_Infrastructure_Stress_Score
FROM ai_infrastructure_data
WHERE  Power_Load_MW > 50;

SELECT * FROM  High_Power_Clusters;



#Query-12. What is the total number of data centers, total power load, and average infrastructure stress score for each country and city?

CREATE VIEW City_Infra_Overview AS
SELECT
    Country,
    City,
    COUNT(*) AS Total_Datacenters,
    ROUND(SUM(Power_Load_MW), 0) AS Total_Power_Load_MW,
    ROUND(AVG(AI_Infrastructure_Stress_Score), 1) AS Average_Stress_Score
FROM ai_infrastructure_data
GROUP BY Country, City;

SELECT * FROM city_infra_overview;



#Query-13.What is the total number of data centers, total water usage, and peak water stress index for each country and city? 

CREATE VIEW City_Water_Stress AS
SELECT
    Country,
    City,
    COUNT(*) AS Datacenter_Count,
    ROUND(SUM(Water_Usage_Million_Liters), 0) AS Total_Water_Usage_ML,
    MAX(Water_Stress_Index) AS Peak_Water_Stress_Index
FROM ai_infrastructure_data
GROUP BY Country, City
HAVING COUNT(*) > 5;

SELECT * FROM City_Water_Stress;