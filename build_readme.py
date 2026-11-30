import feedparser
import pathlib
import re
import datetime
from dateutil import parser
from dateutil.relativedelta import relativedelta

root = pathlib.Path(__file__).parent.resolve()


def replace_writing(content, marker, chunk, inline=False):
    r = re.compile(
        r'<!\-\- {} starts \-\->.*<!\-\- {} ends \-\->'.format(marker, marker),
        re.DOTALL,
    )
    if not inline:
        chunk = '\n{}\n'.format(chunk)
    chunk = '<!-- {} starts -->{}<!-- {} ends -->'.format(marker, chunk, marker)
    return r.sub(chunk, content)

def pluralize(count, word):
    return f"{count} {word}{'s' if count > 1 else ''}"

if __name__ == '__main__':
    readme_path = root / 'README.md'
    readme = readme_path.open().read()

    # Update qoqa_days
    delta = relativedelta(datetime.date.today(), datetime.date(2021, 6, 1))
    parts = [
        pluralize(delta.years, "year"),
        pluralize(delta.months, "month"),
    ]
    res_day = " ".join(parts)
    if delta.days > 0:
        res_day += f" and {pluralize(delta.days, 'day')}"
    readme = readme_path.open().read()  # Need to read again with updated entries
    rewritten_qoqa_days = replace_writing(readme, 'qoqa_days', res_day, inline=True)
    readme_path.open('w').write(rewritten_qoqa_days)
