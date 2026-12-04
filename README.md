# AI-Driven Scholarship Eligibility Predictor with Blockchain Verification

An intelligent scholarship management platform that combines **Artificial Intelligence (AI)** and **Blockchain Technology** to simplify scholarship eligibility assessment, application management, document verification, and candidate selection.

The platform helps students discover scholarships based on their academic performance and financial background. AI analyzes student information and recommends suitable scholarship opportunities, while blockchain-based document records support integrity verification and transparency.

Scholarship providers can publish scholarship opportunities, review applications, verify submitted documents, and select eligible candidates. Administrators manage student and provider accounts, verify provider identities, and monitor system activities through audit logs.

---

## ✨ Key Features

### 1. AI-Based Student Scholarship Eligibility and Application System

- Student registration and profile creation.
- Upload academic details, financial information, and supporting documents.
- Store document verification records using blockchain.
- AI-based analysis of student information for scholarship eligibility.
- Automatic recommendation of eligible scholarships.
- Students can apply for scholarships for which they meet the eligibility criteria.
- View submitted applications and application status.

### 2. Scholarship Provider Application Review System

- Scholarship provider registration and login.
- Dedicated provider dashboard.
- View student applications and applicant details.
- View AI-generated eligibility scores.
- Verify submitted documents using blockchain records.
- Review scholarship applications.
- Approve or reject applications.

### 3. AI-Based Scholarship Ranking and Selection System

- AI evaluates eligible student applications.
- Candidate ranking based on academic performance and financial background.
- Priority scoring based on lower family income and stronger academic performance.
- Consider the available number of scholarship slots.
- Rank eligible candidates according to their priority scores.
- Award scholarships to top-ranked candidates based on available slots.

### 4. Provider Feedback and Trust Score System

- Awarded students can submit feedback about scholarship providers.
- Feedback contributes to provider trust evaluation.
- Calculate provider trust scores using submitted feedback.
- Display provider trust scores to students.
- Help students make informed decisions when selecting scholarship providers.

### 5. Admin Management and Provider Verification System

- Dedicated administrator dashboard.
- Manage registered students and scholarship providers.
- Review pending student and provider registrations.
- Verify provider Aadhaar and PAN details.
- Identify duplicate details and mark suspicious provider registrations.
- Prevent suspicious providers from being approved.
- Approve, reject, hold, or block provider accounts.

### 6. Admin Audit Logs and Monitoring System

- Maintain audit logs of important system activities.
- Record scholarship award date and time.
- Track scholarship provider and student details.
- Maintain scholarship application and award records.
- Allow administrators to monitor system activities.
- Support transparency and administrative accountability.

---

## 👥 Application Modules

### Student Module

- Student registration and OTP verification.
- Student login and dashboard.
- Profile management.
- Academic details management.
- Financial details management.
- Document upload.
- AI-based scholarship eligibility analysis.
- Eligible scholarship recommendations.
- Scholarship application submission.
- My Applications page.
- Blockchain verification records.
- Notifications.
- Provider feedback submission.

### Scholarship Provider Module

- Provider registration and OTP verification.
- Provider login and dashboard.
- Provider profile management.
- Publish scholarship opportunities.
- Manage posted scholarships.
- View scholarship details.
- View student applications.
- Review AI-generated eligibility scores.
- Blockchain-based document verification.
- Approve or reject applications.
- View approved students.
- View scholarship-awarded students.
- Send student notifications.
- View feedback and manage AI API settings.

### Admin Module

- Admin login and dashboard.
- View all registered students.
- View all registered providers.
- Manage pending student registrations.
- Manage pending provider registrations.
- Verify provider Aadhaar and PAN details.
- Identify suspicious duplicate provider details.
- Approve, reject, hold, or block provider accounts.
- Monitor system audit logs.
- View scholarship provider feedback.
- View student feedback.

---

## 🤖 Artificial Intelligence Integration

AI is integrated to support scholarship eligibility analysis, recommendations, and candidate selection.

Key functionalities include:

- Analysis of student academic information.
- Evaluation of financial background.
- Scholarship eligibility assessment.
- Automatic scholarship recommendations.
- AI-generated eligibility scores.
- Candidate priority scoring.
- Ranking eligible scholarship applicants.
- Support for scholarship selection based on available slots.

The platform uses academic performance and financial background as important factors in candidate prioritization.

**AI Integration:** Google Gemini API.

---

## 🔗 Blockchain-Based Document Verification

Blockchain technology is used to support document integrity and transparency in the scholarship application process.

### Verification Workflow

1. Students upload their academic, financial, and supporting documents.
2. The application creates blockchain verification records for submitted documents.
3. Scholarship providers review student applications.
4. Providers initiate document verification through the platform.
5. The verification result helps determine whether submitted documents match their recorded blockchain information.

This approach provides a tamper-evident verification mechanism and supports greater transparency in scholarship processing.

**Blockchain Integration:** Web3.py and Ethereum-related Python libraries.

---

## ⭐ Provider Feedback and Trust Score

ScholarChain AI includes a feedback mechanism to help students evaluate scholarship providers.

