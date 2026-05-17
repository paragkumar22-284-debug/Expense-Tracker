
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
	if request.method == "POST":
		expense = request.form["expense"]

		with open("expenses.txt", "a") as file:
			file.write(expense + "\n")

		return redirect("/")

	expenses = []

	try:
		with open("expenses.txt", "r") as file:
			expenses = [line.strip() for line in file.readlines() if line.strip()]
	except FileNotFoundError:
		# No expenses yet
		expenses = []

	return render_template("index.html", expenses=expenses)

if __name__ == "__main__":
	app.run(debug=True)
