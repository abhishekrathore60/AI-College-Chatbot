from flask import Flask, render_template, request

app = Flask(__name__)

responses = {
    "admission": "Admissions are open from June to August.",
    "fees": "The annual fees are approximately ₹80,000.",
    "hostel": "Hostel facilities are available for boys and girls.",
    "placement": "Top companies visit every year for placements.",
    "courses": "We offer B.Tech, MBA, BCA, and MCA programs."
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get")
def chatbot_response():
    user_input = request.args.get('msg').lower()

    for key in responses:
        if key in user_input:
            return responses[key]

    return "Sorry, I couldn't understand your query."

if __name__ == "__main__":
    app.run(debug=True)