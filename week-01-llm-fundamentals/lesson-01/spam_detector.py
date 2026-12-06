email = "Congratulations! You won a free prize!"

if "free" in email.lower() or "won" in email.lower():
    print("This email might be spam.")
else:
    print("This email looks normal.")
