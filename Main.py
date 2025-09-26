"""
This code was written by Lucas Moshoej as a part of the Master thesis: Investment Optimization of an Energy Capacity Portfolio using Stochastic Modelling

This file is used for calling cashflow and capacity data visualization functions
"""
#%%
"Libraries"
import os
#from gams import *
#import gams.transfer as gt
#import gdxpds
import numpy as np
import pandas as pd


#Correct the path, necessary for the program to find the correct modules
#Finding folder where script is located
current_folder = os.path.dirname(os.path.abspath(__file__))

#Setting folder as the working directory
os.chdir(current_folder)

#%% Loading in GDX file - this is as of yet not a working section
#I will look into this and the gams.transfer in branch
#m = gt.Container("timeseries_stoch_stochastic.gdx")
#gdx_file = r'C:\Users\lucas\Documents\KandidatPyt\ForEML\timeseries_stoch_stochastic.gdx'
#dataframes = gdxpds.to_dataframes(gdx_file)
#for symbol_name, df in dataframes.items():
#    print(f"Doing work with {symbol_name}\n{df}.")

#%% Import all functions defined for data loading and visualization 

from Batch_export_load import load_data # Sets delimiters and groups to ignore
from texttofloat import texttofloat 
from Costplots import costplot
from Capplots import Cap_bar_plot, CAPplot 
from Cashflow_functions import Cash_flow_bar_stoch_avg_with_stack, Cash_flow_bar_stoch_avg2, Cash_flow_bar_det
from ScatterofCashflowCap import scatter_return_stddeviation, scatter_capacity_stddeviation, det_return_and_cap
#Setting the main scenario you would like to analyze, relevant through some of the functions



#%%
#3 options: "timeseries_stoch_stochastic", "timeseries_stoch_spines", "deterministic"
scenarioChosen = ["timeseries_stoch_stochastic"]

"Cost data (only) plots"
filename = "Cost_related_attributes.csv"
Cost_data1 = load_data(filename)
Cost_data = texttofloat(Cost_data1) 

#Plotting cost values
variances_by_year, costs_data, income_data, milestone_years = costplot(Cost_data, scenarioChosen)

#%%
"Capacity plots"

#Runs range from 20 to 30, and describe what sensitivity analysis is being performed
#Set to '' to exclude the numbering
run = '' 

#%Cap table, Cash flow and plots
file_path = "Capacity values.csv"

#All 3 model types
scenarios = ["timeseries_stoch_stochastic","timeseries_stoch_spines", 'deterministic']

#Looping over all 3 scenarios, to get the installed capacities in each
for Scenarioname in scenarios:
    CAPplot(file_path, Scenarioname, run)


#%% 
"Cashflow plots"
#Runs range from 20 to 30, and describe what sensitivity analysis is being performed - list is stored in separate folder.
#Set to '' to exclude the numbering
run = ''
file_path = 'Cost_related_attributes.csv'

#Stochresults provide the categorized costs along with the min and max cashflow for the future scenarios
Stochresults, results = Cash_flow_bar_stoch_avg_with_stack(file_path, run)

#%tochresults2 provide the average costs with error bars across the future scenarios, with min and max cashflows
Stochresults2, results = Cash_flow_bar_stoch_avg2(file_path, run)

#Deterministic only has one future scenario, but otherwise provides the broken down costs same as Stochresults
detresults = Cash_flow_bar_det(file_path, run)

#%%
"Scatterplots of standard deviation and return as well as installed capacity across runs"
#The code here is super manually implemented in the current form, I realize that.
#It would requires ALL my .csv files for the different runs, 
#and as it was made quite late in the process I have not corrected this.
#So it was to limit the amount of files needed to visualize the idea, and for speed.

"Return vs standard deviation, the stochastic variants"

scenarios = ['timeseries_stoch_stochastic','timeseries_stoch_spines']
headers = ["1%", "Reference 3%", "6%", "10%", "No Gas", "CO2 Cap", "Vertical Bifacial", "Prob Climate", "Prob Cost & Climate"]
scatter_return_stddeviation(scenarios,headers)

"Capacity across runs for the stochastic variants"

technologies = ["Solar", "Onshore", "Offshore 8.4", "Offshore 20", "Gas", "Bifacial"]
#scenarios = ["1%", "Reference 3%", "6%", "10%", "No Gas", "CO2 Cap", "Vertical Bifacial", "Prob Change 1", "Prob Change 2"]

scatter_capacity_stddeviation(technologies,headers,scenarios)

"Deterministic variant of both the previous plot types"

headersdet = ["1%", "Reference 3%", "6%", "10%", "No Gas", "CO2 Cap", "Vertical Bifacial"]
det_return_and_cap(headersdet,technologies)





