# YouTube Trending Scraper

A Python GUI application that scrapes and analyzes trending YouTube videos based on keywords and regions. Built with Tkinter for the UI and powered by the YouTube Data API v3.

## Features

- 🔍 **Search YouTube Videos** - Find trending videos by keyword and region
- 📊 **Video Analytics** - View video statistics including views, publication date, and relevance score
- 💾 **Export to Excel** - Save search results to Excel (.xlsx) files
- 🗄️ **MongoDB Integration** - Store and retrieve video data from MongoDB
- 🌍 **Regional Filtering** - Search for trending content by region code (e.g., VN, US)
- 📄 **Video Preview** - Double-click to view video details in a popup
- 📑 **Pagination** - Navigate through large result sets with first/previous/next/last buttons
- ⚡ **Fallback Search** - Automatically adapts search date range if no results found

## Requirements

- Python 3.8+
- YouTube Data API v3 key
- MongoDB (optional, for database storage)

### Dependencies

```
python-dotenv==1.2.1
requests==2.32.5
openpyxl==3.1.5
pymongo==4.15.5
pillow==12.1.0
```

See [requirements.txt](requirements.txt) for complete list.

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/youtube-trend-scraper.git
cd youtube-trend-scraper
```

### 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup YouTube API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project
3. Enable YouTube Data API v3
4. Create an API key (Credentials)
5. Create a `.env` file in the project root:

```env
YOUTUBE_API_KEY=your_api_key_here

# MongoDB Configuration (optional)
MONGO_USER=admin
MONGO_PASSWORD=your_password
MONGO_HOST=localhost
MONGO_PORT=27017
MONGO_DB_NAME=youtube_trends_db
```

### 5. (Optional) Setup MongoDB

If you want to use the database storage feature:

```bash
# Using Docker (recommended)
docker run -d -p 27017:27017 -e MONGO_INITDB_ROOT_USERNAME=admin -e MONGO_INITDB_ROOT_PASSWORD=admin123 mongo

# Or install MongoDB locally
# https://docs.mongodb.com/manual/installation/
```

## Usage

### Run the Application

```bash
python main.py
```

### GUI Features

1. **Search Videos**

   - Enter a keyword in the search box
   - Select number of results (10-500)
   - Choose region code (VN, US, KR, etc.)
   - Press Enter or click Search button

2. **View Results**

   - Results display in a table with:
     - Video title
     - Views count
     - Channel name
     - Publication date
     - Relevance score
   - Double-click any row to see full video details

3. **Export Data**

   - Select output folder
   - Click "Export to Excel" to save results

4. **Save to Database**

   - Click "Save to MongoDB" to store results
   - Requires MongoDB connection

5. **Navigate Results**
   - Use First, Previous, Next, Last buttons to browse pages
   - Shows current page and total video count

## Project Structure

```
youtube-trend-scraper/
├── main.py                 # Entry point
├── requirements.txt        # Python dependencies
├── .env                    # Configuration (API keys, DB settings)
├── README.md              # This file
│
├── core/                  # Core business logic
│   ├── models.py          # Data models (Video dataclass)
│   ├── config/
│   │   └── db.py          # MongoDB configuration
│   └── services/
│       ├── youtube.py     # YouTube API interactions
│       ├── excel.py       # Excel export functionality
│       └── video_repository.py  # Video data persistence
│
└── gui/                   # User interface
    ├── app.py             # Application window setup
    ├── ui.py              # UI components and layout
    ├── controller.py      # Event handling and logic
    ├── define.py          # UI constants and configuration
    ├── preview_popup.py   # Video preview popup
    └── images/
        └── golang.ico     # Application icon
```

## Key Components

### Models

- **Video** - Data class representing a YouTube video with title, views, channel, publication date, link, and relevance score

### Services

- **youtube.py** - Handles YouTube API v3 integration for searching and fetching video metadata
- **excel.py** - Exports video data to Excel format
- **video_repository.py** - Manages MongoDB storage operations

### GUI

- **MainUI** - Builds the user interface with search, results table, and control buttons
- **AppController** - Manages user interactions and coordinates between UI and business logic
- **PreviewPopup** - Displays detailed information about selected videos

## Troubleshooting

### "Thiếu API KEY" Error

- Ensure `.env` file exists in project root
- Check that `YOUTUBE_API_KEY` is set correctly

### MongoDB Connection Error

- Verify MongoDB is running
- Check connection details in `.env` file
- Ensure firewall allows port 27017

### No Search Results

- The app automatically tries searching with expanded date ranges
- Verify the keyword is correct
- Check API quota usage in Google Cloud Console

## API Rate Limits

The YouTube Data API has quotas:

- Default: 10,000 units/day
- Each search request uses ~100 units
- Adjust `limit` parameter to control results per search

## Language

The application UI text is in Vietnamese. To modify:

- Edit `gui/controller.py` for message box text
- Edit `gui/ui.py` for button and label text

## License

MIT License - Feel free to use and modify

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue in the repository.
