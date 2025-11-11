from flask import Flask,render_template_string

app=Flask(__name__)

HTML_TEMPLATE="""
<!DOCTYPE html>
<html>
    <body>
        <h1>Welcome to Jenkins CICD</h1>
    </body>
</html>
"""

def main():
    return render_template_string(HTML_TEMPLATE)

if __name__ == main:
    app.run()