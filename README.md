# Bagg Chasers Da Team

FastAPI application with Vercel Web Analytics integration.

## Features

- ⚡ **FastAPI** - Modern, fast (high-performance) web framework for building APIs with Python
- 📊 **Vercel Web Analytics** - Track visitors and page views seamlessly
- 🎨 **Modern UI** - Clean and responsive interface
- 🚀 **Vercel Ready** - Optimized for deployment on Vercel

## Getting Started

### Prerequisites

- Python 3.8 or higher
- A Vercel account (for deployment and analytics)

### Local Development

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Run the development server:

```bash
uvicorn main:app --reload
```

3. Open your browser and navigate to `http://localhost:8000`

## Vercel Web Analytics Setup

This project has Vercel Web Analytics pre-configured. Follow these steps to enable it:

### 1. Enable Web Analytics in Vercel

1. Go to your [Vercel dashboard](https://vercel.com/dashboard)
2. Select your project
3. Click the **Analytics** tab
4. Click **Enable** from the dialog

> **Note:** Enabling Web Analytics will add new routes (scoped at `/_vercel/insights/*`) after your next deployment.

### 2. Implementation Details

The analytics script is already integrated in the HTML template (`templates/index.html`):

```html
<!-- Vercel Web Analytics - Script implementation for HTML sites -->
<script>
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
</script>
<script defer src="/_vercel/insights/script.js"></script>
```

This implementation:
- ✅ Works without requiring npm packages
- ✅ Automatically tracks page views
- ✅ Integrates seamlessly with Vercel's infrastructure
- ✅ No additional configuration needed

### 3. Deploy to Vercel

Deploy your app using the Vercel CLI:

```bash
vercel deploy
```

Or connect your Git repository for automatic deployments.

### 4. Verify Analytics

Once deployed:
1. Visit your deployed site
2. Open browser DevTools (Network tab)
3. Look for Fetch/XHR requests to `/_vercel/insights/view`
4. Check your Vercel dashboard Analytics tab to see data

## API Endpoints

- `GET /` - Main page with analytics
- `GET /health` - Health check endpoint
- `GET /api/info` - API information

## Project Structure

```
.
├── main.py              # FastAPI application
├── templates/
│   └── index.html       # HTML template with analytics
├── static/              # Static files (if needed)
├── requirements.txt     # Python dependencies
├── vercel.json         # Vercel configuration
└── README.md           # This file
```

## Learn More

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Vercel Web Analytics](https://vercel.com/docs/analytics)
- [Vercel Python Deployments](https://vercel.com/docs/frameworks/python)

## Notes

- Analytics data appears in the dashboard after a few hours of visitor activity
- The `/_vercel/insights/*` routes are automatically provided by Vercel
- No need to install `@vercel/analytics` package for HTML-based implementations
- Analytics respects user privacy and complies with GDPR

## Next Steps

- [Learn about filtering data](https://vercel.com/docs/analytics/filtering)
- [Read about privacy and compliance](https://vercel.com/docs/analytics/privacy-policy)
- [Explore pricing](https://vercel.com/docs/analytics/limits-and-pricing)
- [Troubleshooting](https://vercel.com/docs/analytics/troubleshooting)

## License

See LICENSE file for details.
