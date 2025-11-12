import pandas as pd
import random
from datetime import datetime, timedelta

segments = ['A_Segment', 'b_segment', 'SEGMENT_C', 'All']
subject_lengths = list(range(10, 80)) + [None] * 5  # Introduce some missing values
open_rates = [round(random.uniform(0.1, 0.5), 3) for _ in range(100)]
click_rates = [round(random.uniform(0.01, 0.15), 3) for _ in range(100)]
unsubscribe_rates = [round(random.uniform(0.001, 0.05), 3) for _ in range(100)]

start_time = datetime(2025, 1, 1, 8, 0, 0)
send_times = [start_time + timedelta(hours=random.randint(0, 16), minutes=random.randint(0, 59)) for _ in range(100)]
send_times = [t.strftime('%Y-%m-%d %H:%M:%S') for t in send_times]

data = {
    'campaign_id': [f'C{i+1:03}' for i in range(100)],
    'segment': [random.choice(segments) for _ in range(100)],
    'subject_length': [random.choice(subject_lengths) for _ in range(100)],
    'send_time': send_times,
    'open_rate': open_rates,
    'click_rate': click_rates,
    'unsubscribe_rate': unsubscribe_rates
}

df = pd.DataFrame(data)
df.to_csv('email_campaigns.csv', index=False)
print("email_campaigns.csv created successfully.")
print(df.head())
