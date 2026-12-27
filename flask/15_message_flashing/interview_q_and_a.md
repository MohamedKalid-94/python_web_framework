
# Module 15: Flask Message Flashing – Interview Questions

## Beginner Questions

### 1. What are flash messages in Flask?

**Answer:** Flash messages are temporary notifications used to communicate the result of an operation to a user.

### 2. Which function creates a flash message?

**Answer:**

```python
flash("Operation successful!", "success")
```

### 3. Which function retrieves flash messages?

**Answer:**

```python
get_flashed_messages()
```

### 4. Why do flash messages require a secret key?

**Answer:** Flask's default flash message mechanism uses session storage, which requires the application secret key to sign its session cookie.

### 5. Where are flash messages commonly displayed?

**Answer:** They are commonly displayed in a shared base HTML template using Jinja2.

## Intermediate Questions

### 6. What are flash message categories?

**Answer:** Categories identify the type of notification, such as success, error, warning, and info.

### 7. How do you retrieve messages with categories?

**Answer:**

```python
get_flashed_messages(with_categories=True)
```

### 8. How do you display flash messages using Jinja2?

**Answer:** Use a `with` block and a `for` loop to retrieve and display each message.

### 9. Are flash messages permanent?

**Answer:** No. They are intended to be temporary and are normally consumed when retrieved.

### 10. Why are flash messages commonly used with redirect()?

**Answer:** They allow Flask to provide feedback on the destination page after processing a request.

## Advanced Questions

### 11. What is category_filter?

**Answer:** It allows the application to retrieve only flash messages belonging to specified categories.

### 12. What happens when get_flashed_messages() is called?

**Answer:** It retrieves pending flash messages and normally removes them from the pending session message list.

### 13. What happens if a flash message is never retrieved?

**Answer:** It remains pending in the session until retrieved or the session data is otherwise cleared or expires.

### 14. Can flash messages store large amounts of data?

**Answer:** They are designed for small messages. Large amounts of data can exceed practical cookie-size limits when using Flask's default session implementation.

### 15. What is the difference between flash messages and session variables?

**Answer:** Flash messages are temporary notifications intended to be consumed on retrieval. Session variables are general user-specific values that remain available until changed, removed, or the session expires.
