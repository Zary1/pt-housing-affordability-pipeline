select 
    municipality_code,year,count(*) as n 
from {{ref('rent_burden_by_municipality')}}
group by municipality_code,year
having count(*) >1 
