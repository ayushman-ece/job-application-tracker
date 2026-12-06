# 💼 Job Application Tracker & Analytics Dashboard

**Python | Streamlit | SQLite | Pandas | Data Analytics**

## 📌 Project Overview

The Job Application Tracker & Analytics Dashboard is a Python-based web application designed to help job seekers manage and analyze their job search activities.

It allows users to record job applications, track recruitment stages, manage follow-up dates, and visualize application statistics through an interactive dashboard.

The application uses SQLite for persistent data storage and Streamlit to provide an interactive user interface.

## 🎯 Objectives

- Organize job application records in one place.
- Track application progress across recruitment stages.
- Monitor upcoming follow-up dates.
- Analyze job search performance.
- Visualize application trends and status distribution.
- Export application records for external analysis.

## ⚙️ Features

- Add and store job applications.
- Update application status.
- Delete application records.
- Search by company name or job role.
- Filter applications by recruitment status.
- Track upcoming follow-up dates.
- Dashboard with application statistics.
- Status distribution visualization.
- Application trends over time.
- Export application records to CSV.
- Persistent SQLite database.

## 🧠 Workflow

1. Launch the Streamlit application.
2. Add company and job information.
3. Store application details in the SQLite database.
4. Track recruitment progress through different statuses.
5. Search and filter application records.
6. Monitor upcoming follow-up dates.
7. Analyze job search statistics through charts.
8. Export application records as a CSV file.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Streamlit | Interactive web dashboard |
| SQLite | Database management |
| Pandas | Data manipulation and analysis |
| Matplotlib | Not used in this version |
| CSV | Export application records |
| SQL | Database operations |

## 📊 Application Data Information

The application stores job application records in a local SQLite database.

| Field | Description |
|---|---|
| id | Unique application ID |
| company | Company name |
| role | Job position |
| location | Job location |
| job_url | Job posting link |
| applied_date | Application date |
| status | Recruitment stage |
| follow_up_date | Planned follow-up date |
| notes | Additional application information |
| created_at | Record creation timestamp |

### Application Statuses

- Applied
- Assessment
- Interview
- Offer
- Rejected

**Database:** `applications.db`

The database and its table are automatically created when the application starts.

## 📈 Dashboard Analytics

The dashboard provides:

- Total job applications.
- Number of interviews.
- Number of offers.
- Number of rejected applications.
- Application status distribution.
- Applications over time.
- Upcoming follow-up reminders.

## 🖥️ Example Usage

Add a new application:

```text
Company: Google
Role: Software Engineer Intern
Location: Bengaluru
Application Date: 2026-12-06
Status: Applied
Follow-up Date: 2026-12-13
```

The application is saved in the SQLite database and becomes available in the dashboard.

Users can later update its status to Assessment, Interview, Offer, or Rejected.

## 📁 Generated Files

| File | Description |
|---|---|
| applications.db | SQLite database containing application records |
| job_applications.csv | Exported application records |

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/ayushman-ece/job-application-tracker.git
```

### 2. Open the project folder

```bash
cd job-application-tracker
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate on Windows

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your default browser.

## 📚 Key Concepts Learned

- Streamlit web application development
- SQLite database management
- SQL CRUD operations
- Database connectivity
- Pandas data analysis
- Interactive dashboard development
- Data filtering and searching
- Data visualization
- CSV export
- Python functions and modular programming
- Persistent data storage

## ⚠️ Limitations

- Uses a local SQLite database.
- Designed for a single user's local application records.
- Does not automatically retrieve job postings.
- Follow-up reminders are displayed inside the dashboard; external notifications are not implemented.
- Does not support multiple user accounts.
- Analytics depend on the records entered by the user.

## 🔮 Future Improvements

- Add user authentication and profiles.
- Integrate job listing APIs.
- Add automatic email reminders.
- Implement interview scheduling.
- Add application success-rate analysis.
- Introduce advanced filtering and date-range analytics.
- Add cloud database support.
- Deploy the application online.

## 👨‍💻 Author

**Ayushman Tiwari**

GitHub: [@ayushman-ece](https://github.com/ayushman-ece)

⭐ If you find this project useful, consider giving the repository a star!