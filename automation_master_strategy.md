# 🏗️ Industry-Standard Jenkins Setup for Automation
This document outlines the professional approach to setting up a Continuous Integration (CI) pipeline for your Selenium and API tests.

---

## 🛠️ Phase 1: Prerequisites & Plugins
Before creating the pipeline, ensure your Jenkins instance has the following installed:

1.  **Python Environment**: Install Python on the Jenkins Agent/Node.
2.  **Allure Jenkins Plugin**: To visualize and host test results.
3.  **Email Extension Plugin**: For customized, HTML-rich email reports.
4.  **Credentials Plugin**: To securely store `.env` secrets (API keys, passwords).

---

## 📄 Phase 2: The Jenkinsfile (Pipeline-as-Code)
Create a file named `Jenkinsfile` in your project root. This is the industry-standard way to define your CI process.

```groovy
pipeline {
    agent any

    parameters {
        choice(name: 'ENVIRONMENT', choices: ['STAGING', 'PROD'], description: 'Select Environment')
    }

    environment {
        // Load secrets from Jenkins Credentials Provider
        DB_PASSWORD = credentials('test-db-password')
    }

    triggers {
        // Industry Standard: Run every day at 2:00 AM (Cron Job)
        cron('0 2 * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Environment') {
            steps {
                sh 'python -m venv venv'
                sh './venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Run Tests') {
            steps {
                // Run tests and generate allure results
                sh "pytest --alluredir=allure-results"
            }
        }
    }

    post {
        always {
            // Generate and Archive Allure Report
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
            
            // Send Email Notification
            emailext (
                subject: "Test Report: ${currentBuild.fullDisplayName} - ${currentBuild.currentResult}",
                body: """<h3>Test Results for ${env.JOB_NAME}</h3>
                         <p>Build: ${env.BUILD_URL}</p>
                         <p>Status: ${currentBuild.currentResult}</p>
                         <p>Check the Allure Report here: ${env.BUILD_URL}allure/</p>""",
                to: 'team-leads@company.com, grand@example.com',
                attachmentsPattern: '**/allure-report.zip'
            )
        }
    }
}
```

---

## ⚙️ Phase 3: Configuring the Pipeline

1.  **Create New Item**: Select **Pipeline**.
2.  **Definition**: Select **Pipeline script from SCM**.
3.  **SCM**: Choose **Git** and provide your repository URL.
4.  **Script Path**: Ensure it is set to `Jenkinsfile`.

---

## 🕒 Phase 4: Scheduling (Cron Jobs)
In the `triggers` block of the `Jenkinsfile` above, we used `cron('0 2 * * *')`. 
- `0`: Minute (0)
- `2`: Hour (2 AM)
- `* * *`: Every day, month, and day of the week.

To run every 4 hours, use: `cron('0 */4 * * *')`.

---

## 📧 Phase 5: Automated Email Alerts
To make your emails "Industry Ready":
1.  **SMTP Setup**: Go to *Manage Jenkins > System > Extended E-mail Notification*. Configure your SMTP (Gmail/Outlook/AWS SES).
2.  **HTML Reports**: Instead of just text, use a Jelly or Groovy template to embed a summary of passed/failed tests directly in the email body.

---

## 🌟 Phase 6: Industry Standard Best Practices

### 1. Headless Execution
In Jenkins, there is no "display" (monitor). Ensure your `conftest.py` is configured to run Chrome in **headless mode** when detected in a CI environment:
```python
if os.environ.get('JENKINS_HOME'):
    options.add_argument("--headless")
```

### 2. Artifact Management
Don't just keep reports on Jenkins. Use the **Google Cloud Storage** or **AWS S3** plugin to upload your Allure reports to a public/private bucket for long-term history.

### 3. Parallel Execution
As your test suite grows, use `pytest-xdist` to run tests in parallel across multiple Jenkins agents to reduce build time from 30 mins to 5 mins.
```bash
pytest -n 4  # Runs on 4 CPU cores
```

### 4. Build Discarder
Jenkins can run out of disk space quickly with Allure results. Configure a build discarder:
`properties([buildDiscarder(logRotator(numToKeepStr: '10'))])`

---
*Strategy by Antigravity AI - Building Robust Quality Gates.*
