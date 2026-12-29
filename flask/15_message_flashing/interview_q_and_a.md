# Interview Q&A: Message Flashing

### 1. What is flashing?
Storing a one-time message to show the user, usually on the next page.

### 2. Where are messages kept?
In the session.

### 3. Why does a refresh remove the message?
Reading the messages removes them from the session.

### 4. What are categories?
Labels such as success or error, used for styling or filtering.

### 5. Why redirect after a successful POST?
It avoids resubmission, and the flashed message survives the redirect.