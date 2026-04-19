import fasttext
detector = fasttext.load_model("models/detector.bin")
classifier = fasttext.load_model("models/classifier.bin")

def analyze_input(text):
    label, confidence = detector.predict(text)
    if confidence[0] < 0.85:
        return {"type": "not_math"}
    if label[0] == "__label__notmath":
        return {"type": "not_math"}
    problem_type, conf2 = classifier.predict(text)
    return{
        "type": "math",
        "category": problem_type[0].replace("__label__",""),
        "confidence":float(conf2[0])
    }
print(analyze_input("integration x^2"))
print(analyze_input("hello bro"))
print(analyze_input("derivate 2x"))
print(analyze_input("hey their"))