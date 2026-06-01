# Authentication System using Tkinter

A simple GUI-based authentication system built with Python and Tkinter. Users can enter a username and password, and the application verifies the credentials before granting or denying access.

## Features

- Graphical User Interface (GUI) using Tkinter
- Username and password authentication
- Displays access status instantly
- Simple and beginner-friendly Python project

## Technologies Used

- Python 3
- Tkinter

## Project Structure

```text
├── authentication.py
├── README.md
├── output1.png
└── output2.png
```

## How It Works

The application checks the entered credentials against predefined usernames and passwords:

| Username | Password |
|----------|----------|
| mehedi   | open     |
| Admin    | admin    |

If the credentials match, the application displays:

```text
Access Granted
```

Otherwise:

```text
Access Denied
```

## Installation

1. Clone the repository:

```bash
git clone <your-repository-url>
```

2. Navigate to the project directory:

```bash
cd <repository-name>
```

3. Run the program:

```bash
python authentication.py
```

## Screenshots

### Authentication Window

![Authentication Window](output1.png)

### Successful Login

![Successful Login](output2.png)

## Code Overview

The authentication logic:

```python
if ((username == 'mehedi' and password == 'open') or
    (username == 'Admin' and password == 'admin')):
    result_label.configure(text='Access Granted')
else:
    result_label.configure(text='Access Denied')
```

## Future Improvements

- Hide password using `show="*"`
- Add multiple user accounts
- Store credentials in a database
- Implement password hashing
- Add registration functionality

## Author

Mehedi Sohel

