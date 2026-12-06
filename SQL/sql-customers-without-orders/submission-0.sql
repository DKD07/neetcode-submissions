-- Write your query below
select t1.name from
customers as t1 
FULL JOIN orders as t2
ON t1.id=t2.customer_id
where t1.id is NULL or t2.customer_id is NULL
