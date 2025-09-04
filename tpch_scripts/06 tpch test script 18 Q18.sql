-- $ID$
-- TPC-H/TPC-R Large Volume Customer Query (Q18)
-- Function Query Definition
-- Approved February 1998
SELECT
    c_name,
    c_custkey,
    o_orderkey,
    o_orderdate,
    o_totalprice,
    SUM(l_quantity) AS quantity
FROM
    tcph_test.customer
    INNER JOIN tcph_test.orders ON c_custkey = o_custkey
    INNER JOIN tcph_test.lineitem ON o_orderkey = l_orderkey
WHERE
    o_orderkey IN (
        SELECT l_orderkey
        FROM tcph_test.lineitem
        GROUP BY l_orderkey
        HAVING SUM(l_quantity) > 300
    )
GROUP BY
    c_name,
    c_custkey,
    o_orderkey,
    o_orderdate,
    o_totalprice
ORDER BY
    o_totalprice DESC,
    o_orderdate;
