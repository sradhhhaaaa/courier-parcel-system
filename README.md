# Courier Parcel Record System

A Django-based web application for managing courier parcel records. The system provides a secure and user-friendly interface to add, view, edit, and delete parcel details.

## Features

- User authentication (Login, Signup, Logout)
- Add new parcel records
- View all parcels
- Edit parcel information
- Delete parcel records
- Responsive interface

## Technologies Used

- Django
- Python
- HTML
- CSS
- Bootstrap 5
- SQLite3

## Installation

Clone the repository:

```bash
git clone https://github.com/sradhhhaaaa/courier-parcel-system.git
```

Navigate to the project folder:

```bash
cd courier-parcel-system
```

Create a virtual environment:

```bash
python -m venv virtual
```

Activate the virtual environment:

**Windows**

```bash
virtual\Scripts\activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Run the server:

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

## Project Structure

```
courier-parcel-system/
├── courierproject/
├── parcel/
├── templates/
├── manage.py
├── requirements.txt
└── .gitignore
```

## Future Enhancements

- Parcel tracking status
- Search and filter parcels
- Email notifications
- Dashboard analytics

## Author

**Sradha Praveen**  
B.Tech Computer Science  
Christ College of Engineering, Irinjalakuda
