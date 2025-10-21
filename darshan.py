from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Happy Deepawali - Darshan B Suttakoti</title>
        <style>
            body {
                margin: 0;
                height: 100vh;
                background: linear-gradient(45deg, #ff9a9e, #fad0c4, #fbc2eb, #a6c1ee);
                background-size: 400% 400%;
                animation: gradientBG 10s ease infinite;
                font-family: 'Poppins', sans-serif;
                text-align: center;
                color: white;
                overflow: hidden;
            }

            @keyframes gradientBG {
                0% { background-position: 0% 50%; }
                50% { background-position: 100% 50%; }
                100% { background-position: 0% 50%; }
            }

            h1 {
                font-size: 4em;
                margin-top: 100px;
                text-shadow: 0 0 20px #ffd700, 0 0 40px #ff4500;
                animation: glow 2s infinite alternate;
            }

            @keyframes glow {
                from { text-shadow: 0 0 10px #ffae00, 0 0 20px #ff4500; }
                to { text-shadow: 0 0 30px #ffd700, 0 0 60px #ff6347; }
            }

            .name {
                font-size: 2.2em;
                font-weight: bold;
                background: linear-gradient(90deg, #ff9a9e, #fbc2eb, #fad0c4);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
                animation: textSlide 5s linear infinite;
            }

            @keyframes textSlide {
                0% { background-position: 0% 50%; }
                100% { background-position: 100% 50%; }
            }

            .message {
                font-size: 1.5em;
                margin: 20px 10px;
                color: #fff8dc;
                animation: fadeIn 3s ease-in-out infinite alternate;
            }

            @keyframes fadeIn {
                from { opacity: 0.7; }
                to { opacity: 1; }
            }

            .buttons {
                margin-top: 40px;
            }

            .btn {
                display: inline-block;
                text-decoration: none;
                color: white;
                padding: 15px 25px;
                border-radius: 30px;
                margin: 10px;
                font-size: 1.2em;
                transition: 0.3s;
                box-shadow: 0 0 15px rgba(255, 255, 255, 0.4);
            }

            .btn:hover {
                transform: scale(1.1);
                box-shadow: 0 0 25px rgba(255, 255, 255, 0.8);
            }

            .linkedin { background: #0077b5; }
            .github { background: #333; }
            .medium { background: #02b875; }

            .footer {
                position: absolute;
                bottom: 20px;
                width: 100%;
                font-size: 1em;
                color: #fff0b3;
            }
OBOBOB        </style>
    </head>
OBOBOB    <body>
OBOBOB        <h1>🪔 Happy Deepawali 🪔</h1>
        <div class="name">~ DARSHAN B SUTTAKOTI ~</div>
OBOBOB        <p class="message">May your life shine brighter than a thousand diyas and bring endless joy, success, and prosperity!</p>

        <div class="buttons">
            <a href="https://www.linkedin.com/in/darshan-b-suttakoti-585172239/" target="_blank" class="btn linkedin">💼 Connect on LinkedIn</a>
OBOBOB            <a href="https://github.com/darshan-bs-2005" target="_blank" class="btn github">🐙 View My GitHub</a>
            <a href="https://medium.com/@darshanbs189/aws-s3-amazon-simple-storage-service-0ea08cba83d7" target="_blank" class="btn medium">✍️ Read My Blog</a>
OBOBOB        </div>

        <div class="footer">
            ✨ Designed with ❤️ by Darshan | Wishing You a Prosperous Deepawali ✨
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

