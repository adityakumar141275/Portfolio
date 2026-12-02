
import os

# Create folders
os.makedirs("my_portfolio/templates", exist_ok=True)
os.makedirs("my_portfolio/static", exist_ok=True)

# Create app.py
app_code = '''from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")

    print(name, email, message)
    return "Thank you for contacting me!"

if __name__ == "__main__":
    app.run(debug=True)
'''

# Create HTML
html_code = '''<!DOCTYPE html>
<html>
<head>
    <title>My Portfolio</title>
    <link rel="stylesheet"
    href="{{ url_for('static', filename='style.css') }}">
</head>
<body>
<header>
    <h2>My Portfolio</h2>
    <nav>
        <a href="#home">Home</a>
        <a href="#about">About</a>
        <a href="#skills">Skills</a>
        <a href="#projects">Projects</a>
        <a href="#contact">Contact</a>
    </nav>
</header>

<section id="home" class="hero">
    <h1>Hello, I'm <span>Your Name</span></h1>
    <h2>Python Developer</h2>
    <p>Welcome to my portfolio!</p>
    <a href="#contact" class="btn">Contact Me</a>
</section>

<section id="about">
    <h1>About Me</h1>
    <p>I love Python and web development.</p>
</section>

<section id="skills">
    <h1>My Skills</h1>
    <div class="skills">
        <div>Python</div>
        <div>HTML</div>
        <div>CSS</div>
        <div>Flask</div>
    </div>
</section>

<section id="projects">
    <h1>My Projects</h1>
    <div class="project">
        <h2>Portfolio Website</h2>
        <p>Created using Python and Flask.</p>
    </div>
</section>

<section id="contact">
    <h1>Contact Me</h1>
    <form action="/contact" method="POST">
        <input name="name" placeholder="Your Name" required>
        <input name="email" type="email"
        placeholder="Your Email" required>
        <textarea name="message"
        placeholder="Your Message" required></textarea>
        <button type="submit">Send Message</button>
    </form>
</section>

<footer>© 2026 Your Name</footer>
</body>
</html>
'''

# Create CSS
css_code = '''
* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
    scroll-behavior: smooth;
}

body {
    font-family: Arial, sans-serif;
    background: #0f172a;
    color: white;
}

header {
    display: flex;
    justify-content: space-between;
    padding: 20px 8%;
    background: #020617;
    position: sticky;
    top: 0;
}

nav a {
    color: white;
    text-decoration: none;
    margin: 10px;
}

section {
    padding: 80px 10%;
    text-align: center;
}

.hero {
    min-height: 85vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
}

.hero span {
    color: #38bdf8;
}

.btn, button {
    background: #38bdf8;
    color: black;
    padding: 12px 25px;
    border: none;
    border-radius: 6px;
    text-decoration: none;
    cursor: pointer;
    margin-top: 20px;
}

.skills {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 20px;
    margin-top: 25px;
}

.skills div, .project {
    background: #1e293b;
    padding: 25px;
    border-radius: 10px;
}

.project {
    margin: 20px;
}

form {
    display: flex;
    flex-direction: column;
    max-width: 450px;
    margin: 30px auto;
    gap: 15px;
}

input, textarea {
    padding: 15px;
    border-radius: 6px;
    border: none;
}

textarea {
    height: 120px;
}

footer {
    text-align: center;
    padding: 25px;
    background: #020617;
}
'''

# Save all files
files = {
    "my_portfolio/app.py": app_code,
    "my_portfolio/templates/index.html": html_code,
    "my_portfolio/static/style.css": css_code
}

for filename, content in files.items():
    with open(filename, "w", encoding="utf-8") as file:
        file.write(content)

print("Portfolio folder created successfully!")


