# Passive Income Automation Toolkit (PIAT)

A modular Python platform for managing and automating multiple passive income streams. Built with FastAPI, SQLAlchemy, and Tailwind CSS.

## Features

- **Affiliate Manager** — Track affiliate programs, manage links with click tracking, and monitor conversions and revenue
- **Content Engine** — Create, schedule, and publish content (blog posts, newsletters, reviews, tutorials)
- **Digital Product Tracker** — Manage digital products (e-books, courses, templates) with sales tracking
- **Revenue Analytics** — Unified dashboard with revenue breakdown across all income streams
- **Click Tracking** — Built-in redirect-based click tracking for affiliate links
- **REST API** — JSON API endpoints for programmatic access to all data

## Quick Start

### Prerequisites

- Python 3.10+
- pip

### Installation

```bash
# Clone the repository
git clone https://github.com/9601311171/MyFile.git
cd MyFile

# Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment variables
cp .env.example .env
```

### Running the Application

```bash
# Start the development server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Visit [http://localhost:8000](http://localhost:8000) to access the dashboard.

## Project Structure

```
MyFile/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # SQLite database setup
│   ├── models.py            # SQLAlchemy data models
│   ├── routers/
│   │   ├── dashboard.py     # Main dashboard
│   │   ├── affiliates.py    # Affiliate program & link management
│   │   ├── content.py       # Content creation & management
│   │   ├── products.py      # Digital product tracking
│   │   └── analytics.py     # Revenue analytics & reporting
│   ├── services/
│   │   ├── affiliate_service.py
│   │   ├── content_service.py
│   │   ├── analytics_service.py
│   │   └── scheduler_service.py
│   ├── templates/           # Jinja2 HTML templates
│   └── static/              # Static assets
├── docs/
│   └── PASSIVE_INCOME_RESEARCH_REPORT.md
├── config.py                # Configuration management
├── requirements.txt
├── .env.example
└── README.md
```

## API Endpoints

### Dashboard
- `GET /` — Main dashboard with overview of all income streams

### Affiliates
- `GET /affiliates` — Affiliate management page
- `POST /affiliates/programs` — Add an affiliate program
- `POST /affiliates/links` — Add a tracked affiliate link
- `GET /affiliates/track/{short_code}` — Click tracking redirect
- `GET /affiliates/api/programs` — List programs (JSON)
- `GET /affiliates/api/links` — List links (JSON)

### Content
- `GET /content` — Content management page
- `POST /content` — Create new content
- `GET /content/{id}` — View content detail
- `POST /content/{id}/publish` — Publish content
- `GET /content/api/items` — List content (JSON)

### Products
- `GET /products` — Product management page
- `POST /products` — Add a digital product
- `POST /products/{id}/record-sale` — Record a sale
- `GET /products/api/items` — List products (JSON)

### Analytics
- `GET /analytics` — Revenue analytics page
- `POST /analytics/revenue` — Record a revenue entry
- `GET /analytics/api/summary` — Revenue summary (JSON)

### Health
- `GET /api/health` — Health check endpoint

## Passive Income Models Supported

1. **Affiliate Marketing** — Track programs, links, clicks, and commissions
2. **Digital Products** — Monitor e-books, courses, templates, and software sales
3. **Content Monetization** — Manage blog posts, newsletters, and reviews
4. **Ad Revenue** — Record advertising income via the analytics module
5. **Sponsorships** — Track sponsorship deals and payments

See [docs/PASSIVE_INCOME_RESEARCH_REPORT.md](docs/PASSIVE_INCOME_RESEARCH_REPORT.md) for a full research report on passive income strategies and implementation recommendations.

## Configuration

All configuration is managed through environment variables. See `.env.example` for available options.

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | SQLite database path | `sqlite:///./passive_income.db` |
| `SECRET_KEY` | Application secret key | `change-me-in-production` |
| `DEBUG` | Enable debug mode | `true` |
| `OPENAI_API_KEY` | OpenAI API key (optional) | — |
| `STRIPE_API_KEY` | Stripe API key (optional) | — |
| `BASE_URL` | Application base URL | `http://localhost:8000` |

## License

MIT
