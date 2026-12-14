https://website-uptime-and-performance-monitor-4vtsdajn7zasrddh4xfciz.streamlit.app/
# Website-Uptime-and-Performance-Monitor
# 🌐 Website Pulse – Website Uptime and Performance Monitor

## 📌 Project Overview

Website Pulse is a real-time website monitoring and performance analysis application developed using Python, Streamlit and SQLite. It automatically monitors 15 public websites, measures their response times, detects HTTP errors and displays performance statistics through an interactive dashboard.

## 🎯 Project Objectives

- Monitor website availability in real time.
- Measure website response times.
- Detect downtime and HTTP errors.
- Collect and store real-time monitoring data.
- Compare website performance.
- Reduce manual monitoring through automation.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | Website dashboard |
| SQLite | Database management |
| Pandas | Data analysis |
| Plotly | Data visualization |
| Requests | HTTP requests |
| GitHub | Version control |

## ✨ Key Features

- Real-time monitoring of 15 public websites.
- Website availability detection.
- HTTP status code analysis.
- Fastest and slowest website comparison.
- Interactive graphs and charts.
- Automatic database creation.
- Real-time CSV dataset export.
- Automated monitoring every five minutes.

## 📊 Dataset

This project generates its own real-time dataset by sending HTTP requests to public websites.

The dataset includes:

- Website URL
- Date and time
- HTTP status code
- Response time in milliseconds
- Website availability status
- Error information

The collected data is stored in SQLite and can be downloaded in CSV format.

## 🏗️ System Architecture

```text
Public Websites
       ↓
Python Monitoring Engine
       ↓
Real-Time Data Collection
       ↓
SQLite Database
       ↓
Pandas Data Analysis
       ↓
Streamlit Dashboard
       ↓
Performance Comparison and Report
```

## 📁 Project Structure

```text
LiveWebsiteMonitor/
├── app.py
├── monitor.py
├── START_WEBSITE.bat
├── START_MONITORING.bat
├── requirements.txt
├── .gitignore
└── README.md
```

## 🚀 Installation and Execution

### Step 1: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Run the application

```bash
python -m streamlit run app.py
```

### Step 3: Open the dashboard

```text
http://localhost:8501
```

Windows users can also double-click `START_WEBSITE.bat` to launch the application.

## 🔍 Project Methodology

1. Understand the problem.
2. Analyse the requirements.
3. Design the system architecture.
4. Build the working model.
5. Collect real-time data.
6. Test the application.
7. Compare website performance.
8. Prepare the report and presentation.

## 🧪 Testing and Validation

- Website availability testing.
- HTTP status code validation.
- Response time measurement.
- Database storage verification.
- Dashboard functionality testing.
- CSV dataset export testing.

Live execution and long-term monitoring results must be validated before final evaluation.

## 📈 Expected Outcomes

- Identification of slow and unreliable websites.
- Improved understanding of website performance.
- Automated real-time data collection.
- Visual comparison of website response times.
- Reduced manual monitoring efforts.

## 🔮 Future Enhancements

- Email alerts for website downtime.
- AI-based website failure prediction.
- Cloud deployment.
- Advanced performance analytics.
- Monitoring additional websites.

## 📝 Conclusion

Website Pulse provides an automated and user-friendly solution for monitoring website availability and performance. It combines real-time data collection, database management, data analysis and visualization in a single application.

## 👨‍💻 Developer

**Darshanagouda Sankanagoudar**

- B.Tech – Information Technology
- Specialization – Data Analytics
- Alliance University, Bengaluru

---

Developed as an academic project for real-time website monitoring and performance analysis.
