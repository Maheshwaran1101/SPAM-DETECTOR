📊 1. Overall Project Flow Diagram
[ Dataset (spam.csv) ]
            ↓
[ Data Preprocessing ]
            ↓
[ TF-IDF Vectorization ]
            ↓
[ Train-Test Split ]
            ↓
[ Naive Bayes Model ]
            ↓
[ Prediction ]
            ↓
[ Output: Spam / Not Spam ]
📌 Explanation:

This diagram shows the complete workflow of the project from dataset input to final prediction.

📊 2. Text to Number Conversion (TF-IDF)
Text Data:
"free money"
"hello friend"

        ↓

TF-IDF Conversion

        ↓

Numerical Data:
[0.8, 0.6, 0.0]
[0.0, 0.0, 0.9]
📌 Explanation:

TF-IDF converts text into numerical values so that the machine learning model can process it.

📊 3. Naive Bayes Working Diagram
           "Free Offer"
               ↓
   ------------------------
   |                      |
[Spam Probability]   [Not Spam Probability]
       ↓                      ↓
     0.33                   0.01
           ↓
   Choose Higher Value
           ↓
         SPAM
📌 Explanation:

Naive Bayes calculates probabilities for each class and selects the class with the highest probability.

📊 4. Train-Test Split
Total Data
   │
   ├── Training Data (80%) → Used to train model
   │
   └── Testing Data (20%) → Used to evaluate model
📌 Explanation:

Data is divided into training and testing sets to check model performance on unseen data.

📊 5. Confusion Matrix Diagram
                    Predicted
                 Ham        Spam
Actual Ham      [950]        [5]
Actual Spam     [20]        [140]
📌 Explanation:
950 → Correctly predicted NOT spam
140 → Correctly predicted spam
5, 20 → Incorrect predictions
📊 6. Streamlit Web App Flow
User Input (Email Text)
            ↓
   Streamlit Interface
            ↓
   Load Saved Model (.pkl)
            ↓
   Convert Text (TF-IDF)
            ↓
   Prediction (Naive Bayes)
            ↓
   Display Result (Spam / Not Spam)
📌 Explanation:

This diagram shows how the web app processes user input and displays results.