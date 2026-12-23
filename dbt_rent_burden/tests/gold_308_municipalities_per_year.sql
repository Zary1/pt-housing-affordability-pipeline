select 
    year,count(*) as n 
from {{ref('rent_burden_by_municipality')}}
group by year
having count(*) <> 308