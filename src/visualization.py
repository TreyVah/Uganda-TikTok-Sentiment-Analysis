import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def generate_charts():
    # 1. Load the analyzed data
    try:
        df = pd.read_csv('data/processed/uganda_analysis.csv')
    except FileNotFoundError:
        print("Error: No processed data found!")
        return

    # 2. Categorize Sentiment for easier charting
    def get_label(score):
        if score > 0.05: return 'Positive'
        elif score < -0.05: return 'Negative'
        else: return 'Neutral'
    
    df['Sentiment_Type'] = df['Polarity'].apply(get_label)

    # 3. Setup the Visuals
    sns.set_theme(style="whitegrid")
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Plot A: Distribution of Polarity
    sns.histplot(df['Polarity'], bins=15, kde=True, ax=axes[0], color='skyblue')
    axes[0].set_title('Distribution of Sentiment Polarity')
    axes[0].set_xlabel('Polarity (-1 to 1)')

    # Plot B: Sentiment Categories
    sns.countplot(data=df, x='Sentiment_Type', ax=axes[1], palette='viridis', order=['Negative', 'Neutral', 'Positive'])
    axes[1].set_title('Comment Count by Sentiment Category')
    axes[1].set_xlabel('Sentiment Type')

    # 4. Save the results
    plt.tight_layout()
    plt.savefig('outputs/charts/sentiment_report.png')
    print("--- Mentoring: Charts generated and saved to outputs/charts/ ---")
    plt.show()