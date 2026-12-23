from datetime import datetime

from dateutil.easter import easter
from dateutil.parser import parse
from dateutil.relativedelta import relativedelta
from dateutil.tz import UTC

dateutil_date_time = parse("Sat Oct 11 17:13:46 UTC 2003")
assert dateutil_date_time == datetime(2003, 10, 11, 17, 13, 46, tzinfo=UTC)
assert dateutil_date_time + relativedelta(months=1) == datetime(2003, 11, 11, 17, 13, 46, tzinfo=UTC)
assert easter(2027) == parse("2027-03-28").date()
