pipeline {
  agent any
  options {
    disableConcurrentBuilds()
    skipDefaultCheckout()
    timestamps()
  }
  triggers { githubPush() }
  environment {
    IMAGE = "cicd-assignment:${BUILD_NUMBER}"
    NETWORK = 'cicd-net'
  }
  stages {
    stage('Checkout') {
      steps {
        checkout scm
        sh 'git log -1 --oneline && rm -rf results'
      }
    }
    stage('Package') {
      steps { sh 'docker build -t "$IMAGE" .' }
    }
    stage('Start Staging') {
      steps {
        sh '''
          docker network inspect "$NETWORK" >/dev/null 2>&1 || docker network create "$NETWORK"
          docker rm -f cicd-staging 2>/dev/null || true
          docker run -d --name cicd-staging --network "$NETWORK" "$IMAGE"
        '''
      }
    }
    stage('Test') {
      agent {
        dockerfile {
          dir 'tests'
          args '--network cicd-net -e HOME=/tmp'
          reuseNode true
        }
      }
      steps {
        sh 'SITE_URL=http://cicd-staging pytest -v -p no:cacheprovider tests/test_site.py --junitxml=results/results.xml'
      }
      post {
        always {
          junit 'results/results.xml'
          archiveArtifacts artifacts: 'results/*.png', allowEmptyArchive: true
        }
      }
    }
    stage('Deploy') {
      steps {
        sh '''
          docker rm -f cicd-live 2>/dev/null || true
          docker run -d --name cicd-live --restart unless-stopped -p 80:80 "$IMAGE"
          for i in 1 2 3 4 5; do curl -fsS http://localhost/ | grep -q "Muhammad Umais" && echo "Live site is up" && exit 0; sleep 1; done
          exit 1
        '''
      }
    }
  }
  post {
    always { sh 'docker rm -f cicd-staging 2>/dev/null || true' }
  }
}
