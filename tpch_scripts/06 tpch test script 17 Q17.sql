-- $ID$
-- TPC-H/TPC-R Small-Quantity-Order Revenue Query (Q17)
-- Functional Query Definition
-- Approved February 1998
SELECT
    SUM(l_extendedprice) / 7.0 AS avg_yearly
FROM
    tcph_test.lineitem,
    tcph_test.part
WHERE
    p_partkey = l_partkey
    AND p_brand = 'Brand#33'
    AND p_container = 'WRAP PACK'
    AND l_quantity < (
        SELECT 0.2 * AVG(l_quantity)
        FROM tcph_test.lineitem
        WHERE l_partkey = p_partkey
    );

