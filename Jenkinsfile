pipeline {
  agent any
  stages {
    stage('Test') {
      steps { sh 'docker build --target test -t uptime-test .' }
    }
    stage('Build') {
      steps { sh 'docker build -t uptime-monitor .' }
    }
    stage('Deploy') {
      steps {
        sh 'docker rm -f uptime-monitor || true'
        sh 'docker run -d --name uptime-monitor -p 8000:8000 uptime-monitor'
      }
    }
  }
}