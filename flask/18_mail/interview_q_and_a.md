# Interview Q&A: Flask-Mail

### 1. What is SMTP?
The standard protocol for sending email.

### 2. Why keep credentials in environment variables?
To keep secrets out of source control.

### 3. Why send email in the background?
The mail server can be slow, and the user would have to wait.

### 4. What is an app password?
A separate password for one application, so the main password isn't
shared.

### 5. What is the risk of an open contact form?
Spam and abuse. Add rate limiting, CAPTCHA and fixed recipients.