select
    right (geodof,4) as municipalyti_code,
    geodsg as municipalyti_name,
    ano as year,
    try_cast(valor as decimal(10,2)) as rent_eur_m2

from {{source('bronze','ine_raw')}}
where varcd = '0014698'

