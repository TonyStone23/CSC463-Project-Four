#!/usr/bin/env python

import sys
import re

def clean(word):
    word = re.sub(r'^[^a-zA-Z0-9]+|[^a-zA-Z0-9]+$', '', word)
    return re.sub(r"[^a-zA-Z0-9']", '', word)

for line in sys.stdin:
    line = line.strip()
    words = re.split(r'[ \t/+=*\-:;<>!@#$%^&(){}\[\]|,"`~]+', line)

    for word in words:
        word = clean(word).lower()
            if word:
                print('%s\t%s' % (word, '1'))
