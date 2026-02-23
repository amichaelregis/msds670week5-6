#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
# Amal Michael MSDS 670 Week 5-6 Matplotlib Project
# Ver 1.0 Feb 15 2026
# Ver 1.1 Feb 21 2026

"""
# %%

# plot1 : Top 10 Most Frequently Ordered Lab Tests

import pandas as pd
import matplotlib.pyplot as plt

# Load the dataset
df = pd.read_csv('Lab Results.csv')

clean_names = {
    'C. trachomatis and N. gonorrhoeae rRNA Panel PCR': 'CT/NG Panel (PCR)',
    'Hearing assessment - Routine (Pure tone audiometry)': 'Routine Audiometry (PTA)',
    'High-sensitivity fecal occult blood test': 'Fecal Occult Blood (hs)',
    'Chlamydia trachomatis Ag, ELISA': 'CT Antigen (ELISA)'
}

df['Test_Name'] = df['Test_Name'].replace(clean_names)


# Get the frequency of tests
test_counts = df['Test_Name'].value_counts().head(10).sort_values(ascending=True)

# Stateless method (Object-Oriented approach)
fig, ax = plt.subplots(figsize=(12, 7))

# Create the plot
bars = ax.barh(test_counts.index, test_counts.values, color='teal', edgecolor='black')

# Add labels and styling
ax.set_title('Top 10 Most Frequently Ordered Lab Tests', fontsize=16, fontweight='bold')
ax.set_xlabel('Count', fontsize=12)
# ax.set_ylabel('Test Name', fontsize=12)
ax.grid(False)

# Adding the counts to the end of the bars
for bar in bars:
    width = bar.get_width()
    ax.text(width + 3, bar.get_y() + bar.get_height()/2, 
            f'{int(width)}', 
            ha='left', va='center', fontsize=10)

# Finalize layout
fig.tight_layout()

# Save the image so it is displayed in the response
fig.savefig('most_frequent_tests.png')

# Output the data to the console for the user to see
print("Top 10 Most Frequently Ordered Lab Tests plotted")
# %%

# plot2 : Yearly Trends for Top 5 Most Frequent Tests

# Load the dataset
file_path = 'Lab Results.csv'
df = pd.read_csv(file_path)

clean_names = {
    'C. trachomatis and N. gonorrhoeae rRNA Panel PCR': 'CT/NG Panel (PCR)',
    'Hearing assessment - Routine (Pure tone audiometry)': 'Routine Audiometry (PTA)',
    'High-sensitivity fecal occult blood test': 'Fecal Occult Blood (hs)',
    'Chlamydia trachomatis Ag, ELISA': 'CT Antigen (ELISA)'
}

df['Test_Name'] = df['Test_Name'].replace(clean_names)

# Preprocess dates
df['Date_Collected'] = pd.to_datetime(df['Date_Collected'])
df['Year'] = df['Date_Collected'].dt.year

# Identify top 5 tests
top_5_tests = df['Test_Name'].value_counts().head(5).index.tolist()

# Prepare annual data
annual_data = df[df['Test_Name'].isin(top_5_tests)].groupby(['Year', 'Test_Name']).size().unstack(fill_value=0)

# Create the plot using the Stateless (Object-Oriented) method
fig, ax = plt.subplots(figsize=(12, 7))

for test in top_5_tests:
    ax.plot(annual_data.index, annual_data[test], marker='o', label=test, linewidth=2)

# Customizing the axes
ax.set_title('Yearly Trends for Top 5 Most Frequent Tests', fontsize=16, fontweight='bold')
ax.set_ylabel('Total Tests Ordered', fontsize=12)
ax.grid(False)
ax.xaxis.set_major_locator(plt.MaxNLocator(integer=True))

# Add Legend
ax.legend(
    title="Test Name", 
    loc='upper right',       # Anchors the legend to the top right corner
    fontsize='small',        # Controls the size of the labels
    title_fontsize='medium',  # Controls the size of the legend title
    frameon=False  # This removes the border box
)

# Finalize layout
fig.tight_layout()

# Save the image so it is displayed in the response
fig.savefig('yearly_trends.png')

# Output the data to the console for the user to see
print("Yearly Trends for Top 5 Most Frequent Tests plotted")

# %%

# plot3 : Lab Test Volume vs. Operational Turnaround Time 

# Load data
df = pd.read_csv('Lab Results.csv')

clean_names = {
    'C. trachomatis and N. gonorrhoeae rRNA Panel PCR': 'CT/NG Panel (PCR)',
    'Hearing assessment - Routine (Pure tone audiometry)': 'Routine Audiometry (PTA)',
    'High-sensitivity fecal occult blood test': 'Fecal Occult Blood (hs)',
    'Chlamydia trachomatis Ag, ELISA': 'CT Antigen (ELISA)'
}

df['Test_Name'] = df['Test_Name'].replace(clean_names)


# Preprocess dates and calculate Turnaround Time (TAT)
df['Date_Collected'] = pd.to_datetime(df['Date_Collected'])
df['Date_Resulted'] = pd.to_datetime(df['Date_Resulted'])
df['TAT_Hours'] = (df['Date_Resulted'] - df['Date_Collected']).dt.total_seconds() / 3600

# Filter out negative TAT and group by Test Name
test_stats = df[df['TAT_Hours'] >= 0].groupby('Test_Name').agg(
    Frequency=('Test_Name', 'count'),
    Avg_TAT=('TAT_Hours', 'mean')
).reset_index()

# Sort by frequency and take the top 15 for readability
top_stats = test_stats.sort_values(by='Frequency', ascending=False).head(15)

# Create the dual-axis plot (Stateless method)
fig, ax1 = plt.subplots(figsize=(14, 8))

# 1. Bar chart for Frequency
color_bar = 'steelblue'
bars = ax1.bar(top_stats['Test_Name'], top_stats['Frequency'], color=color_bar, alpha=0.7, label='Frequency of Orders')
# ax1.set_xlabel('Lab Test Name', fontsize=12)
ax1.set_ylabel('Number of Orders (Frequency)', color=color_bar, fontsize=12)
ax1.tick_params(axis='y', labelcolor=color_bar)
ax1.set_xticklabels(top_stats['Test_Name'], rotation=45, ha='right')

# 2. Overlay Line chart for Avg Turnaround Time
ax2 = ax1.twinx()  # Instantiate a second axes that shares the same x-axis
color_line = 'darkred'
ax2.plot(top_stats['Test_Name'], top_stats['Avg_TAT'], color=color_line, marker='o', linewidth=2, label='Avg Turnaround Time')
ax2.set_ylabel('Average Turnaround Time (Hours)', color=color_line, fontsize=12)
ax2.tick_params(axis='y', labelcolor=color_line)

# Titles and Layout
ax1.set_title('Lab Test Volume vs. Operational Turnaround Time (Top 15 Tests)', fontsize=16, fontweight='bold', pad=20)
fig.tight_layout()

# Save image
fig.savefig('frequency_and_tat_overlay.png')

# Output the data to the console for the user to see
print("Lab Test Volume vs. Operational Turnaround Time plotted")

