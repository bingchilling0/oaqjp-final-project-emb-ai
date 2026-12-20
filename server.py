from flask import *
from EmotionDetection import emotion_detector

app = Flask("ed")

@app.route("/emotionDetector")
def emotion_func():
    text = request.args.get("textToAnalyze")
    res = emotion_detector(text)
    return f"For the given statement, the system response is 'anger': {res['anger']}, 'disgust': {res['disgust']}], 'fear': {res['fear']}, 'joy': {res['joy']} and 'sadness': {res['sadness']}. The dominant emotion is '{res['dominant_emotion']}'."


@app.route("/")
def index():
    return render_template("index.html")


if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)