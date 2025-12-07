select 
     customer,
	 sum(quantity * price) as total_revenue
from sales
group by customer
order by total_revenue DESC
limit 3