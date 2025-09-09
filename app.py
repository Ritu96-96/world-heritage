import os
import csv
from flask import Flask, render_template

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE_DIR, 'heritage_sites.csv')

sites = []
with open(CSV_FILE, newline='', encoding='utf-8') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        site = {
            'name': row['name'],
            'country': row['country'],
            'lat': float(row['lat']),
            'lon': float(row['lon']),
            'year': row['year'],
            'image_url': row['image_url'],
            'history': row.get('history', ''),
            'description': row.get('description', ''),
            'visiting_hours': row.get('visiting_hours', ''),
            'ticket_info': row.get('ticket_info', ''),
            'website_link': row.get('website_link', '')
        }
        sites.append(site)

@app.route('/')
def home():
    return render_template('index.html', sites=sites)

@app.route('/site/<name>')
def site_detail(name):
    site = next((s for s in sites if s['name'] == name), None)
    return render_template('site.html', site=site)

if __name__ == '__main__':
    app.run(debug=True)
