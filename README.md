# Hospital Management System 🏥

## Description
The Hospital Management System is a web-based application designed to streamline the management of hospital operations. It provides an integrated platform for managing patients, doctors, appointments, prescriptions, and receptionists. Built using Django, this system ensures efficient and secure handling of hospital data.

## Features
- **Patient Management**: Register, login, view prescriptions, and manage appointments.
- **Doctor Management**: Manage patient records, view appointments, and prescribe medications.
- **Receptionist Dashboard**: Handle patient and doctor registrations, manage appointments, and oversee hospital operations.
- **Appointment Booking**: Patients can book appointments with doctors based on availability.
- **Prescription Management**: Doctors can create and manage prescriptions for patients.
- **User Authentication**: Secure login and registration for patients, doctors, and receptionists.

## Technologies Used
- **Backend**: Django (Python)
- **Frontend**: HTML, CSS
- **Database**: SQLite3
- **Other Tools**: Django Admin Panel

## Setup Instructions
1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```bash
   cd Hospital-Management-System
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Apply migrations:
   ```bash
   python manage.py migrate
   ```
5. Run the development server:
   ```bash
   python manage.py runserver
   ```
6. Open the application in your browser at `http://127.0.0.1:8000`.

## Folder Structure
- `accounts/`: Handles user authentication and account management.
- `appointments/`: Manages appointment booking and scheduling.
- `doctors/`: Contains doctor-related functionalities.
- `patients/`: Manages patient-related operations.
- `Reception/`: Handles receptionist operations.
- `static/`: Contains static files like CSS.
- `templates/`: Stores HTML templates for the application.

## Contributing
Contributions are welcome! Please fork the repository and submit a pull request for any improvements or bug fixes.

## License
This project is licensed under the MIT License.
