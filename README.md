# Azure Student Management System



Project Overview



The Azure Student Management System is a cloud infrastructure project designed to demonstrate how Microsoft Azure services can support student information management, document storage, application hosting, and cloud security.



The project uses Azure SQL Database for structured student records, Azure Blob Storage for document storage, and Azure App Service as the planned hosting environment for a Python and Flask web application.



Current status: Azure infrastructure has been provisioned, the database tables and sample data have been created, and security settings have been documented. The Flask application is still under development.



Project Objectives



\- Deploy and organize cloud resources using Microsoft Azure.

\- Design a relational database for students, courses, and results.

\- Demonstrate private document storage using Azure Blob Storage.

\- Configure managed identity and Azure role-based access control (RBAC).

\- Prepare an Azure App Service environment for a Python/Flask application.

\- Document the architecture, security configuration, and implementation process.



Azure Services Used



1\. Azure Resource Group



Resource: "rg-student-management"



The Resource Group organizes the Azure resources associated with the project, making them easier to manage.



2\. Azure SQL Database



Database: "studentmanagement"

Server: "student-management-sql-2026"



The database stores structured information in three tables:



\- "Students" — student names, email addresses, and registration dates.

\- "Courses" — course names and course codes.

\- "Results" — student grades linked to students and courses through foreign keys.



Sample records were inserted, and SQL queries were tested to demonstrate how related data can be retrieved.



3\. Azure Blob Storage



Storage Account: "managementstorage2026"

Container: "student-documents"



Blob Storage provides a place to store files such as student documents. The container is configured for private access, and a test document was uploaded.



4\. Azure Storage Security



The documented configuration includes secure transfer, TLS 1.2, disabled anonymous Blob access, Microsoft-managed encryption keys, and soft-delete settings.



The Storage Account's public network access remains enabled, so the project does not currently claim private-network isolation.



5\. Azure App Service



App Service: "julius-cloud-student-portal"



The Linux App Service was provisioned using the Free F1 tier as the planned hosting environment for the Python/Flask application. The custom application code still needs to be developed and deployed.



6\. Managed Identity and RBAC



A system-assigned managed identity was enabled for the App Service. The identity was assigned the "Storage Blob Data Contributor" role to support authorized Blob Storage operations.



The role assignments and database permissions will be reviewed and verified as application integration progresses.



Planned Application Features



\- Student registration and record management.

\- Course management.

\- Results and grade management.

\- Lecturer and administrator accounts.

\- Role-based application access.

\- Student document uploads.

\- Integration with Azure SQL Database and Blob Storage.

\- Application monitoring and logging.



These features are planned and are not yet complete.



Project Folder Guide



Folder| Contents

"01-architecture"| Azure architecture diagram

"02-resource-group"| Resource Group evidence

"03-azure-sql-database"| SQL Database evidence

"04-azure-blob-storage"| Storage Account and document evidence

"05-storage-security"| Storage security configuration evidence

"06-managed-identity-rbac"| Managed identity and role assignment evidence

"07-azure-app-service"| App Service evidence

"08-screenshots"| Additional project screenshots

"09-documentation"| Project reports and supporting documents

"database"| SQL scripts

"src"| Application source code



Technology Stack



\- Microsoft Azure

\- Azure SQL Database

\- Azure Blob Storage

\- Azure App Service

\- Python and Flask (application development)

\- Microsoft Entra ID and Azure RBAC

\- Git and GitHub for version control



Learning Outcomes



This project demonstrates practical experience with cloud resource provisioning, relational database design, cloud document storage, storage security, managed identities, RBAC, and application hosting.



Future Work



1\. Develop the Python/Flask application.

2\. Verify the App Service identity's database permissions.

3\. Integrate the application with Azure SQL Database.

4\. Implement document uploads using Blob Storage.

5\. Develop authentication and application roles.

6\. Configure application monitoring and logging.

7\. Test and deploy the completed application.

8\. Publish the source code and documentation to GitHub.



Project Disclaimer



This is a learning and portfolio project. Sample student records are fictional. The application remains under development and is not yet production-ready.


Container Build and Jenkins CI

The Flask application can be built and run in Docker from the repository root:

```sh
docker build -t student-management .
docker run --rm -p 8000:8000 -v student-management-data:/app/instance student-management
```

Open `http://localhost:8000` to view the dashboard. The named Docker volume stores the SQLite database beyond the lifetime of a container. Set the `PORT` environment variable when running the image if the container should listen on a different port.

Run the unit tests locally with `python -m unittest discover -s tests -v`.

The `Jenkinsfile` defines a CI pipeline with checkout, unit tests, Docker image build, and a container smoke test. Configure a Linux Jenkins agent with the Docker CLI and access to a Docker daemon; it also needs the Pipeline plugin and permission to run Docker commands. Create a Pipeline job pointing at this repository so Jenkins can load the `Jenkinsfile`. The pipeline tags each successful image with the Jenkins build number (for example, `student-management:12`).

The pipeline currently builds and verifies the image locally on the Jenkins agent. It does not publish to a container registry or deploy to Azure; those steps require a target registry or App Service configuration and Jenkins credentials.
