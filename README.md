# Event Management System 
# Event Management System

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white) ![GitHub](https://img.shields.io/badge/GitHub-Version%20Control-181717?style=for-the-badge&logo=github)

## Project Overview

The Event Management System is a Python web application project intended to simplify event planning, organization and administration through a centralized platform. The project explores the use of web technologies to streamline event-related workflows.

## Project Objectives

- Centralize event information and administrative workflows.
- Simplify event planning and coordination.
- Provide an organized foundation for managing bookings and participants.
- Support maintainable application development.

## Application Scope

Potential use cases include weddings, birthday celebrations, engagement ceremonies, corporate events and other social gatherings. The availability of individual features depends on the current implementation.

## Technology Stack

| Technology                | Purpose                               |
|---------------------------|---------------------------------------|
| Python                    | Application development               |
| Django (verify in source) | Web application framework             |
| Git and GitHub            | Version control and source management |

## Conceptual Architecture

The following diagram illustrates a proposed web application workflow rather than a verified implementation diagram.

``` mermaid
flowchart TD
    A[User] --> B[Web Interface]
    B --> C[Application Logic]
    C --> D[Event Management Workflows]
    D --> E[(Data Storage)]
    E --> C
    C --> B
```

## Repository Structure

``` text
Event-Management-System-/
├── Myproject/       # Application source folder
├── .gitignore       # Git exclusion rules
├── README.md        # Project documentation
└── pyvenv.cfg       # Existing local environment configuration
```

## Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/TanmayPatel143/Event-Management-System-.git
cd Event-Management-System-
```

### 2. Create a virtual environment

``` powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

Locate the project's dependency manifest. If a `requirements.txt` file is provided, install it from its containing directory:

``` bash
python -m pip install -r requirements.txt
```

If no dependency manifest exists, consult the application imports and original development environment to determine the required packages.

### 4. Configure and run the application

If the application uses Django, locate `manage.py` inside `Myproject` and open a terminal in its containing directory. Configure the database and environment variables required by the application before running:

``` bash
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/` in your browser. These commands are applicable only if the project is a Django application and its dependencies and configuration are complete.

## Security and Configuration

- Keep secret keys, database credentials and API tokens outside version control.
- Exclude virtual environments, local databases, private uploads and cache files.
- Review GitHub security alerts and rotate any exposed credentials.
- Use a fresh virtual environment rather than reusing the tracked `pyvenv.cfg` file.

## Future Enhancements

- Event scheduling and booking workflows
- Customer and participant management
- Administrative dashboard and reporting
- Automated notifications
- Role-based access control
- Responsive user interface
- Production deployment and automated testing

These are proposed enhancements, not a list of verified existing features.

## Author

**Tanmay Patel**

GitHub: [TanmayPatel143](https://github.com/TanmayPatel143)
