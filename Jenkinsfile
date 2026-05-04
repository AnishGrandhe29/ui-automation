pipeline {
    agent any

    environment {
        TEST_ENV = "dev"
        HEADLESS = "true"
        BROWSER = "chrome"
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Environment') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 -m venv venv'
                        sh './venv/bin/pip install -r requirements.txt'
                    } else {
                        powershell 'python -m venv venv'
                        powershell './venv/Scripts/pip install -r requirements.txt'
                    }
                }
            }
        }

        stage('Run UI Tests') {
            steps {
                script {
                    if (isUnix()) {
                        sh './venv/bin/pytest --alluredir=allure-results'
                    } else {
                        powershell './venv/Scripts/pytest --alluredir=allure-results'
                    }
                }
            }
        }
    }

    post {
        always {
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
            
            emailext (
                subject: "Test Report: ${currentBuild.fullDisplayName} - Status: ${currentBuild.currentResult}",
                body: """
                    <h3>UI Automation Test Results</h3>
                    <p><strong>Project:</strong> ${env.JOB_NAME}</p>
                    <p><strong>Build Number:</strong> ${env.BUILD_NUMBER}</p>
                    <p><strong>Status:</strong> ${currentBuild.currentResult}</p>
                    <p><strong>Test Environment:</strong> ${env.TEST_ENV}</p>
                    <hr/>
                    <p>View the full interactive report here: <a href="${env.BUILD_URL}allure/">Allure Report Link</a></p>
                    <hr/>
                    <p><i>This is an automated message from Jenkins.</i></p>
                """,
                to: 'team-leads@company.com, qa-team@company.com',
                mimeType: 'text/html'
            )
        }
        cleanup {
            cleanWs()
        }
    }
}
