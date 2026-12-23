select
    right (geocod,4) as municipality_code,
    geodsg as municipality_name,
    ano as year,
    try_cast(valor as decimal(10,2)) as rent_eur_m2

from {{source('bronze','ine_raw')}}
where varcd = '0014698' and len(geocod) =7 
