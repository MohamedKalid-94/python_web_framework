# Interview Q&A: Testing

### 1. What is the Flask test client?
It simulates requests to the app without a running server.

### 2. What is a fixture?
A function that prepares what a test needs and can clean up afterwards.

### 3. Unit vs integration test?
A unit test checks one piece in isolation. An integration test checks
pieces working together.

### 4. Why parametrize?
It covers many inputs without repeating code.

### 5. Is 100% coverage enough?
No. Code can run without its behaviour being properly asserted.