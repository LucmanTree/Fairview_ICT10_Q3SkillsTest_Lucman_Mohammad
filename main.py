from pyscript import document, display 

def account_creation(e):
    username = document.getElementById("username").value
    password = document.getElementById("password").value
    username_length = len(username)
    password_length = len(password)
    passwordhasletter = any(char.isalpha() for char in password)
    passwordhasnumber = any(char.isdigit() for char in password)
    
    if username_length < 7:
        display(f"username must be at least 7 characters long.", target='output')
        if not passwordhasletter:
            display(f"password must contain letters.", target='output')
        if not passwordhasnumber:
             display(f"password must contain numbers.", target='output')
        if password_length < 10:
            display(f"password must be at least 10 characters long.", target='output')
    else:
        display(f"Account created successfully!", target='output')