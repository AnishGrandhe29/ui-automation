pipeline {
agent any

```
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
                echo "🚀 Starting Automation Pipeline..."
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

                // ✅ FIX: Better Python detection
                def pythonCmd = isUnix() ? "python3" : "py"
                def pipCmd = isUnix() ? "./venv/bin/pip" : ".\\venv\\Scripts\\pip"
                def pytestCmd = isUnix() ? "./venv/bin/pytest" : ".\\venv\\Scripts\\pytest"

                // ✅ DEBUG (very important)
                if (isUnix()) {
                    sh "${pythonCmd} --version"
                } else {
                    powershell "${pythonCmd} --version"
                }

                // Create venv
                if (!fileExists('venv')) {
                    if (isUnix()) sh "${pythonCmd} -m venv venv"
                    else powershell "${pythonCmd} -m venv venv"
                }

                // Upgrade pip (prevents many failures)
                if (isUnix()) sh "${pipCmd} install --upgrade pip"
                else powershell "${pipCmd} install --upgrade pip"

                // Install dependencies
                if (isUnix()) sh "${pipCmd} install -r requirements.txt"
                else powershell "${pipCmd} install -r requirements.txt"

                // Run tests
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
        allure includeProperties: false, jdk: '', results: [[path: 'allure-results']]
    }
    cleanup {
        cleanWs()
    }
}
```

}
