import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pandas.plotting import register_matplotlib_converters
register_matplotlib_converters()

# Step 1: Download the CSV automatically if not present
url = "https://raw.githubusercontent.com/fivethirtyeight/data/master/fcc-forum-pageviews/fcc-forum-pageviews.csv"
filename = "fcc-forum-pageviews.csv"

if not os.path.exists(filename):
    df_download = pd.read_csv(url)
    df_download.to_csv(filename, index=False)
    print(f"{filename} downloaded successfully!")
else:
    print(f"{filename} already exists.")

# Step 2: Load the data
df = pd.read_csv(filename, parse_dates=['date'], index_col='date')

# Step 3: Clean data by removing top/bottom 2.5% outliers
lower = df['value'].quantile(0.025)
upper = df['value'].quantile(0.975)
df = df[(df['value'] >= lower) & (df['value'] <= upper)]

# Step 4: Draw Line Plot
def draw_line_plot():
    fig, ax = plt.subplots(figsize=(15,5))
    ax.plot(df.index, df['value'], color='red')
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")
    fig.savefig('line_plot.png')
    return fig

# Step 5: Draw Bar Plot
def draw_bar_plot():
    df_bar = df.copy()
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month
    df_grouped = df_bar.groupby(['year','month'])['value'].mean().unstack()
    
    fig = df_grouped.plot(kind='bar', figsize=(15,7)).figure
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months", labels=['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'])
    fig.savefig('bar_plot.png')
    return fig

# Step 6: Draw Box Plots
def draw_box_plot():
    df_box = df.copy()
    df_box.reset_index(inplace=True)
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')
    df_box['month_num'] = df_box['date'].dt.month
    df_box = df_box.sort_values('month_num')
    
    fig, axes = plt.subplots(1,2, figsize=(20,6))
    
    sns.boxplot(x='year', y='value', data=df_box, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")
    
    sns.boxplot(x='month', y='value', data=df_box, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")
    
    fig.savefig('box_plot.png')
    return fig

# Step 7: Run all plots
if __name__ == "__main__":
    draw_line_plot()
    draw_bar_plot()
    draw_box_plot()
    plt.show()
