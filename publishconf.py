import os
import sys
sys.path.append(os.curdir)
from pelicanconf import *

# If your site is available via HTTPS, make sure SITEURL begins with https://
SITEURL = 'https://www.solbion.com'
RELATIVE_URLS = False

# No articles are published, so feeds would be empty; keep them off.
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None

# GA4 property 349563639 (solbion.com). Paste the web stream's measurement ID
# from GA Admin -> Data streams (format G-XXXXXXXXXX).
GOOGLE_ANALYTICS_ID = 'G-VZ2ZE0EPVG'

DELETE_OUTPUT_DIRECTORY = True
