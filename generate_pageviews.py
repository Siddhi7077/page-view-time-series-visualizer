import csv
import random
import datetime

# Define start and end dates
start_date = datetime.date(2016, 5, 9)
end_date = datetime.date(2019, 12, 3)

# Open CSV file
with open("fcc-forum-pageviews.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["date", "value"])  # header

    # Loop through each day
    current_date = start_date
    while current_date <= end_date:
        # Generate synthetic page views (random but realistic range)
        page_views = random.randint(1000, 50000)
        writer.writerow([current_date.isoformat(), page_views])
        current_date += datetime.timedelta(days=1)
