# Artist Feature Distribution Analysis

A comprehensive data analysis project that visualizes and analyzes the distribution of features within an enriched artist dataset from Electric Sheep Africa.

## 📊 Project Overview

This project explores the characteristics and patterns of 596 artists from various regions, with a focus on understanding their performance metrics, geographic distribution, and success patterns. The analysis provides insights into artist popularity, track production, hit ratios, and regional variations in the music industry.

## 📁 Dataset

**Source**: [Electric Sheep Africa - Artist Summary Dataset](https://huggingface.co/datasets/electricsheepafrica/artist_summary)

**File**: `enriched_artist_summary_20251030_154818.csv`

**Dataset Statistics**:
- **Total Artists**: 596
- **Features**: 12 columns
- **Countries**: Multiple African nations and international artists
- **Regions**: West Africa, East Africa, Southern Africa, North Africa, Central Africa, Unknown

## 🔧 Features

### Dataset Features

| Feature | Type | Description |
|---------|------|-------------|
| `artist_id` | String | Unique identifier for each artist |
| `artist_name` | String | Name of the artist |
| `country` | String | Country of origin |
| `region` | String | Geographic region |
| `track_count` | Integer | Total number of tracks |
| `avg_popularity` | Float | Average popularity score |
| `max_popularity` | Integer | Maximum popularity achieved |
| `hit_count` | Integer | Number of hit tracks |
| `recent_tracks` | Integer | Number of recent tracks |
| `classic_tracks` | Integer | Number of classic tracks |
| `avg_track_age` | Float | Average age of tracks |
| `hit_ratio` | Float | Ratio of hits to total tracks |

### Analysis Features

The analysis includes:

1. **Categorical Distribution Analysis**
   - Country and regional representation
   - Hit count categories
   - Track count distributions

2. **Numerical Feature Analysis**
   - Distribution histograms with statistical overlays
   - Skewness and kurtosis analysis
   - Outlier detection

3. **Correlation Analysis**
   - Feature relationship heatmap
   - Strong correlation identification

4. **Regional Performance Analysis**
   - Comparative metrics across regions
   - Geographic performance patterns

5. **Top Performers Analysis**
   - Rankings by various metrics
   - Success pattern identification

6. **Statistical Summary**
   - Comprehensive dataset overview
   - Key insights and patterns

## 🚀 Getting Started

### Prerequisites

- Python 3.7+
- Jupyter Notebook/Lab
- Required Python packages (see Requirements section)

### Installation

1. Clone or download this project
2. Install required packages:
   ```bash
   pip install pandas numpy matplotlib seaborn scipy
   ```

3. Launch Jupyter Notebook:
   ```bash
   jupyter notebook
   ```

4. Open `artist_feature_distribution.ipynb`

### Usage

1. **Run the Notebook**: Execute cells sequentially from top to bottom
2. **Explore Visualizations**: Each section generates different plots and insights
3. **Modify Analysis**: Feel free to customize plots or add additional analysis

## 📦 Requirements

```python
pandas >= 1.3.0
numpy >= 1.21.0
matplotlib >= 3.4.0
seaborn >= 0.11.0
scipy >= 1.7.0
jupyter >= 1.0.0
```

## 📁 Project Structure

```
├── README.md                           # Project documentation
├── artist_feature_distribution.ipynb   # Main analysis notebook
├── artist_feature_analysis.py         # Alternative Python script
├── enriched_artist_summary_20251030_154818.csv  # Dataset
└── requirements.txt                    # Package dependencies
```

## 🎯 Key Insights

### Dataset Overview
- **596 artists** analyzed across multiple African regions
- **West Africa** has the highest representation
- Most artists have **low to moderate popularity** scores
- **Track production** varies significantly among artists

### Regional Patterns
- **West African artists** dominate in numbers and some performance metrics
- Regional variations in **average popularity** and **hit ratios**
- Geographic clustering of successful artists

### Success Patterns
- **Hit ratio** correlates with overall popularity
- **Track count** doesn't always guarantee success
- **Recent tracks** vs **classic tracks** balance varies by artist

## 📊 Visualizations Generated

1. **Categorical Distributions**
   - Top 10 countries by artist count
   - Regional distribution pie chart
   - Hit count and track count categories

2. **Numerical Distributions**
   - 8 feature histograms with mean/median overlays
   - Statistical measures (skewness, kurtosis)

3. **Correlation Heatmap**
   - Feature relationship matrix
   - Strong correlation indicators

4. **Regional Analysis**
   - Average popularity by region
   - Track count comparison
   - Hit ratio analysis

5. **Top Performers**
   - Top 10 artists by various metrics
   - Performance rankings with country context

## 🔍 Analysis Sections

### Section 1: Data Loading & Preprocessing
- Load dataset from CSV
- Handle missing values
- Generate descriptive statistics

### Section 2: Categorical Features
- Analyze country and regional distributions
- Create categorical bins for numerical features
- Visualize categorical patterns

### Section 3: Numerical Features
- Generate distribution histograms
- Calculate statistical measures
- Identify distribution patterns

### Section 4: Correlation Analysis
- Create correlation matrix
- Visualize feature relationships
- Identify strong correlations

### Section 5: Regional Analysis
- Compare metrics across regions
- Identify geographic patterns
- Regional performance insights

### Section 6: Top Performers
- Rank artists by different metrics
- Identify success patterns
- Country-specific insights

### Section 7: Summary Statistics
- Comprehensive dataset overview
- Key insights and patterns
- Statistical summary

## 🛠️ Customization

### Adding New Analysis
You can extend the analysis by:
1. Adding new cells to the notebook
2. Creating additional visualizations
3. Implementing custom statistical tests
4. Adding machine learning models

### Modifying Visualizations
- Change plot styles and colors
- Adjust figure sizes
- Add custom annotations
- Export plots in different formats

## 📈 Potential Extensions

1. **Time Series Analysis**: Track popularity over time
2. **Machine Learning**: Predict artist success
3. **Network Analysis**: Artist collaboration patterns
4. **Genre Analysis**: Musical style distributions
5. **Market Analysis**: Regional market insights

## 🤝 Contributing

1. Fork the project
2. Create a feature branch
3. Add your improvements
4. Submit a pull request

## 📄 License

This project is for educational and research purposes. Please cite the dataset source if used in academic work.

## 📞 Contact

For questions or suggestions about this analysis:
- Dataset: [Electric Sheep Africa](https://huggingface.co/datasets/electricsheepafrica/artist_summary)
- Analysis: Created as part of data visualization and analysis project

## 🔗 Related Resources

- [Electric Sheep Africa Hugging Face](https://huggingface.co/electricsheepafrica)
- [African Music Industry Reports](https://example.com)
- [Data Visualization Best Practices](https://example.com)

---

**Note**: This analysis focuses on understanding patterns and distributions within the artist dataset. All visualizations and insights are generated from the provided dataset and are intended for exploratory data analysis purposes.
