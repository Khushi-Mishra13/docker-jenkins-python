from flask import Flask

app = Flask(__name__)

@app.route("/")
def home ():
	return "Hello from Jenkins + Docker"

@app.route("/health")
def health ():
	return "The page is Healthy"

if __name__ == "__main__" :
	app.run("0.0.0.0", port=8080)
