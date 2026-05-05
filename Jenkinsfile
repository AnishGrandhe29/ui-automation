pipeline {
    agent any
    
    parameters {
        string(name: 'RECIPIENTS', defaultValue: 'anujm0707@gmail.com', description: 'Enter emails separated by commas')
    }

    environment {
        TEST_ENV = "dev"
        HEADLESS = "true"
        BROWSER = "chrome"
        // This links to the 'allure' tool I configured in Jenkins
        ALLURE_HOME = tool name: 'allure'
    }

    stages {
        stage('Initialize') {
            steps {
                script {
                    echo "🚀 Starting Automation Pipeline..."
                    // Clean up old results to ensure fresh reports
                    if (isUnix()) {
                        sh 'rm -rf allure-results allure-report'
                    } else {
                        powershell 'if (Test-Path allure-results) { Remove-Item -Recurse -Force allure-results }'
                        powershell 'if (Test-Path allure-report) { Remove-Item -Recurse -Force allure-report }'
                    }
                }
            }
        }

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup & Run Tests') {
            steps {
                script {
                    def pythonCmd = isUnix() ? "python3" : "python"
                    def pipCmd = isUnix() ? "./venv/bin/pip" : ".\\venv\\Scripts\\pip"
                    def pytestCmd = isUnix() ? "./venv/bin/pytest" : ".\\venv\\Scripts\\pytest"
                    
                    // Setup virtual environment if it doesn't exist
                    if (!fileExists('venv')) {
                        if (isUnix()) sh "${pythonCmd} -m venv venv"
                        else powershell "${pythonCmd} -m venv venv"
                    }
                    
                    // Install dependencies
                    if (isUnix()) sh "${pipCmd} install -r requirements.txt"
                    else powershell "${pipCmd} install -r requirements.txt"
                    
                    // Run tests - catchError ensures we proceed to reporting even on test failure
                    catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                        if (isUnix()) sh "${pytestCmd} --alluredir=allure-results"
                        else powershell "${pytestCmd} --alluredir=allure-results"
                    }
                }
            }
        }

        stage('Generate Shareable Report') {
            steps {
                script {
                    def allureExe = isUnix() ? "${env.ALLURE_HOME}/bin/allure" : "${env.ALLURE_HOME}\\bin\\allure.bat"
                    def combineCmd = isUnix() ? "./venv/bin/allure-combine" : ".\\venv\\Scripts\\allure-combine"
                    
                    echo "📊 Generating Allure Report..."
                    if (isUnix()) {
                        sh "${allureExe} generate allure-results --clean -o allure-report"
                        sh "${combineCmd} allure-report"
                    } else {
                        powershell "${allureExe} generate allure-results --clean -o allure-report"
                        powershell "${combineCmd} allure-report"
                    }
                }
            }
        }
    }

    post {
        always {
            // Internal Jenkins Allure Plugin
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
            
            script {
                def statusColor = currentBuild.currentResult == 'SUCCESS' ? '#4CAF50' : '#F44336'
                def statusEmoji = currentBuild.currentResult == 'SUCCESS' ? '✅' : '❌'
                
                emailext (
                    subject: "${statusEmoji} Automation: ${env.JOB_NAME} [Build #${env.BUILD_NUMBER}] - ${currentBuild.currentResult}",
                    to: params.RECIPIENTS,
                    attachmentsPattern: 'allure-report/complete.html',
                    mimeType: 'text/html',
                    body: """
                        <div style="font-family: Arial, sans-serif; border: 1px solid #ddd; padding: 20px; border-radius: 10px;">
                            <h2 style="color: ${statusColor};">Test Execution Summary</h2>
                            <table style="width: 100%; border-collapse: collapse;">
                                <tr><td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Project:</b></td><td style="padding: 8px; border-bottom: 1px solid #eee;">${env.JOB_NAME}</td></tr>
                                <tr><td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Build Number:</b></td><td style="padding: 8px; border-bottom: 1px solid #eee;">#${env.BUILD_NUMBER}</td></tr>
                                <tr><td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Status:</b></td><td style="padding: 8px; border-bottom: 1px solid #eee; color: ${statusColor}; font-weight: bold;">${currentBuild.currentResult}</td></tr>
                                <tr><td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Duration:</b></td><td style="padding: 8px; border-bottom: 1px solid #eee;">${currentBuild.durationString}</td></tr>
                            </table>
                            <br/>
                            <div style="background: #f9f9f9; padding: 15px; border-left: 5px solid ${statusColor};">
                                <p>📎 <b>Action Required:</b> Please download the attached <b>complete.html</b> to view the full interactive report offline.</p>
                                <p>🔗 <b>Online View:</b> <a href="${env.BUILD_URL}allure/" style="color: #2196F3;">View on Jenkins Server</a></p>
                            </div>
                            <p style="font-size: 12px; color: #777; margin-top: 20px;">This is an automated notification from Jenkins CI.</p>
                        </div>
                    """
                )
            }
        }
        cleanup {
            echo "🧹 Cleaning up workspace..."
            cleanWs()
        }
    }
}
