# Vasile Adina Mihaela 314CA – IA1 Project

## Overview
This project is a photo management web application. It demonstrates basic web development concepts, including page routing, user authentication, and image uploads, while maintaining a clean and aesthetic design.

---

## Base Template
- Serves as the foundation for all pages except the upload page.
- Contains the main menu, consistent design, and supporting scripts.
- JavaScript libraries used for enhanced functionality:
  - **jQuery (slim version):** lightweight, supports dynamic features.
  - **Popper.js:** helps position elements on the page.
  - **Bootstrap:** enables interactive components and styling.

---

## Index Page
- Main gallery view page.
- The **upload option is hidden** until the administrator is logged in.
- Displays initial images (not from the uploads folder).
- After login, images from uploads are also displayed.

---

## About Page
- General text presentation and project description.
- Includes a gradient effect on text boxes for aesthetic appeal.

---

## Login Page
- Allows administrator authentication.
- **Credentials:**  
  - Username: `test`  
  - Password: `test123`
- Displays an error message for incorrect credentials.
- On successful login:
  - Redirects to the upload page.
  - Signals that the user is authenticated.
  - Shows the upload option in the menu.

---

## Upload Page
- Separate from other pages to highlight administrative privileges.
- Two category folders for organizing uploaded images.
- Optionally, a title can be assigned to uploads.
- Provides immediate feedback:
  - On first visit: message confirming upload privileges.
  - After a successful upload: confirmation message.
- Uploaded images appear in the gallery (`view-gallery`) once added.

---

## Challenges and Lessons Learned
- Linking pages together while maintaining a consistent, aesthetic design.
- Understanding how the Dockerfile works and configuring it correctly.
- Appreciating the amount of effort involved in building a fully functional website.

---

## How to Run the Project

### Using Python & Flask

```bash
1. **Create a virtual environment**:
python3 -m venv venv
source venv/bin/activate

2. **Install dependencies:**
pip install -r requirements.txt

3. **Run the application:**
export FLASK_APP=app.py
export FLASK_ENV=development   # optional, enables debug mode
flask run

4. **Open the browser:** 
Open your browser at http://127.0.0.1:5000
