import fasttext
import os
os.makedirs("backend/models", exist_ok=True)
detector = fasttext.train_supervised(
     input="data/detector_train.txt",
     epoch=50,
     dim=50, #Dimensions of word vector
     lr=0.5, #Learning Rate
     wordNgrams=2, #Use two word combinations
     verbose=2, #2 detailed logs
     minn=2,# Detects word variation
     maxn=5# Deeper subword learning
)
detector.save_model("backend/models/detector.bin")

classifier = fasttext.train_supervised(
     input="data/classifier_train.txt",
     epoch=50,
     dim=50,
     lr=0.5,
     wordNgrams=2,
     verbose=2,
     minn=2,
     maxn=5
)
classifier.save_model("backend/models/classifier.bin")
print("Training complete")
