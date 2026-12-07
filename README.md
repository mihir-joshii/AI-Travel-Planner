# ✈️ AI Travel Planner

An intelligent, rule-based travel planning application that generates personalized travel itineraries, recommends tourist attractions, suggests regional cuisine, and estimates trip expenses based on user preferences and budget.

## 📌 Project Overview

Planning a trip involves researching destinations, selecting tourist attractions, finding regional food, estimating expenses, and organizing activities according to available time and budget.

**AI Travel Planner** simplifies this process using Python, Streamlit, and a Rule-Based Intelligent Agent based on Symbolic AI.

Users can enter their destination, travel interests, trip duration, budget, number of travellers, and dietary preferences. Based on these inputs, the application generates suitable attraction recommendations, a day-wise itinerary, regional food suggestions, and an estimated budget.

The application also provides visual representations of expenses to help users understand and compare their estimated trip costs with their available budget.

## 🎯 Objectives

- Generate personalized, day-wise travel itineraries.
- Recommend tourist attractions based on user preferences.
- Suggest regional cuisine according to destination and dietary preferences.
- Estimate expenses for attractions, food, accommodation, and local transportation.
- Compare estimated expenses with the user's travel budget.
- Display expense distribution and budget comparison through charts.
- Provide an interactive and user-friendly travel planning interface.

## ✨ Key Features

### 1. Personalized Travel Planning
Users can specify their destination, trip duration, number of travellers, budget, interests, and dietary preferences.

### 2. Tourist Attraction Recommendations
Recommends suitable tourist attractions based on user preferences, entrance fees, and ratings.

### 3. Day-Wise Itinerary Generation
Organizes recommended attractions into a structured itinerary according to the selected trip duration.

### 4. Regional Food Recommendations
Suggests regional dishes based on the destination and dietary preferences.

### 5. Budget Estimation
Calculates estimated expenses, including:
- Attraction entrance fees
- Food expenses
- Accommodation expenses
- Local transportation expenses

### 6. Budget Visualization
Uses Matplotlib to display expense distribution and budget comparison charts.

### 7. Explainable Recommendations
Uses predefined condition-action rules to determine why particular attractions and travel options are recommended.

## 🧠 AI Approach

The project uses **Symbolic AI through a Rule-Based Intelligent Agent**.

The system follows deterministic condition-action rules to process user preferences and generate recommendations.

The general workflow is:

1. Accept travel preferences from the user.
2. Load the unified travel dataset.
3. Filter attractions and cuisine records according to user inputs.
4. Apply predefined rules to identify suitable recommendations.
5. Generate a day-wise travel itinerary.
6. Calculate estimated travel expenses.
7. Display recommendations, itinerary details, and budget visualizations.

The system does not train a machine learning or deep learning model. It demonstrates the working of a rule-based intelligent agent.

## 📊 Dataset

The application uses a unified CSV dataset named:

`travel_planner_unified.csv`

| Property | Details |
|---|---|
| Dataset Name | Travel Planner Unified |
| Source | Kaggle |
| Format | CSV |
| Records | 2,210 |
| Features | 28 columns |
| File Size | Approximately 0.50 MB |

The dataset contains information related to tourist attractions, regional cuisine, travel plans, and routes across India.

Some important dataset attributes include:

- Attraction and destination names
- City, state, and region
- Categories and ratings
- Entrance fees and visiting duration
- Dietary preferences
- Regional dishes and ingredients
- Transportation and accommodation information

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Dataset loading, filtering, and processing |
| Matplotlib | Expense visualization |
| Jupyter Notebook | Data exploration and project implementation |
| CSV | Dataset storage |

## 📸 Application Screenshots

### 1. Main Dashboard
Displays the travel planning interface and user preference inputs.

![Main Dashboard](screenshots/dashboard.png)

### 2. Recommended Attractions
Displays tourist attractions recommended according to the selected preferences.

![Recommended Attractions](screenshots/recommendations.png)

### 3. Day-Wise Travel Itinerary
Displays the generated travel itinerary organized by day.

![Day-Wise Itinerary](screenshots/itinerary.png)

### 4. Estimated Trip Budget
Displays the estimated expenses and overall budget summary.

![Budget Summary](screenshots/budget-summary.png)

### 5. Food Recommendations and Expense Charts
Displays regional food suggestions and visual representations of travel expenses.

![Food Recommendations and Expense Charts](screenshots/food-recommendations.png)

## 📁 Project Structure

```text
AI-Travel-Planner/
│
├── screenshots/
│   ├── dashboard.png
│   ├── recommendations.png
│   ├── itinerary.png
│   ├── budget-summary.png
│   └── food-recommendations.png
│
├── Docs/
│   └── AI Travel Planner DOCS.pdf
│
├── app.py
├── AI_Travel_Planner.ipynb
├── travel_planner_unified.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/mihir-joshii/AI-Travel-Planner.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Travel-Planner
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default browser. If it does not open automatically, visit:

`http://localhost:8501`

## 📓 Jupyter Notebook

The repository also includes:

`AI_Travel_Planner.ipynb`

The notebook demonstrates the project implementation and related data-processing steps.

It can be opened using Jupyter Notebook or JupyterLab.

## ⚠️ Limitations and Disclaimer

- This project is developed for educational purposes.
- It is not a real-time travel booking or navigation system.
- Recommendations depend on the available dataset and predefined rules.
- Estimated expenses are based on dataset information and predefined assumptions.
- Actual travel costs, availability, and conditions may vary.

## 🚀 Future Enhancements

- Integration with real-time weather information.
- Integration with live maps and route services.
- Real-time hotel and transportation price information.
- More advanced personalization options.
- Integration with travel booking platforms.

## 👨‍💻 Author

**Mihir Joshi**

- GitHub: [mihir-joshii](https://github.com/mihir-joshii)

---

⭐ If you find this project interesting, consider giving the repository a star!