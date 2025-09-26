"""
This code was written by Lucas Moshoej as a part of the Master thesis: Investment Optimization of an Energy Capacity Portfolio using Stochastic Modelling

The code produces scatter plots for the average cashflow returns over the standard deviation of the runs as well as the capacity installed. 
"""
import matplotlib.pyplot as plt
import numpy as np
#%%
# Data from the table
#scenarios = ['timeseries_stoch_stochastic','timeseries_stoch_spines']
#headers = ["1%", "Reference 3%", "6%", "10%", "No Gas", "CO2 Cap", "Vertical Bifacial", "Prob Climate", "Prob Cost & Climate"]

def scatter_return_stddeviation(scenarios,headers):
    S = 10
    M = 14
    L = 16

    for scenario in scenarios:
        if scenario=='timeseries_stoch_stochastic': 
            means = [916.11, 710.33, 445.11, 199.15, 440.89, 756.67, 861.22, 755.56, 756.00]
            std_devs = [90.99, 114.51, 83.18, 29.55, 216.99, 153.89, 102.27, 73.47, 73.36]
        else:
            means = [775,574,301,186,267,613,765,626,0]
            std_devs = [84,91,19,0,204,159,94,39,0]

        # Colors for each category
        colors = [
            "red", "blue", "green", "orange", "purple", 
            "brown", "pink", "cyan", "teal"
            ]

        # Create scatter plot
        plt.figure(figsize=(10, 6)) 
        if scenario == 'timeseries_stoch_stochastic':
            split_x = 114.51
            split_y = 710.33
            plt.axvline(x=split_x, color='blue', linestyle='dotted', linewidth=2)
            plt.axhline(y=split_y, color='blue', linestyle='dotted', linewidth=2)
        for i in range(len(headers)):
            plt.scatter(std_devs[i], means[i], color=colors[i], label=headers[i], s=100)

        # Add labels and title
        plt.xlabel("Standard Deviation of return", fontsize=L)
        plt.ylabel("Average Return over model horizon", fontsize=L)
        plt.yticks(fontsize=L)
        plt.xticks(fontsize=L)
        #plt.title(f"{scenario} Average return against spread", fontsize=14)
        plt.legend(title="Model runs", bbox_to_anchor=(1.05, 1), loc='upper left', fontsize=M)
        plt.xlim(-10,225)
        plt.ylim(150,1000)
        plt.grid(True)

        # Display plot
        plt.tight_layout()
        #plt.savefig(f'{scenario} Return Overview.png', bbox_inches='tight')
        plt.show()
    return
#%%
def scatter_capacity_stddeviation(technologies,scenarios,scenarios2):
    M=16
    L = 18
    # Data from the table
    #technologies = ["Solar", "Onshore", "Offshore 8.4", "Offshore 20", "Gas", "Bifacial"]
    #scenarios = ["1%", "Reference 3%", "6%", "10%", "No Gas", "CO2 Cap", "Vertical Bifacial", "Prob Change 1", "Prob Change 2"]
    #scenarios2 = ['timeseries_stoch_stochastic','timeseries_stoch_spines']
    colors = ["orange", "limegreen", "lightseagreen", "purple", "black", "gold"]

    for name in scenarios2:
        if name=='timeseries_stoch_stochastic':
            mean_values = [
                [0.96, 0.88, 0.81, 0.56, 0.93, 0.94, 0.25, 0.93, 0.93],       # Solar
                [0.35, 0.31, 0.16, 0.01, 0.40, 0.26, 0.19, 0.29, 0.29],       # Onshore
                [0.15, 0.10, 0.05, 0.00, 0.16, 0.15, 0.09, 0.12, 0.12],       # Offshore 8.4
                [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],       # Offshore 20
                [0.32, 0.33, 0.34, 0.38, 0.00, 0.27, 0.31, 0.32, 0.32],       # Gas
                [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.75, 0.00, 0.00]        # Bifacial
                ]

            # Standard deviation values for each technology across scenarios
            std_values = [
                [0.08, 0.11, 0.14, 0.29, 0.11, 0.12, 0.10, 0.13, 0.13],       # Solar
                [0.14, 0.13, 0.11, 0.03, 0.19, 0.08, 0.16, 0.08, 0.08],       # Onshore
                [0.04, 0.06, 0.05, 0.00, 0.08, 0.03, 0.13, 0.06, 0.06],       # Offshore 8.4
                [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.02, 0.00, 0.00],       # Offshore 20
                [0.02, 0.02, 0.03, 0.02, 0.00, 0.02, 0.00, 0.03, 0.03],       # Gas
                [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.03, 0.00, 0.00]        # Bifacial
                ]
            # Create scatter plot
            plt.figure(figsize=(12, 8))
            for i, tech in enumerate(technologies):
                for j, scenario in enumerate(scenarios):
                    plt.errorbar(
                        x=scenario, 
                        y=mean_values[i][j], 
                        yerr=std_values[i][j], 
                        fmt='o', 
                        color=colors[i], 
                        label=tech if j == 0 else "",  # Only label once per technology
                        capsize=3
                        )   

            # Add labels and title
            plt.xlabel("Model runs", fontsize=L)
            plt.ylabel("Capacity (GW)", fontsize=L)
            #plt.title("Scatter Plot of Capacity vs. Scenario with Standard Deviation Error Bars", fontsize=14)
            plt.xticks(rotation=45,fontsize=L)
            plt.yticks(fontsize=L)
            plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left',fontsize=L)
            plt.grid(True)

            # Display plot
            plt.tight_layout()
            #plt.savefig(f'{name} Capacity Overview.png', bbox_inches='tight')
            plt.show()
        else:
            # Mean values for each technology across scenarios
            mean_values = [
                [0.87, 0.74, 0.66, 0.00, 0.73, 0.80, 0.01, 0.78, 0.78],  # Solar
                [0.19, 0.10, 0.00, 0.00, 0.20, 0.13, 0.04, 0.08, 0.08],  # Onshore
                [0.19, 0.17, 0.02, 0.00, 0.20, 0.17, 0.11, 0.17, 0.17],  # Offshore 8.4
                [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],  # Offshore 20
                [0.34, 0.34, 0.39, 0.40, 0.00, 0.28, 0.32, 0.33, 0.33],  # Gas
                [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.84, 0.00, 0.00]   # Bifacial
                ]
            # Create scatter plot
            plt.figure(figsize=(12, 8))
            for i, tech in enumerate(technologies):
                for j, scenario in enumerate(scenarios):
                    plt.scatter(
                        x=scenario, 
                        y=mean_values[i][j], 
                        color=colors[i], 
                        label=tech if j == 0 else ""  # Only label once per technology
                        )

            # Add labels and title
            plt.xlabel("Model runs", fontsize=L)
            plt.ylabel("Capacity (GW)", fontsize=L)
            #plt.title("Scatter Plot of Capacity vs. Scenario (Mean Values Only)", fontsize=14)
            plt.xticks(rotation=45,fontsize=L)
            plt.yticks(fontsize=L)
            plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left',fontsize=M)
            plt.grid(True)
            
            # Display plot
            plt.tight_layout()
            #plt.savefig(f'{name} Capacity Overview.png', bbox_inches='tight')
            plt.show()

    return
