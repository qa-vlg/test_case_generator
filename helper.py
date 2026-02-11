

class PayloadData:

    model = "llama3.2"
    messages=[{
        "role": "user", 
        "content": '''
            You're a professional test case writer. 
            Your task is to create comprehensive list of testcases 
            for a login form that has only username, password fields and login button. 
            Return as JSON"
            '''
    }]
    options = {"options": {"temperature": 0}}


