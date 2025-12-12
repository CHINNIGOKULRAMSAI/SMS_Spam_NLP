# SMS Spam Classifier - Frontend Setup Guide

## 🎉 What's New

Your SMS Spam Classifier project now includes a modern web frontend! 

### New Components

- **HTML Frontend** (`templates/index.html`) - Beautiful, responsive user interface
- **CSS Styling** (`static/style.css`) - Modern design with animations and gradients
- **JavaScript** (`static/script.js`) - Client-side logic for form handling and API interaction

## 🚀 Getting Started

### Prerequisites

Make sure all dependencies are installed:

```bash
pip install -r requirements.txt
```

The project already has FastAPI configured in `main.py` for the backend.

### Running the Application

1. **Navigate to the project directory:**
   ```bash
   cd c:\Users\nagad\OneDrive\Desktop\MLPROject\NLPp\SMS_Spam_Classifier
   ```

2. **Start the FastAPI server:**
   ```bash
   uvicorn main:app --reload
   ```

3. **Open your browser:**
   - Navigate to `http://localhost:8000`
   - You should see the SMS Spam Classifier interface

### How to Use the Frontend

1. Enter or paste an SMS message in the text input area
2. Click the "Classify Message" button
3. The model will analyze your message and display:
   - **Status**: Whether it's SPAM or NOT SPAM
   - **Confidence**: How confident the model is (0-100%)
   - **Your Message**: The original text you submitted

## 📁 Project Structure

```
SMS_Spam_Classifier/
├── main.py                    # FastAPI application
├── requirements.txt           # Python dependencies
├── src/
│   ├── pipeline/
│   │   └── predict_pipeline.py  # ML prediction logic
│   └── ...
├── templates/
│   └── index.html            # Frontend HTML
└── static/
    ├── style.css             # Frontend styling
    └── script.js             # Frontend logic
```

## 🎨 Features

- **Modern UI**: Clean, intuitive design with smooth animations
- **Real-time Classification**: Instant feedback on spam detection
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Visual Feedback**: Loading spinner and confidence bar
- **Error Handling**: Clear error messages for better user experience
- **Color-coded Results**: Green for legitimate messages, red for spam

## 🔧 Customization

### Change the API Endpoint
If you run the server on a different host/port, update `static/script.js`:
```javascript
const response = await fetch('/predict', {
```

### Styling
Modify `static/style.css` to customize:
- Colors (see `:root` CSS variables)
- Fonts
- Animations
- Layout

## 📊 API Endpoints

### Health Check
```
GET /health
```
Returns: `{"status": "ok"}`

### Predict Spam
```
POST /predict
Content-Type: application/json

{
    "text": "Your SMS message here"
}
```
Returns:
```json
{
    "label": "SPAM",
    "confidence": 0.95
}
```

## 🐛 Troubleshooting

1. **Port already in use**: Change the port in the startup command:
   ```bash
   uvicorn main:app --reload --port 8001
   ```

2. **Model files not found**: Ensure `artifacts/vectorizer.pkl` and `artifacts/model.pkl` exist

3. **CORS issues**: The frontend is served from the same server, so CORS shouldn't be an issue

## 📝 Notes

- The frontend communicates with your existing FastAPI backend
- All ML logic remains unchanged in the `src/pipeline/predict_pipeline.py`
- The interface automatically handles loading states and error messages

Enjoy your SMS Spam Classifier! 🎊
