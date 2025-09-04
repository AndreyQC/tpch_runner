-- $ID$
-- TPC-H/TPC-R Product Type Profit Measure Query (Q9)
-- Functional Query Definition
-- Approved February 1998
SELECT
    n_name AS nation,
    EXTRACT(YEAR FROM o_orderdate) AS o_year,
    SUM(l_extendedprice * (1 - l_discount) - ps_supplycost * l_quantity) AS sum_profit
FROM
    tcph_test.part
    INNER JOIN tcph_test.lineitem ON p_partkey = l_partkey
    INNER JOIN tcph_test.supplier ON s_suppkey = l_suppkey
    INNER JOIN tcph_test.partsupp ON ps_suppkey = l_suppkey AND ps_partkey = l_partkey
    INNER JOIN tcph_test.orders ON o_orderkey = l_orderkey
    INNER JOIN tcph_test.nation ON s_nationkey = n_nationkey
WHERE
    p_name LIKE '%green%'
GROUP BY
    n_name,
    o_year
ORDER BY
    n_name,
    o_year DESC
LIMIT 5;
