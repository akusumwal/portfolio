# Change these and run:  python3 build/pages.py
NAME = 'Ayan Kusumwal'
EMAIL = 'ayankusumwal@gmail.com'
LINKEDIN = 'https://www.linkedin.com/in/akusumwal'
SITE = 'https://akusumwal.github.io/portfolio/'   # the web address, used for link previews

# The line under each project's name, on the website and in the PDFs
SUB = {
    'saar': 'bulthaup',
    'table': 'Made for a chef',
    'cup': 'Digital ceramics',
    'lamp': 'Wall lighting',
    'shelf': 'SCP – The Boxed Collection',
    'tree': 'Simple Systems',
    'left': 'Reuse and Recycle',
}

# What each brief asked for, in one line. It sits under the line above
ASK = {
    'saar': 'The brief: something for the kitchen of the next 10 to 20 years.',
    'table': 'The brief: one compact table to work, eat and have guests round.',
    'cup': 'The brief: an espresso cup I could cast again and again.',
    'lamp': 'The brief: a soft wall light for the home, made in metal.',
    'shelf': 'The brief: something a customer can carry home in one small box.',
    'tree': 'The brief: furniture that is quick to make, with no difficult joints.',
    'left': 'The brief: a new life for things London throws away.',
}

# These names become links wherever they are written on London Leftovers
LINKS = {
    'The Castle Climbing Centre': 'https://www.castle-climbing.co.uk/',
    'The Bike Project': 'https://thebikeproject.co.uk/',
    'Raeburn': 'https://www.raeburndesign.co.uk/',
}
def linked(text):
    for name, url in LINKS.items(): text = text.replace(name, f'<a href="{url}">{name}</a>')
    return text
