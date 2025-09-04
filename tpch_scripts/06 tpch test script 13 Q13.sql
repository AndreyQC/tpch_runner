-- $ID$
-- TPC-H/TPC-R Customer Distribution Query (Q13)
-- Functional Query Definition
-- Approved February 1998
SELECT
    order_count,
    COUNT(*) AS customer_dist
FROM (
    SELECT
        c_custkey,
        COUNT(o_orderkey) AS order_count
    FROM
        tcph_test.customer
        LEFT OUTER JOIN tcph_test.orders ON c_custkey = o_custkey AND o_comment NOT LIKE '%special%requests%'
    GROUP BY
        c_custkey
) AS c_orders
GROUP BY
    order_count
ORDER BY
    customer_dist DESC,
    order_count DESC;

