ACCEPT_INVITATION = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Accept Invitation</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 100vh;
            margin: 0;
            background-color: #f0f0f0;
        }}

        .container {{
            background-color: white;
            padding: 2rem;
            border-radius: 8px;
            border: 1px solid #ccc;
            text-align: center;
        }}

        h1 {{
            color: #333;
        }}

        p {{
            color: #666;
            margin-bottom: 1.5rem;
        }}

        .button {{
            background-color: #4CAF50;
            color: white !important; 
            padding: 0.75rem 1.5rem;
            text-decoration: none;
            border-radius: 5px;
            display: inline-block;
            font-weight: bold;
        }}

        .link {{
            margin-top: 1rem;
            font-size: 0.9rem;
            color: #888;
        }}

        .social-icons {{
            margin-top: 1rem;
        }}

        .social-icons img {{
            width: 24px;
            height: 24px;
            margin: 0 5px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Accept Invitation</h1>
        <p>Please confirm that you want to accept this invitation. Once accepted, you will be able to start using our service!</p>
        <a href="{verify_url}" class="button">Accept Invitation</a>
    </div>
</body>
</html>
"""