1. Awarded students submit feedback about scholarship providers.
2. Submitted feedback contributes to provider trust evaluation.
3. The system calculates a provider trust score.
4. Students can view provider trust information.
5. This helps students make more informed decisions when choosing scholarship providers.

---

## 🔄 Application Workflow

### Student Workflow

1. Register as a student.
2. Verify the account using OTP.
3. Log in to the student dashboard.
4. Complete personal profile information.
5. Add academic details.
6. Add financial details.
7. Upload supporting documents.
8. Complete AI-based scholarship eligibility analysis.
9. View recommended eligible scholarships.
10. Apply for suitable scholarships.
11. Track application status and notifications.
12. Access blockchain verification records.
13. Submit provider feedback after receiving a scholarship.

### Scholarship Provider Workflow

1. Register as a scholarship provider.
2. Submit organization and identity details.
3. Complete OTP verification.
4. Wait for administrator verification and approval.
5. Log in to the provider dashboard.
6. Publish scholarship opportunities.
7. View student applications.
8. Review applicant details and AI-generated eligibility scores.
9. Verify submitted documents using blockchain records.
10. Approve or reject applications.
11. View approved and awarded students.
12. Send notifications to students.

### Admin Workflow

1. Log in to the admin dashboard.
2. View registered students and providers.
3. Review pending registrations.
4. Verify provider Aadhaar and PAN details.
5. Identify duplicate or suspicious provider information.
6. Approve, reject, hold, or block provider accounts.
7. Monitor student and provider activities.
8. Review scholarship application and award records.
9. Monitor system audit logs.
10. Review student and provider feedback.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Languages | Python, HTML, CSS, JavaScript |
| Backend Framework | Django 3.1.12 |
| Frontend | HTML, CSS, JavaScript |
| Database | MongoDB |
| Database Integration | Djongo, PyMongo |
| Blockchain Integration | Web3.py, Ethereum libraries |
| AI Integration | Google Gemini API |
| Image Processing | Pillow |
| Sentiment Analysis | VADER Sentiment |
| Environment Configuration | Python-dotenv |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

```text
AI-Driven-Scholarship-Eligibility-Predictor-With-BlockChain-Verification/
│
├── adminapp/
│
├── assets/
│
├── mainapp/
│
├── media_verify/
│
├── provider/
│
├── userapp/
│
├── Features.txt
├── manage.py
├── requirements.txt
├── req-commands.txt
├── req-software.txt
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python
- pip
- MongoDB
- Git
- Required AI API credentials
- Blockchain network configuration used by the application

### 1. Clone the Repository

```bash
git clone https://github.com/KASIMKOTA-SRILAKSHMI/AI-Driven-Scholarship-Eligibility-Predictor-With-BlockChain-Verification.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Driven-Scholarship-Eligibility-Predictor-With-BlockChain-Verification
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment on Windows:

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Application

- Configure the Django application settings.
- Configure the MongoDB database connection.
- Set the required environment variables.
- Configure the Google Gemini API credentials.
- Configure the blockchain network connection.
- Ensure the required document verification configuration is available.

Keep API keys, passwords, private credentials, and other sensitive configuration files outside GitHub.

### 6. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 7. Run the Application

```bash
python manage.py runserver
```

Open the local development URL displayed in the terminal.

**Note:** The database connection, API configuration, blockchain settings, and other project-specific requirements must be configured according to the source code before running the complete application.

---

## 🔐 Security and Transparency

- OTP-based account verification.
- Provider identity verification using Aadhaar and PAN details.
- Detection of duplicate provider information.
- Administrative approval and account management.
- Blockchain-backed document verification records.
- Audit logs for monitoring important system activities.
- Environment-based configuration for sensitive credentials.

Sensitive identity documents and student information should be handled securely. Private personal information should not be exposed through public blockchain records.

---

## 🎯 Project Objective

The primary objective of this project is to simplify scholarship discovery, eligibility assessment, application review, and candidate selection through AI and blockchain technologies.

The platform aims to:

- Help students discover scholarships suitable for their academic and financial backgrounds.
- Reduce manual effort in scholarship eligibility assessment.
- Support document integrity verification.
- Help scholarship providers evaluate and rank applicants.
- Improve transparency in scholarship selection.
- Promote accountability through provider feedback and administrative audit logs.

---

## 🚀 Future Enhancements

- Integration with additional scholarship providers.
- Support for more scholarship categories.
- Enhanced AI-based eligibility prediction.
- Improved scholarship recommendation techniques.
- Advanced document verification workflows.
- Detailed scholarship analytics and reporting.
- Improved notifications and application tracking.

---

## 👩‍💻 Author

**KASIMKOTA SRILAKSHMI**

GitHub: [KASIMKOTA-SRILAKSHMI](https://github.com/KASIMKOTA-SRILAKSHMI)

**Project:** AI-Driven Scholarship Eligibility Predictor with Blockchain Verification

**Technologies:** Python, Django, HTML, CSS, JavaScript, MongoDB, Web3.py, Ethereum libraries, and Google Gemini API.

