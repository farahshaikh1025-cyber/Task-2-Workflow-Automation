import re

sample_email = """
Subject: Meeting Reminder

Dear Team,

Please submit your reports before Friday.

Regards,
Management
"""

summary = re.findall(r"Subject:(.*)", sample_email)

print("Email Summary:")
print(summary[0].strip())