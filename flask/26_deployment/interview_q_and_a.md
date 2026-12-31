# Interview Q&A: Deployment

### 1. Why not use the Flask development server?
It is not designed for production security, stability or load.

### 2. What does Gunicorn do?
It is a WSGI server that runs worker processes for your app.

### 3. Why put Nginx in front?
It can handle HTTPS, static files and buffering of slow clients.

### 4. What problem does Docker solve?
The app runs in the same packaged environment on different machines.

### 5. Why is in-memory data a problem with several workers?
Each process has its own copy. Use a database or Redis.

### 6. Why bind to `0.0.0.0` in a container?
So traffic from outside the container can reach the app.