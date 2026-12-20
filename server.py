'''
Executing this function initiates the application of emotion
detection to be executed over the Flask channel and deployed on
localhost:5000.
'''
from flask import Flask, render_template, request
from EmotionDetection import emotion_detector

app = Flask("ed")

@app.route("/emotionDetector")
def emotion_func():
    '''
    important information
    '''
    text = request.args.get("textToAnalyze")
    res = emotion_detector(text)
    if res['dominant_emotion'] is None:
        return "Invalid text! Please try again!"
    return (f"For the given statement, the system response is ",
    f"'anger': {res['anger']}, 'disgust': {res['disgust']}], ",
    f"'fear': {res['fear']}, 'joy': {res['joy']} and ",
    f"'sadness': {res['sadness']}. The dominant emotion is ",
    f"'{res['dominant_emotion']}'.")


@app.route("/")
def index():
    '''
    important information
    '''
    return render_template("index.html")


if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)
