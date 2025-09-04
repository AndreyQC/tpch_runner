-- $ID$
-- TPC-H/TPC-R Volume Shipping Query (Q7)
-- Functional Query Definition
-- Approved February 1998

SELECT
    supp_nation,
    cust_nation,
    l_year,
    SUM(volume) AS revenue
FROM (
    SELECT
        n1.n_name AS supp_nation,
        n2.n_name AS cust_nation,
        EXTRACT(YEAR FROM l_shipdate) AS l_year,
        l_extendedprice * (1 - l_discount) AS volume
    FROM
        tcph_test.supplier
        JOIN tcph_test.lineitem ON s_suppkey = l_suppkey
        JOIN tcph_test.orders ON o_orderkey = l_orderkey
        JOIN tcph_test.customer ON c_custkey = o_custkey
        JOIN tcph_test.nation n1 ON s_nationkey = n1.n_nationkey
        JOIN tcph_test.nation n2 ON c_nationkey = n2.n_nationkey
    WHERE
        ((n1.n_name = 'FRANCE' AND n2.n_name = 'GERMANY') 
        OR (n1.n_name = 'GERMANY' AND n2.n_name = 'FRANCE'))
        AND l_shipdate BETWEEN DATE '1995-01-01' AND DATE '1996-12-31'
) AS shipping
GROUP BY
    supp_nation,
    cust_nation,
    l_year
ORDER BY
    supp_nation,
    cust_nation,
    l_year;


