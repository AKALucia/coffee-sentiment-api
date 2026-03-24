from fastapi import FastAPI, Query
import requests

app = FastAPI(title="Coffee Shop Sentiment Analysis API")

# 调用的现成模型接口
EXTERNAL_API = "http://text-processing.com/api/sentiment/"

@app.get("/")
def home():
    return {
        "status": "online",
        "message": "Welcome to the Coffee Review Analysis Microservice",
        "usage": "Use /docs for interactive testing."
    }

@app.post("/predict")
def predict(review: str = Query(..., description="The coffee shop review text to analyze")):
    try:
        # 调用外部成熟模型
        response = requests.post(EXTERNAL_API, data={'text': review})
        data = response.json()
        
        # 结果映射
        label_map = {"pos": "Positive", "neg": "Negative", "neutral": "Neutral"}
        res_label = data['label']
        
        return {
            "review_text": review,
            "sentiment": label_map.get(res_label),
            "confidence_scores": data['probability'],
            "provider": "NLP Cloud Infrastructure"
        }
    except Exception as e:
        return {"error": str(e), "message": "External API connection failed"}
