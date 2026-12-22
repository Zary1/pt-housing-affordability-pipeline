    select
    right(geocod, 4)                  as municipality_code,
    geodsg                            as municipality_name,
    ano                               as year,
    try_cast(valor as decimal(10, 2)) as avg_monthly_earnings_eur
from {{ source('bronze', 'ine_raw') }}
where varcd = '0012653' and len(geocod) = 7