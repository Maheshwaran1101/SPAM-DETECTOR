Spam Email Detection
🔹 Overview

This project is a Machine Learning-based web application that classifies emails as:

🚫 Spam (unwanted messages)
✅ Not Spam (normal messages)

The system analyzes the text content of an email and predicts its category.

🔹 How the Project Works
1. Data Collection
A dataset containing emails labeled as spam or ham (not spam) is used.
Each email has:
Text (message content)
Label (spam or not spam)
2. Data Preprocessing
Removed unnecessary columns
Converted labels:
spam → 1
ham → 0
Cleaned and prepared text data
3. Text Vectorization
Used TF-IDF (Term Frequency–Inverse Document Frequency)

👉 Converts text into numerical values so the model can understand it.

Example:

"free money" → [0.8, 0.6, 0.0, ...]
4. Model Training
Used Naive Bayes (MultinomialNB) algorithm

👉 Why this model?

Works well for text classification
Fast and efficient
Based on probability
5. Model Evaluation
Tested model using test data
Achieved accuracy around 95%+
Used:
Accuracy Score
Confusion Matrix
6. Prediction
User enters email text
Text is converted using TF-IDF
Model predicts:
Spam 🚫
Not Spam ✅
7. Web Application
Built using Streamlit
Features:
Input text box
Prediction button
Result display
Background UI design
🔹 Technologies Used
Python 🐍
Pandas
Scikit-learn
Naive Bayes Algorithm
TF-IDF Vectorizer
Streamlit
🔹 Advantages

✔ Fast prediction
✔ Easy to use
✔ Good accuracy
✔ Works well for text data

🔹 Limitations

❌ Assumes words are independent (Naive assumption)
❌ May fail for very complex emails

🔹 Conclusion

This project successfully demonstrates how Machine Learning can be used to automatically detect spam emails.
It combines text processing and probabilistic modeling to achieve high accuracy."# SPAM-DETECTOR" 
