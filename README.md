# Dash in 20 minutes
---

```markdown
# 🌍 Gapminder Dashboard — Plotly Dash Application

![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)
![Dash](https://img.shields.io/badge/Dash-Framework-lightblue)
![Plotly](https://img.shields.io/badge/Plotly-Visualization-orange)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

An interactive **data visualization dashboard** built using **Plotly Dash** and **Pandas**, showcasing the **average life expectancy by continent** using the famous **Gapminder dataset**.

This lightweight app demonstrates how to build a fully functional dashboard — complete with tables, graphs, and dynamic HTML — in under 20 minutes.

---

## 🚀 Features

- ✅ Interactive UI with **Dash Components**
- 📊 **Plotly Express** visualizations
- 📋 **Paginated DataTable** for CSV data
- 🔁 Live dataset loaded directly from Plotly’s GitHub
- ⚡ Simple and fast — perfect for learning Dash basics

---

## 🧠 Tech Stack

| Technology | Purpose |
|-------------|----------|
| **Python 3.10+** | Core language |
| **Pandas** | Data manipulation |
| **Plotly Express** | Visualization engine |
| **Dash** | Web dashboard framework |

---

## 📂 Project Structure

```

gapminder-dashboard/
│
├── app.py                # Main Dash application
├── README.md             # Project documentation
└── requirements.txt      # Dependencies

````

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/gapminder-dashboard.git
cd gapminder-dashboard
````

### 2️⃣ Create and Activate a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate       # macOS/Linux
venv\Scripts\activate          # Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

If you don’t have a `requirements.txt`, you can install manually:

```bash
pip install dash pandas plotly
```

### 4️⃣ Run the Application

```bash
python app.py
```

### 5️⃣ Open in Browser

Navigate to 👉 **[http://127.0.0.1:8050/](http://127.0.0.1:8050/)**

---

## 🧩 Code Overview

```python
import pandas as pd
from dash import Dash, html, dash_table, dcc
import plotly.express as px

# Initialize app
app = Dash(__name__)

# Load dataset
df = pd.read_csv('https://raw.githubusercontent.com/plotly/datasets/master/gapminderDataFiveYear.csv')

# Layout configuration
app.layout = [
    html.Div(children="Hello World! This is Dash in 20 minutes."),
    html.Div(children=f"Dataframe shape: {df.shape}"),
    dash_table.DataTable(data=df.to_dict('records'), page_size=10),
    dcc.Graph(
        figure=px.histogram(
            df, x="continent", y="lifeExp", histfunc='avg',
            color="continent", title='Average Life Expectancy by Continent'
        )
    )
]

# Run app
if __name__ == '__main__':
    app.run(debug=True)
```

---

## 📈 Example Output

| Continent | Avg. Life Expectancy |
| --------- | -------------------- |
| Africa    | ~48 years            |
| Americas  | ~65 years            |
| Asia      | ~60 years            |
| Europe    | ~72 years            |
| Oceania   | ~74 years            |

---

## 🧾 License

This project is licensed under the **MIT License**.
You are free to modify, share, and use it for educational or demo purposes.

---

## 🤝 Contributing

Contributions are welcome!
Feel free to open issues or submit pull requests to improve the project.

---

## 👨‍💻 Author

**Your Name**
📧 [your.email@example.com](mailto:your.email@example.com)
🌐 [GitHub: @yourusername](https://github.com/yourusername)

---

## 📦 requirements.txt

```
dash==2.17.1
pandas==2.2.2
plotly==5.24.0
```

---

### 💡 Tip:

To deploy this app to a public platform (e.g. **Render**, **Heroku**, or **Vercel**), include a `Procfile` like:

```
web: python app.py
```

---

```
