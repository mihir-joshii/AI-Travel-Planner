# ✈️ AI Travel Planner

An intelligent, rule-based travel planning application that generates personalized travel itineraries based on destination, travel interests, budget, number of travellers, and dietary preferences.

The application uses **Artificial Intelligence concepts, particularly Intelligent Agents and Symbolic AI**, to recommend tourist attractions, organize day-wise itineraries, estimate travel expenses, and suggest regional cuisines across Indian destinations.

---

## 📌 Project Overview

Planning a trip involves selecting destinations, finding suitable attractions, managing expenses, and exploring local food options.

The AI Travel Planner simplifies this process through a rule-based intelligent agent that evaluates user preferences and generates a structured travel plan.

The system uses a unified CSV dataset as its knowledge base and applies predefined condition-action rules to generate explainable recommendations.

## 🎯 Project Objectives

- Generate personalized travel recommendations based on user preferences.
- Recommend tourist attractions according to destination and interests.
- Create organized day-wise travel itineraries.
- Estimate trip expenses based on the number of travellers and travel duration.
- Suggest regional cuisines based on destination and dietary preferences.
- Demonstrate the practical implementation of Intelligent Agents and Symbolic AI.

---

## ✨ Key Features

### 1. Personalized Travel Recommendations
- Select destinations from the available Indian cities.
- Choose travel interests such as historical places, spirituality, nature, wildlife, and entertainment.
- Filter attractions based on entrance fees and budget.
- Rank recommendations according to ratings.

### 2. Intelligent Day-Wise Itinerary
- Automatically generates a structured travel schedule.
- Organizes activities into Morning, Afternoon, and Evening.
- Supports multiple travel days.
- Avoids duplicate attraction recommendations.

### 3. Budget Estimation
Calculates estimated travel expenses using:

| Expense Category | Calculation |
|---|---|
| Entrance Fees | Attraction fees × Number of travellers |
| Food | ₹500 per person per day |
| Hotel | ₹1,500 per room per night |
| Local Transport | ₹300 per person per day |

The application also displays the estimated total expenditure and remaining budget.

### 4. Regional Food Recommendations
- Suggests regional dishes based on the destination state.
- Supports Vegetarian and Non-Vegetarian preferences.
- Displays cuisine information, including ingredients and flavor profiles.

### 5. Explainable AI
- Displays the decision-making process behind recommendations.
- Explains destination matching, interest filtering, budget checking, and rating-based ranking.
- Uses transparent condition-action rules instead of black-box predictions.

### 6. Data Visualization
Uses Matplotlib to display budget-related visualizations and expense breakdowns.

---

## 🧠 Artificial Intelligence Concepts Used

This project demonstrates the following AI concepts:

**1. Intelligent Agents**

An intelligent agent receives information about its environment, processes the input, and performs appropriate actions to achieve a goal.

In this project:
- Percepts: Destination, budget, interests, travel duration, number of travellers, and dietary preferences.
- Agent: Rule-based decision-making system.
- Actions: Attraction recommendations, itinerary generation, budget estimation, and food suggestions.

**2. Symbolic AI**

The application uses predefined rules and logical conditions to make decisions.

**3. Rule-Based System**

The recommendation engine follows four primary rules:

| Rule | Description |
|---|---|
| Rule 1 | Filter attractions according to the selected destination. |
| Rule 2 | Match attractions with the selected travel interest. |
| Rule 3 | Check attraction affordability according to the budget. |
| Rule 4 | Rank attractions based on ratings. |

**4. Rational Agent**

The system selects suitable attractions by considering user preferences, affordability, and attraction ratings.

**5. Explainable AI**

The system provides understandable explanations for its recommendation decisions.

---

## 🏗️ System Architecture

```text
              USER INPUT
                   |
                   |
     Destination, Budget, Interests,
       Duration, Travellers, Diet
                   |
                   |
                   v
          INTELLIGENT AGENT
                   |
                   |
       Unified CSV Knowledge Base
                   |
                   |
          RULE-BASED ENGINE
                   |
        +----------+----------+
        |          |          |
        v          v          v
    Destination  Interest   Budget
     Filtering   Matching   Checking
        |          |          |
        +----------+----------+
                   |
                   v
           Rating-Based Ranking
                   |
                   v
          TRAVEL PLAN GENERATION
                   |
       +-----------+-----------+
       |           |           |
       v           v           v
    Attractions Itinerary  Budget
       |           |       Estimation
       |           |           |
       +-----------+-----------+
                   |
                   v
          REGIONAL FOOD SUGGESTIONS
                   |
                   v
            FINAL TRAVEL PLAN
```

