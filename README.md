
# Azure Student Registration Application

## Project Overview

A cloud-hosted Student Registration Application built using
Azure Virtual Machine, Apache, Azure App Service and Python Flask.

The application allows students to submit their registration
details through a web form and displays the registration
confirmation on the same webpage.

## Architecture

Student Browser
      |
      v
Azure Virtual Machine
Apache Web Server
(HTML, CSS, JavaScript)
      |
      | HTTP POST / JSON
      v
Azure App Service
Python Flask REST API
      |
      v
Registration Response
Displayed on Same Webpage

## Technologies Used

- Microsoft Azure
- Azure Virtual Machine
- Ubuntu Linux
- Apache2
- Azure App Service
- Python
- Flask REST API
- HTML
- CSS
- JavaScript
- Git and GitHub

## Project Structure

azure-student-registration-app/
|
|-- frontend/
|   |-- index.html
|   |-- style.css
|   |-- script.js
|
|-- backend/
|   |-- app.py
|   |-- requirements.txt
|   |-- startup.sh
|
|-- .gitignore
|-- README.md

## Frontend Deployment

1. Install Apache2 on Ubuntu VM.
2. Copy frontend files into /var/www/html/.
3. Configure Azure Network Security Group to allow HTTP port 80.
4. Access the website using the VM public IP.

## Backend Deployment

1. Create an Azure App Service.
2. Select Linux and Python runtime.
3. Install application dependencies.
4. Deploy backend files.
5. Configure startup command.
6. Verify the application health endpoint.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | API status |
| GET | /health | Health check |
| POST | /register | Register student |

## Application Workflow

1. Student opens the registration website.
2. Student enters personal and course details.
3. JavaScript sends the data to Flask API.
4. Flask validates the submitted details.
5. API generates a registration ID.
6. JSON response is returned.
7. Registration confirmation appears on the same webpage.

## Future Enhancements

- Azure Database for PostgreSQL integration.
- Persistent student registration records.
- GitHub Actions CI/CD pipeline.
- Application monitoring using Azure Monitor.
- Secure API authentication.
- Custom domain and HTTPS.

## Learning Objectives

- Host a static website on Azure VM.
- Configure and manage Apache web server.
- Deploy Python applications using Azure App Service.
- Develop and consume REST APIs.
- Integrate frontend and backend services.
- Implement cloud-based application deployment.
