# Flask Greet Application – AWS CI/CD Deployment

An end-to-end DevOps project demonstrating the containerization and automated deployment of a Flask application using **Docker, AWS, and GitHub Actions**.

The project started by cloning an existing Flask application from GitHub, troubleshooting application-level issues, upgrading dependencies, and building an automated CI/CD deployment workflow on AWS EC2.

## 🚀 Project Overview

The application allows users to enter their name and receive a personalized greeting.

The application is containerized using Docker, stored in Amazon ECR, and deployed to an AWS EC2 instance through GitHub Actions and AWS Systems Manager (SSM).

The application is accessible through a custom DuckDNS domain with HTTPS enabled.

## 🛠️ Tech Stack

| Category | Tools |
|---|---|
| Application | Python, Flask |
| Version Control | Git, GitHub |
| Containerization | Docker |
| CI/CD | GitHub Actions |
| Cloud Platform | AWS |
| Compute | Amazon EC2 |
| Container Registry | Amazon ECR |
| Access Management | AWS IAM |
| Remote Deployment | AWS Systems Manager (SSM) |
| Web Server / Reverse Proxy | Nginx |
| Domain | DuckDNS |
| SSL | Let's Encrypt, Certbot |

## 🏗️ Architecture & Deployment Workflow

1. Clone the Flask application repository from GitHub.
2. Troubleshoot application errors and update outdated dependencies.
3. Build a Docker image for the Flask application.
4. Push the Docker image to Amazon ECR.
5. Trigger the CI/CD workflow using GitHub Actions.
6. Configure AWS credentials securely through GitHub Actions Secrets.
7. Use AWS Systems Manager (SSM) to send deployment commands to EC2.
8. Authenticate with Amazon ECR and pull the latest Docker image.
9. Stop and remove the previous application container.
10. Start the updated container on port `8081`.
11. Configure Nginx as a reverse proxy to forward incoming requests to the Flask container.
12. Enable HTTPS using Let's Encrypt and Certbot.

## 🔐 Security Implementation

- **IAM Roles & Policies:** Configured EC2 IAM roles and deployment permissions for AWS services.
- **GitHub Secrets:** Stored AWS access credentials securely as repository secrets.
- **AWS Systems Manager:** Used SSM for remote deployment instead of direct SSH-based deployment.
- **Security Groups:** Configured inbound network access for required application and web traffic.
- **Amazon ECR Authentication:** Used AWS CLI authentication for secure Docker image retrieval.
- **HTTPS:** Enabled encrypted application access using Let's Encrypt SSL certificates.

## 🧩 Real-World Challenges & Troubleshooting

This project involved several practical issues:

- **Legacy Dependency Conflicts:** The starter repository contained outdated Flask/Werkzeug dependencies (`Flask==1.1.2`), causing compatibility issues with newer Python runtimes. Upgraded dependencies and adjusted the pytest suite.
- **Flask Routing Issues:** Worked with the existing Heroku Procfile, Gunicorn configuration, and `/hello` and `/greet` routes. Adjusted Flask entry-point and GET/POST request handling.
- **AWS CLI Missing on EC2:** Resolved the `aws: not found` error by installing AWS CLI.
- **ECR Authentication Failure:** Fixed `no basic auth credentials` by configuring IAM permissions and ECR authentication.
- **Docker Port Conflict:** Host-level Nginx was already using port 80. Investigated using `ss -tulpn` and mapped the Docker container to port `8081`.
- **Browser Connection Timeout:** Updated EC2 Security Group inbound rules to allow the required traffic.
- **Nginx Configuration:** Created a separate server block for the Flask application without disturbing the existing Nginx configuration.
- **SSL Configuration:** Configured DuckDNS domain mapping and resolved HTTPS setup using Certbot and Let's Encrypt.

## 📂 Application Details

- **Framework:** Flask
- **Container Port:** `5000`
- **EC2 Host Port:** `8081`
- **Reverse Proxy:** Nginx
- **Container Registry:** Amazon ECR

## 🌐 Live Application

**Application URL:** https://palak-greet.duckdns.org

## 📚 Key Learnings

- Cloning, understanding, and troubleshooting an existing application.
- Resolving Python dependency compatibility issues.
- Docker image creation and container management.
- AWS EC2, ECR, IAM, and Systems Manager integration.
- CI/CD pipeline automation using GitHub Actions.
- Nginx reverse proxy configuration.
- Domain mapping and HTTPS/SSL implementation.
- Troubleshooting real-world application and deployment issues.

## 🎯 Project Outcome

Successfully deployed a Dockerized Flask application on AWS EC2 using an automated GitHub Actions workflow, Amazon ECR, and AWS Systems Manager.

This project provided practical exposure to **Cloud Infrastructure, Containerization, CI/CD Automation, Security, and Deployment Troubleshooting**.

---

**Built as a hands-on DevOps learning project.**
