Introduction

This document describes the infrastructure requirements, deployment procedure, and architectural design of the platform. It explains the CI/CD workflow, infrastructure configuration, and runtime behavior of the system in detail.

1. Infrastructure Requirements

To deploy and operate the platform, the following prerequisites must be met:

1.1 Virtual Machine

A Virtual Machine (VM) with appropriate resource specifications (CPU, RAM, and storage) is required to host the platform components.

1.2 Jenkins Runner

A Jenkins runner must be available to execute the CI/CD pipeline defined in the Jenkinsfile. 

1.3 SSH Access

Secure SSH access from Jenkins to the target VM must be configured using SSH key-based authentication.

2. Initial Configuration

2.1 Ansible Inventory Configuration

After provisioning the VM, the following variables must be configured in: ./ansible/inventory/host.ini

  .  ansible_host – IP address or hostname of the VM

  .  ansible_user – Remote SSH user

2.2 Jenkins SSH Credential Configuration

To enable Jenkins to connect to the VM via SSH:

Add a new SSH private key credential in the Jenkins Credentials section and assign the credential ID: ansible_ssh_key

3. Docker Registry Configuration

During the CI/CD process, Docker images must be pushed to a container registry.

3.1 Environment Variable

The Docker registry address must be defined using the environment variable: DOCKER_REGISTRY

3.3 Registry Credentials (VM)

The same credentials must also be configured on the target VM to enable:

  .  Pulling images during deployment

  .  Running updated container instances

4. First-Time Initialization

When running the pipeline for the first time, the INIT parameter in the Jenkinsfile must be set to: true

This step ensures that required dependencies are installed on the VM, including:

  .  Docker Engine

  .  Docker Compose

5. Platform Architecture

After successful pipeline execution, the platform stack is launched.

5.1 Load Balancing Layer

HAProxy is deployed as the ingress entry point.

It distributes incoming traffic to backend instances.

The load balancing strategy used is Round Robin, ensuring even traffic distribution and improved system performance.

5.2 Logging Mechanism

A dedicated syslog-ng container is deployed to centralize logs.

All container outputs are collected.

Logs are stored in: /var/log/containers/container.log inside the syslog-ng container.

A persistent volume is configured to retain logs for future analysis and processing.

The file diagram.png contains a detailed visual representation.

Thanks for your time reading this documentation.