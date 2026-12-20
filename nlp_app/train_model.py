import joblib
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB

messages = [
    # Spam Messages (1)
    "Congratulations! You won a free iPhone. Click here to claim now.",
    "Free entry in a weekly competition to win cash prize of 10000!",
    "Urgent! Your bank account is blocked. Update KYC immediately via link.",
    "Win free recharge of 500 rupees today only! Offer expires soon.",
    "You have been selected for a free gift voucher. Call now to claim.",
    "CLAIM YOUR PRIZE! Send your bank details to receive lottery money.",
    "Hot singles in your area waiting to chat. Click link now.",
    "Your mobile number won 5 lakh rupees in KBC lottery. Contact us.",
    "Get instant personal loan without documents. Apply at bit.ly/loan",
    "Limited time offer! Buy 1 get 5 free. Click here to order.",
    
    # Normal Messages (0)
    "Hey, are we meeting for lunch today at 1 pm?",
    "Please send me the college notes and PDF by evening.",
    "Happy birthday! Have a great year ahead.",
    "Can you call me when you are free from class?",
    "Mom said to bring milk and bread on your way home.",
    "Your Amazon order has been shipped and will arrive tomorrow.",
    "What time is our project submission tomorrow?",
    "Let's go for a movie this weekend if everyone agrees.",
    "Thanks for helping me with the Django assignment yesterday.",
    "Good morning! Did you reach the office safely?"
]

labels = [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

vectorizer = CountVectorizer()
X = vectorizer.fit_transform(messages)

model = MultinomialNB()
model.fit(X, labels)

joblib.dump(model, 'nlp_app/model.pkl')
joblib.dump(vectorizer, 'nlp_app/vectorizer.pkl')

print("Updated Model successfully save ho gaya!")