#import matplotlib.pyplot as plt
#%%DETERMINISTIC

def det_return_and_cap(scenarios,technologies):
    S = 10
    M = 14
    L = 16
    #scenarios = ["1%", "Reference 3%", "6%", "10%", "No Gas", "CO2 Cap", "Vertical Bifacial"]

    # Cashflow data (Mean row)
    cashflow_mean = [922, 687, 337, 176, 511, 711, 701]

    # Capacity data
    #technologies = ["Solar", "Onshore", "Offshore 8.4", "Offshore 20", "Gas", "Bifacial"]
    mean_values = [
        [0.75298296, 0.67, 0.622378395, 0.13263886, 0.616597138, 0.671085197, 0.308378857],  # Solar
        [0.298518627, 0.27, 0.265620598, 0.0, 0.265914867, 0.277405989, 0.252876682],        # Onshore
        [0.213839459, 0.18, 0.0, 0.0, 0.226621594, 0.212483009, 0.178062987],               # Offshore 8.4
        [0.008186432, 0.0, 0.0, 0.0, 0.086466563, 0.033490268, 0.0],                        # Offshore 20
        [0.259660304, 0.28, 0.336229907, 0.391102116, 0.0, 0.250853718, 0.275264275],       # Gas
        [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.429067636]                                         # Bifacial
        ]

    # Colors for each technology
    #colors = ["red", "blue", "green", "orange", "purple", "pink"]
    colors = ["orange", "limegreen", "lightseagreen", "purple", "black", "gold"]
    # Plot 1: Cashflow Plot
    # Colors for each category
    colorscash = [
        "red", "blue", "green", "orange", "purple", 
        "brown", "pink"
        ]
    plt.figure(figsize=(10, 6))
    plt.scatter(scenarios, cashflow_mean, color=colorscash)
    #plt.scatter(scenarios, cashflow_mean, color="darkcyan", linestyle="dashed", marker="o")
    plt.xlabel("Model runs", fontsize=L)
    plt.ylabel("Cashflow [MEURO]", fontsize=L)
    #plt.title("Cashflow Mean Values per Scenario", fontsize=14)
    plt.xticks(rotation=45, fontsize =L)
    plt.yticks(fontsize=M)
    plt.grid(True)
    plt.tight_layout()
    plt.show()

    # Plot 2: Capacity Plot
    plt.figure(figsize=(12, 8))
    for i, tech in enumerate(technologies):
        plt.scatter(
            x=scenarios, 
            y=mean_values[i], 
            color=colors[i], 
            label=tech
            )

    # Add labels and title
    plt.xlabel("Model runs", fontsize=L)
    plt.ylabel("Capacity [GW]", fontsize=L)
    #plt.title("Capacity Mean Values per Scenario", fontsize=14)
    plt.xticks(rotation=45, fontsize=L)
    plt.yticks(fontsize=L)
    #plt.legend(title="Technologies", bbox_to_anchor=(1.05, 1), loc='upper left',fontsize=M)
    plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left',fontsize=M)
    plt.grid(True)
    plt.tight_layout()
    plt.show()
    return