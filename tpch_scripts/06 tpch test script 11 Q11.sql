-- $ID$
-- TPC-H/TPC-R Important Stock Identification Query (Q11)
-- Functional Query Definition
-- Approved February 1998
SELECT
    ps_partkey,
    SUM(ps_supplycost * ps_availqty) AS value
FROM
    tcph_test.partsupp
    INNER JOIN tcph_test.supplier ON ps_suppkey = s_suppkey
    INNER JOIN tcph_test.nation ON s_nationkey = n_nationkey
WHERE
    n_name = 'SAUDI ARABIA'
GROUP BY
    ps_partkey
HAVING
    SUM(ps_supplycost * ps_availqty) > (
        SELECT SUM(ps_supplycost * ps_availqty) * 0.0000000333
        FROM tcph_test.partsupp
            INNER JOIN tcph_test.supplier ON ps_suppkey = s_suppkey
            INNER JOIN tcph_test.nation ON s_nationkey = n_nationkey
        WHERE n_name = 'SAUDI ARABIA'
    )
ORDER BY
    value DESC;