---

## 📊 Dataset Information

The application uses a unified dataset:

**File:** `travel_planner_unified.csv`

The dataset contains 2,210 records organized into different record types.

| Record Type | Number of Records |
|---|---:|
| Tourist Attractions | 406 |
| Regional Cuisines | 271 |
| Travel Plans | 1,025 |
| Routes | 508 |
| **Total** | **2,210** |

The application primarily uses the attraction and cuisine records.

**Attraction information includes:**
- Attraction name
- City and state
- Category
- Rating
- Entrance fee
- Visiting duration
- Weekly closing day

**Cuisine information includes:**
- Dish name
- State
- Dietary preference
- Course
- Flavor profile
- Ingredients

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Dataset loading and processing |
| Matplotlib | Data visualization |
| Jupyter Notebook | Development and demonstration |
| CSV | Dataset storage |

### Python Libraries

- `streamlit`
- `pandas`
- `matplotlib`
- `math` (Python Standard Library)

---

## 📂 Project Structure

```text
AI-Travel-Planner/
│
├── Docs/
│   └── AI Travel Planner DOCS.pdf
│
├── AI_Travel_Planner.ipynb
│
├── app.py
│
├── travel_planner_unified.csv
│
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

| File | Description |
|---|---|
| `app.py` | Main Streamlit application |
| `AI_Travel_Planner.ipynb` | Jupyter Notebook implementation |
| `travel_planner_unified.csv` | Unified travel dataset |
| `requirements.txt` | Required Python dependencies |
| `Docs/` | Project documentation |
| `.gitignore` | Files excluded from Git tracking |
| `README.md` | Project overview and documentation |

---

## ⚙️ Installation and Setup

### Prerequisites

Make sure you have installed:

- Python 3.9 or above
- Git
- A code editor such as VS Code (optional)

### Step 1: Clone the Repository

Open Command Prompt or Terminal and execute:

```bash
git clone https://github.com/mihir-joshii/AI-Travel-Planner.git
```

### Step 2: Navigate to the Project Directory

```bash
cd AI-Travel-Planner
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Application

### Run the Streamlit Web Application

Execute:

```bash
streamlit run app.py
```

The application will open in your default browser.

If it doesn't open automatically, visit:

```text
http://localhost:8501
```

### Using the Application

1. Select your destination city.
2. Enter the number of travel days.
3. Set your total travel budget in INR.
4. Select your preferred travel activities.
5. Enter the number of travellers.
6. Choose your dietary preference.
7. Click **Generate Travel Plan**.

The application generates:
- Recommended tourist attractions.
- Day-wise travel itinerary.
- Estimated travel expenses.
- Budget breakdown and visualizations.
- Regional food recommendations.
- AI decision-making explanations.

---

## 📓 Running the Jupyter Notebook

The project also includes a Jupyter Notebook demonstrating the underlying implementation.

Launch Jupyter Notebook:

```bash
jupyter notebook AI_Travel_Planner.ipynb
```

Open the notebook and execute the cells sequentially.

---

## ⚠️ Project Limitations

- Recommendations are limited to the available dataset.
- Attraction ratings and entrance fees depend on the stored dataset.
- Food, hotel, and transportation costs are estimated using predefined values.
- The application does not fetch real-time hotel prices, transportation fares, or attraction information.
- The recommendation engine uses deterministic rule-based logic rather than Machine Learning or Deep Learning models.

---

## 🚀 Future Enhancements

- Integrate real-time weather information.
- Add interactive maps and route visualization.
- Integrate live hotel and transportation pricing.
- Expand the tourist attraction dataset.
- Introduce more advanced recommendation techniques.
- Add multilingual support.

---

## 👨‍💻 Author

**Mihir Joshi**

GitHub: [@mihir-joshii](https://github.com/mihir-joshii)

---

## 📄 License

This project is available for educational and learning purposes.