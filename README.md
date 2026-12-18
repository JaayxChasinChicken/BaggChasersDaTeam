# BaggChasersDaTeam

A FastAPI application with Vercel Speed Insights integration for real-time performance monitoring.

## 🚀 Features

- **FastAPI Backend**: Modern, fast Python web framework
- **Vercel Speed Insights**: Real-time performance monitoring and Web Vitals tracking
- **Jinja2 Templates**: Dynamic HTML rendering
- **Production Ready**: Configured for Vercel deployment

## 📊 Speed Insights Integration

This project is configured with Vercel Speed Insights to automatically collect and monitor:

- **Real Experience Score (RES)**: Overall performance score based on real user data
- **Web Vitals Metrics**:
  - Largest Contentful Paint (LCP)
  - First Input Delay (FID)
  - Cumulative Layout Shift (CLS)
  - First Contentful Paint (FCP)
  - Time to First Byte (TTFB)

### How It Works

Speed Insights is integrated directly into the HTML template (`templates/index.html`) using two script tags:

1. **Initialization Script**: Creates a queue for capturing events before the main script loads
2. **Tracking Script**: Loads the Speed Insights library from Vercel's CDN

```html
<script>
    window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
</script>
<script defer src="/_vercel/speed-insights/script.js"></script>
```

## 🛠️ Installation

### Prerequisites

- Python 3.9 or higher
- pip (Python package manager)

### Setup

1. Clone the repository:
```bash
git clone https://github.com/JaayxChasinChicken/BaggChasersDaTeam.git
cd BaggChasersDaTeam
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the development server:
```bash
python main.py
```

4. Open your browser and navigate to:
```
http://localhost:8000
```

## 📦 Dependencies

- `fastapi==0.104.1` - Web framework
- `uvicorn[standard]==0.24.0` - ASGI server
- `jinja2==3.1.2` - Template engine

## 🌐 Deployment

### Deploy to Vercel

1. Install the Vercel CLI:
```bash
npm i -g vercel
```

2. Deploy:
```bash
vercel
```

3. After deployment, Speed Insights will automatically activate and begin collecting performance data.

4. View your metrics in the Vercel dashboard under the "Speed Insights" tab.

### Configuration

The project includes a `vercel.json` configuration file that sets up the Python runtime and routing:

```json
{
  "builds": [
    {
      "src": "main.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "main.py"
    }
  ]
}
```

## 📁 Project Structure

```
BaggChasersDaTeam/
├── main.py                 # FastAPI application entry point
├── requirements.txt        # Python dependencies
├── vercel.json            # Vercel deployment configuration
├── .python-version        # Python version specification
├── templates/
│   └── index.html         # Main HTML template with Speed Insights
├── LICENSE
└── README.md
```

## 🔍 API Endpoints

- `GET /` - Main page (HTML)
- `GET /health` - Health check endpoint

## 📈 Monitoring Performance

After deploying to Vercel:

1. Go to your Vercel dashboard
2. Select your project
3. Navigate to the "Speed Insights" tab
4. View real-time performance metrics and Web Vitals data

The Speed Insights integration will automatically:
- Collect performance data from real users
- Track Core Web Vitals
- Generate performance reports
- Provide actionable insights for optimization

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

See the [LICENSE](LICENSE) file for details.