pipeline{
	agent any{
	stages{
		stage('checkout'){
			steps{
				checkout scm
				}
		}
		stage('Build Docker Image'){
			steps{
				sh 'docker build -t jenkins-python .'
				}
		}
		stage('Run Docker Image'){
			steps{
				h '''
                    docker stop jenkins-python || true
                    docker rm jenkins-python || true
                    docker run -d \
                        --name jenkins-python \
                        -p 5000:8080 \
                        jenkins-python
                '''
				}
		}
		}
	}	
}

