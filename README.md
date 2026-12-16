Automated Interview Trainer

Automated Interview Trainer is a web application developed to help students and job seekers prepare for technical interviews. It makes interview practice easier by generating questions based on the user's resume and providing feedback on their answers.

About the Project

Preparing for interviews can be challenging, especially when you are not sure what questions might be asked. This project aims to make that process easier.

Users can upload their resumes, get interview questions related to their skills, answer those questions, and check their performance through a dashboard. It provides a simple platform where users can practice and improve their interview skills.
 Features

User Registration and Login: Allows users to create an account and access the application.
Resume Upload: Users can upload their resumes in PDF, DOCX, or TXT format.
Resume Parsing: Extracts useful information and technical skills from uploaded resumes.
Personalized Questions: Generates interview questions based on the skills mentioned in the resume and the selected company.
Difficulty Levels: Provides questions at easy, medium, and hard levels.
Answer Evaluation: Checks submitted answers using keyword matching and provides feedback.
Performance Dashboard: Helps users view their scores and track their interview practice.
 Database Management: Uses SQLite to store user details and application data.

 Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript
- SQLite
- PyPDF2
- Python-docx

Project Structure

```
Automated-Interview-Trainer/
│
├── app.py
├── evaluation.py
├── question_generator.py
├── resume_parser.py
├── requirements.txt
├── database.db
│
├── templates/
│
└── static/
    └── models/
```
 Getting Started

Follow these steps to run the project on your local system.

 1. Clone the Repository

```
git clone https://github.com/bhavika1234567/automatedinterviewtrainer.git
```

2. Open the Project Folder

```
cd automatedinterviewtrainer
```

 3. Install the Required Packages

```
pip install -r requirements.txt
pip install python-docx
```

 4. Start the Application

```
python app.py
```

 5. Open the Application

Once the server starts, open the following address in your browser:

```
http://127.0.0.1:5000/
```

 How to Use

1. Create an account or log in.
2. Upload your resume.
3. Choose the company for interview preparation.
4. Get questions based on your skills and resume.
5. Answer the questions.
6. View the feedback and scores.
7. Check your progress on the dashboard.

Future Improvements

There are several possibilities for improving this project in the future:

Adding AI-based answer evaluation for more detailed feedback.
Introducing voice-based interview practice.
Adding real-time facial detection during interviews.
Supporting multiple languages.
Including more company-specific interview questions.

 Contributors

This project was developed as a collaborative academic project.
