from flask import Flask , render_template , request
# import google.generativeai as genai
import os

# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# model = genai.GenerativeModel("gemini-1.5-flash")

from google import genai
client = genai.Client(api_key="AIzaSyC2JUUpsuf7dQhtCotdKrZ6i4BZHNqbU90")
app = Flask(__name__)

@app.route('/',methods=['GET','POST'])
def index():
    if request.method == 'GET':
        return render_template('index.html')
    elif request.method == 'POST':
        v1=request.form['inp1']
        v2=int(request.form['inp2'])
        v3=int(request.form['inp3'])
        v4=request.form['inp4']

        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=f"user want to plan a trip at {v1} and his budget "
        f"is {v2} he want to stay for {v3} and his interest his {v4} generate {v3} days plan. "
                                                     f"Mandaterly give all the output in html format"
        )

        result=response.text

        return render_template('result.html',res=result)

app.run(debug=True)

# from flask import Flask, render_template, request
# import google.generativeai as genai
# import os
#
# genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
# model = genai.GenerativeModel("gemini-1.0-pro")
#
# app = Flask(__name__)
#
# @app.route('/', methods=['GET', 'POST'])
# def index():
#     if request.method == 'GET':
#         return render_template('index.html')
#
#     try:
#         v1 = request.form['inp1']
#         v2 = int(request.form['inp2'])
#         v3 = int(request.form['inp3'])
#         v4 = request.form['inp4']
#
#         prompt = (
#             f"User wants to plan a trip to {v1}. "
#             f"Budget is {v2}. "
#             f"Duration is {v3} days. "
#             f"Interest is {v4}. "
#             f"Generate a {v3}-day travel plan in HTML format."
#         )
#
#         response = model.generate_content(prompt)
#         return render_template('result.html', res=response.text)
#
#     except Exception as e:
#         return render_template('result.html', res=f"<pre>{e}</pre>")
