pipeline {
    agent any

    environment {
        IMAGE_NAME = "healthcare-app"
        DOCKER_HUB_USER = "your-dockerhub-username"  // optional for later
    }

    stages {
        stage('Checkout Code') {
            steps {
                echo "Checking out source..."
                checkout scm
            }
        }

        stage('Build Docker Image') {
            steps {
                script {
                    echo "Building Docker image..."
                    sh 'docker build -t ${IMAGE_NAME}:latest ./app'
                }
            }
        }

        stage('Run Unit Tests') {
            steps {
                script {
                    echo "Running pytest..."
                    sh 'pytest ./tests --maxfail=1 --disable-warnings -q'
                }
            }
        }

        stage('Security Scan - Trivy') {
            steps {
                script {
                    echo "Scanning Docker image..."
                    sh '''
                    if ! command -v trivy &> /dev/null
                    then
                        echo "Installing Trivy..."
                        apt-get update && apt-get install -y wget
                        wget https://github.com/aquasecurity/trivy/releases/latest/download/trivy_0.52.0_Linux-64bit.deb
                        dpkg -i trivy_0.52.0_Linux-64bit.deb
                    fi
                    trivy image ${IMAGE_NAME}:latest || true
                    '''
                }
            }
        }

        stage('Deploy to Kubernetes') {
            steps {
                script {
                    echo "Deploying application to Kubernetes..."
                    sh '''
                    kubectl apply -f ./kubernetes/deployment.yaml
                    kubectl apply -f ./kubernetes/service.yaml
                    kubectl get pods
                    '''
                }
            }
        }
    }

    post {
        always {
            echo "Cleaning up..."
            cleanWs()
        }
    }
}
