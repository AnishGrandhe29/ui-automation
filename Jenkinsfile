pipeline {
    agent any

    parameters {
        string(name: 'RECIPIENTS', defaultValue: 'anujm0707@gmail.com', description: 'Enter emails separated by commas')
    }

    environment {
        TEST_ENV = "dev"
        HEADLESS = "true"
        BROWSER = "chrome"
        ALLURE_HOME = tool name: 'allure'
    }

    stages {
        stage('Initialize') {
            steps {
                script {
                    echo "Starting Automation Pipeline..."
                    if (isUnix()) {
                        sh 'rm -rf allure-results allure-report'
                    } else {
                        powershell 'Remove-Item -Recurse -Force allure-results, allure-report -ErrorAction SilentlyContinue'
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
                    // Full path required - Jenkins runs as a system service without user PATH
                    def pythonCmd = isUnix() ? "python3" : "C:\\Users\\grand\\AppData\\Local\\Programs\\Python\\Python312\\python.exe"
                    // Use venv python directly for all subsequent pip/pytest calls
                    def venvPython = isUnix() ? "./venv/bin/python3" : ".\\venv\\Scripts\\python.exe"
                    def pytestCmd = isUnix() ? "./venv/bin/pytest" : ".\\venv\\Scripts\\pytest"

                    // Print Python version for debugging
                    if (isUnix()) sh "${pythonCmd} --version"
                    else powershell "& '${pythonCmd}' --version"

                    // Create virtual environment if it doesn't exist
                    if (!fileExists('venv')) {
                        if (isUnix()) sh "${pythonCmd} -m venv venv"
                        else powershell "& '${pythonCmd}' -m venv venv"
                    }

                    // Upgrade pip using python -m pip (required for pip 25+)
                    if (isUnix()) sh "${venvPython} -m pip install --upgrade pip"
                    else powershell "& '${venvPython}' -m pip install --upgrade pip"

                    // Install dependencies using venv python
                    if (isUnix()) sh "${venvPython} -m pip install -r requirements.txt"
                    else powershell "& '${venvPython}' -m pip install -r requirements.txt"

                    // Run tests - catchError ensures pipeline continues even if tests fail
                    catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                        if (isUnix()) sh "${venvPython} -m pytest --alluredir=allure-results"
                        else powershell "& '${venvPython}' -m pytest --alluredir=allure-results"
                    }
                }
            }
        }

        stage('Generate Shareable Report') {
            steps {
                script {
                    def allureExe = isUnix() ? "${env.ALLURE_HOME}/bin/allure" : "${env.ALLURE_HOME}\\bin\\allure.bat"
                    // Use python -m allure_combine - Windows pip does not create a standalone .exe for allure-combine
                    def venvPython = isUnix() ? "./venv/bin/python3" : ".\\venv\\Scripts\\python.exe"

                    echo "Generating Allure Report..."
                    if (isUnix()) {
                        sh "${allureExe} generate allure-results --clean -o allure-report"
                        sh "${venvPython} -m allure_combine allure-report"
                    } else {
                        powershell "& '${allureExe}' generate allure-results --clean -o allure-report"
                        powershell "& '${venvPython}' -m allure_combine allure-report"
                    }
                }
            }
        }
    }

    post {
        always {
            // Publish interactive Allure report on Jenkins
            allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]

            script {
                def statusColor = currentBuild.currentResult == 'SUCCESS' ? '#4CAF50' : '#F44336'
                def statusEmoji = currentBuild.currentResult == 'SUCCESS' ? 'PASSED' : 'FAILED'

                emailext (
                    subject: "[${statusEmoji}] Automation: ${env.JOB_NAME} - Build #${env.BUILD_NUMBER}",
                    to: params.RECIPIENTS,
                    attachmentsPattern: 'allure-report/complete.html',
                    mimeType: 'text/html',
                    body: """
                        <div style="font-family: Arial, sans-serif; border: 1px solid #ddd; padding: 20px; border-radius: 10px;">
                            <h2 style="color: ${statusColor};">Test Execution Summary</h2>
                            <table style="width: 100%; border-collapse: collapse;">
                                <tr>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Project:</b></td>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee;">${env.JOB_NAME}</td>
                                </tr>
                                <tr>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Build Number:</b></td>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee;">#${env.BUILD_NUMBER}</td>
                                </tr>
                                <tr>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Status:</b></td>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee; color: ${statusColor}; font-weight: bold;">${currentBuild.currentResult}</td>
                                </tr>
                                <tr>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee;"><b>Duration:</b></td>
                                    <td style="padding: 8px; border-bottom: 1px solid #eee;">${currentBuild.durationString}</td>
                                </tr>
                            </table>
                            <br/>
                            <div style="background: #f9f9f9; padding: 15px; border-left: 5px solid ${statusColor};">
                                <p><b>Attached:</b> Download <b>complete.html</b> to view the full interactive report offline.</p>
                                <p><b>Online View:</b> <a href="${env.BUILD_URL}allure/" style="color: #2196F3;">View Report on Jenkins</a></p>
                            </div>
                            <p style="font-size: 12px; color: #777; margin-top: 20px;">This is an automated notification from Jenkins CI.</p>
                        </div>
                    """
                )
            }
        }
        cleanup {
            echo "Cleaning up workspace..."
            cleanWs()
        }
    }
}
