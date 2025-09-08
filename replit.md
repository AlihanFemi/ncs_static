# Next Stage Challenge - Archived Website

## Overview
This is a static HTML website featuring the Next Stage Challenge hackathon content. The website has been restructured from archived Wayback Machine snapshots, with the main about page now serving as the homepage and proper navigation to resources and FAQ sections.

## Project Structure
- `index.html` - Main about page featuring Next Stage Challenge content
- `resources/` - Resources page directory
- `faq/` - FAQ page directory  
- `web.archive.org/` - Original archived web pages (preserved for reference)
- `web-static.archive.org/` - Static assets (CSS, JS, images) from the archived site
- `server.py` - Python HTTP server to serve the static content
- `.gitignore` - Standard Python gitignore file

## Setup Status
✅ **Complete** - The project has been successfully configured for the Replit environment:

### Technical Implementation
1. **Language Setup**: Python 3.11 installed for serving static files
2. **Web Server**: Custom Python HTTP server with CORS support and cache control
3. **Workflow**: Configured to run on port 5000 with webview output
4. **Deployment**: Set up for autoscale deployment target
5. **Host Configuration**: Server binds to 0.0.0.0:5000 to work with Replit's proxy

### Current State
- Server is running successfully on port 5000
- Main about page is now the homepage (index.html)
- Navigation links work properly (/resources/, /faq/)
- HTTrack references and Wayback Machine toolbar removed
- Website is accessible through Replit's preview
- Cache control headers added to prevent caching issues in Replit environment

## Architecture Notes
- This is purely a static website with no backend dependencies
- All JavaScript files are archived versions from the original site
- The server includes custom headers for CORS and cache control to work properly in the Replit environment

## Date: September 8, 2025