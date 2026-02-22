pipeline {
    agent any
    environment {
        DOCKER_REGISTRY     = "docker.injast.life"
        DOCKER_HOST         = "tcp://docker:2376"
        DOCKER_TLS_VERIFY   = "1"
        DOCKER_TLS_CERTDIR  = "/var/jenkins_home/.docker"
    }
    parameters {
        string( name: 'INIT', defaultValue: 'false' )
    }
    stages {
        stage("Build") {
            steps {
                script {
                    gitCommit = sh(script: "git rev-parse HEAD | cut -b 1-8", returnStdout: true).trim()
                    withCredentials([string(credentialsId: 'nexus_pwd', variable: 'NEXUS_PASSWORD')]) {
                        sh "docker login -u jenkins -p $NEXUS_PASSWORD ${DOCKER_REGISTRY}"
                        appImage = docker.build("${DOCKER_REGISTRY}/app:$gitCommit")
                    }
                }
            }
        }
        stage("Release") {
            steps {
                script {
                    withCredentials([string(credentialsId: 'nexus_pwd', variable: 'NEXUS_PASSWORD')]) {
                        appImage.push()
                    }
                }
            }
        }
        stage("CleanUP") {
            steps {
                script {
                    withCredentials([string(credentialsId: 'nexus_pwd', variable: 'NEXUS_PASSWORD')]) {
                        sh "docker rmi ${DOCKER_REGISTRY}/app:$gitCommit"
                    }
                }
            }
        }
        stage("Deploy Init") {
            when {
                expression {
                    params.INIT == "true"
                }
            }
            steps {
                script {
                    load "jenkins/ansible-credential.groovy"
                    sh "TAG=$gitCommit DOCKER_REGISTRY=${DOCKER_REGISTRY} docker compose -f ./ansible/roles/update-tag/files/docker-compose-template.yml config -o ./ansible/roles/update-tag/files/docker-compose.yml"
                    ansiblePlaybook (
                        playbook: './ansible/init.yml',
                        become: true,
                        hostKeyChecking: false,
                        disableHostKeyChecking: true,
                        credentialsId: env.ANSIBLE_SSH_KEY_CREDENTIAL,
                        inventory: './ansible/inventory/host.ini'
                    )
                }
            }
        }
        stage("Deploy App") {
            steps {
                script {
                    load "jenkins/ansible-credential.groovy"
                    sh "TAG=$gitCommit DOCKER_REGISTRY=${DOCKER_REGISTRY} docker compose -f ./ansible/roles/update-tag/files/docker-compose-template.yml config -o ./ansible/roles/update-tag/files/docker-compose.yml"
                    ansiblePlaybook (
                        playbook: './ansible/main.yml',
                        become: true,
                        hostKeyChecking: false,
                        disableHostKeyChecking: true,
                        credentialsId: env.ANSIBLE_SSH_KEY_CREDENTIAL,
                        inventory: './ansible/inventory/host.ini'
                    )
                }
            }
        }
    }
    post {
        always {
            deleteDir()
        }
    }
}