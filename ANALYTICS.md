# Vercel Web Analytics Integration Guide

This document provides comprehensive information about the Vercel Web Analytics integration in this FastAPI project.

## Overview

This project uses **Vercel Web Analytics** to track page views and visitor metrics. The implementation uses the HTML script method, which is perfect for server-rendered Python applications and doesn't require any npm packages.

## Implementation Details

### Analytics Script

The analytics tracking is implemented using two script tags in the `<head>` section of HTML templates:

```html
<!-- Vercel Web Analytics - Script implementation for HTML sites -->
<script>
    window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
</script>
<script defer src="/_vercel/insights/script.js"></script>
```

### Key Features

✅ **No Package Installation Required** - Works without npm or JavaScript dependencies  
✅ **Automatic Page View Tracking** - Tracks every page load automatically  
✅ **Privacy-Focused** - GDPR compliant, no cookies stored  
✅ **Real-time Data** - View metrics in your Vercel dashboard  
✅ **Route Detection** - Automatically detects route changes  

## Setup Instructions

### Step 1: Enable Analytics in Vercel Dashboard

1. Log in to your [Vercel dashboard](https://vercel.com/dashboard)
2. Select your project
3. Navigate to the **Analytics** tab
4. Click **Enable Web Analytics**

> **Important:** After enabling, Vercel will add the `/_vercel/insights/*` routes to your deployment on the next deploy.

### Step 2: Deploy Your Application

Deploy your app to Vercel:

```bash
# Using Vercel CLI
vercel deploy

# Or push to your connected Git repository
git push origin main
```

### Step 3: Verify Installation

After deployment:

1. Visit your deployed site
2. Open browser DevTools (F12)
3. Go to the **Network** tab
4. Look for a Fetch/XHR request to `/_vercel/insights/view`
5. If you see this request, analytics is working correctly! ✅

### Step 4: View Analytics Data

1. Go to your [Vercel dashboard](https://vercel.com/dashboard)
2. Select your project
3. Click the **Analytics** tab
4. After a few hours of traffic, you'll see:
   - Total page views
   - Unique visitors
   - Top pages
   - Traffic sources
   - Device and browser information

## Files with Analytics Integration

The following templates include the Vercel Web Analytics script:

- `templates/index.html` - Homepage with analytics
- `templates/about.html` - About page with analytics

To add analytics to new pages, simply include the same script tags in the `<head>` section.

## Template Structure

When creating new HTML templates, follow this pattern:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Your Page Title</title>
    
    <!-- Your styles here -->
    
    <!-- Vercel Web Analytics -->
    <script>
        window.va = window.va || function () { (window.vaq = window.vaq || []).push(arguments); };
    </script>
    <script defer src="/_vercel/insights/script.js"></script>
</head>
<body>
    <!-- Your content here -->
</body>
</html>
```

## How It Works

1. **Script Loading**: The analytics script is loaded asynchronously with the `defer` attribute
2. **Queue Setup**: The first script creates a queue (`window.vaq`) for events
3. **Automatic Tracking**: When the page loads, it automatically sends a page view event to `/_vercel/insights/view`
4. **Data Collection**: Vercel collects minimal, privacy-focused data:
   - Page URL
   - Referrer
   - Device type
   - Browser information
   - Timestamp

## Privacy & Compliance

Vercel Web Analytics is designed with privacy in mind:

- ✅ **No Cookies** - Doesn't use cookies or local storage
- ✅ **GDPR Compliant** - Respects EU data protection regulations
- ✅ **No Personal Data** - Doesn't collect personally identifiable information
- ✅ **No Cross-site Tracking** - Only tracks visits to your domain
- ✅ **Lightweight** - Minimal performance impact (~1KB gzipped)

## Troubleshooting

### Analytics Not Showing Up

If you don't see analytics data:

1. **Check if analytics is enabled** in your Vercel dashboard
2. **Verify the script is loaded** - Check browser Network tab
3. **Wait for data** - It can take a few hours for data to appear
4. **Check deployment** - Ensure your latest code is deployed
5. **Test on production** - Analytics typically only works on production deployments

### Script Not Loading

If the `/_vercel/insights/script.js` isn't loading:

1. Ensure you've deployed after enabling analytics
2. Check that you're testing on the Vercel-hosted domain (not localhost)
3. Verify your `vercel.json` configuration is correct

### No Network Request

If you don't see the `/_vercel/insights/view` request:

1. Disable ad blockers or tracking protection
2. Check browser console for errors
3. Ensure JavaScript is enabled
4. Try in an incognito/private window

## Advanced Usage

### Custom Events (Pro/Enterprise Plans)

For users on Pro or Enterprise plans, you can track custom events:

```html
<script>
    // Track custom event
    window.va('event', { name: 'button_click' });
    
    // Track event with metadata
    window.va('event', { 
        name: 'purchase', 
        data: { 
            amount: 99.99,
            currency: 'USD' 
        }
    });
</script>
```

### Filtering Data

In the Vercel dashboard, you can filter analytics data by:
- Date range
- Page path
- Country
- Device type
- Browser
- Referrer

## API Endpoints

This FastAPI application includes these endpoints:

- `GET /` - Homepage with analytics
- `GET /about` - About page with analytics
- `GET /health` - Health check (for monitoring)
- `GET /api/info` - API information

## Performance Impact

The Vercel analytics script:
- **Size**: ~1KB gzipped
- **Loading**: Asynchronous (doesn't block page rendering)
- **Execution**: Minimal CPU usage
- **Network**: One lightweight request per page view

## Resources

- [Vercel Web Analytics Documentation](https://vercel.com/docs/analytics)
- [Vercel Analytics Package](https://vercel.com/docs/analytics/package)
- [Custom Events Guide](https://vercel.com/docs/analytics/custom-events)
- [Privacy Policy](https://vercel.com/docs/analytics/privacy-policy)
- [Pricing Information](https://vercel.com/docs/analytics/limits-and-pricing)
- [Troubleshooting Guide](https://vercel.com/docs/analytics/troubleshooting)

## Support

For issues or questions:
1. Check the [Vercel Documentation](https://vercel.com/docs)
2. Visit [Vercel Support](https://vercel.com/support)
3. Post in [Vercel Community](https://github.com/vercel/vercel/discussions)

## Next Steps

- ✅ Analytics is integrated and ready
- 🚀 Deploy to Vercel
- 📊 Enable analytics in dashboard
- 👀 Monitor your traffic
- 📈 Analyze user behavior
- 🎯 Optimize based on data

---

**Last Updated**: February 2026  
**Version**: 1.0.0
